"""
prompts.py
----------
Implements the 3-stage Prompt Chaining workflow for Case Study 37:
    Prompt 1 -> Slide Planning (structure, titles, sequence)
    Prompt 2 -> Slide Content Generation (main content & bullet points)
    Prompt 3 -> Speaker Notes & Visual Suggestions

All three prompts are kept separate as named template constants so they
can be easily inspected, compared, and demonstrated during a viva.
"""

import json
import os
import re
import time
from typing import Any, Dict, List

from dotenv import load_dotenv
from google import genai

# Load environment variables from .env if present (override=True picks up edits immediately)
load_dotenv(override=True)

# Audience-specific tone and style guidelines
AUDIENCE_GUIDELINES: Dict[str, str] = {
    "Students": (
        "Use simple explanations, beginner-friendly educational language, "
        "relatable examples, and clear definitions so learners can grasp concepts easily."
    ),
    "Management": (
        "Use concise, professional executive language focused on key findings, "
        "strategic impact, metrics, risks, and actionable business decisions."
    ),
    "Clients": (
        "Use clear, persuasive, benefit-oriented communication that highlights "
        "value propositions, practical solutions, and positive outcomes."
    ),
}

# ==============================================================================
# PROMPT 1: SLIDE PLANNING
# ==============================================================================
PROMPT_1_SLIDE_PLANNING = """You are an expert presentation planner.
Plan a {num_slides}-slide presentation for a {duration}-minute talk.

Topic: {topic}
Target Audience: {audience}
Audience Style Rule: {audience_guideline}
Presentation Objectives: {objectives}

Requirements:
1. Generate exactly {num_slides} slides in logical order.
2. Include these required sections across the deck:
   - Title slide (Slide 1)
   - Introduction (Slide 2)
   - Main topic sections and relevant supporting points (Middle slides)
   - Conclusion (Final slide)
3. Tailor the slide titles and focus to the target audience and objectives.

Return ONLY valid JSON as a list of objects with this exact structure:
[
  {{
    "slide_number": 1,
    "section_type": "Title",
    "slide_title": "Clear, audience-appropriate title",
    "topic_focus": "Brief 1-sentence summary of what this slide will cover"
  }}
]
"""

# ==============================================================================
# PROMPT 2: SLIDE CONTENT GENERATION
# ==============================================================================
PROMPT_2_SLIDE_CONTENT = """You are an expert presentation content writer.
Using the approved Slide Plan below, write the slide content and bullet points.

Topic: {topic}
Target Audience: {audience}
Audience Style Rule: {audience_guideline}
Presentation Objectives: {objectives}

Slide Plan (Output from Prompt 1):
{slide_plan_json}

Requirements:
1. Keep the exact same slide_number, section_type, and slide_title from the Slide Plan.
2. For each slide, write:
   - "main_content": A clear 1-2 sentence summary paragraph tailored to {audience}.
   - "bullet_points": A list of 3 to 4 concise, high-impact bullet points (1 line each).
3. Ensure all presentation objectives are addressed across the slides.
4. Do not invent fake statistics; keep explanations accurate and clear.

Return ONLY valid JSON as a list of objects with this exact structure:
[
  {{
    "slide_number": 1,
    "section_type": "Title",
    "slide_title": "Same title from Prompt 1",
    "main_content": "Short summary paragraph for the slide.",
    "bullet_points": [
      "First key point",
      "Second key point",
      "Third key point"
    ]
  }}
]
"""

# ==============================================================================
# PROMPT 3: SPEAKER NOTES AND VISUAL SUGGESTIONS
# ==============================================================================
PROMPT_3_SPEAKER_NOTES_AND_VISUALS = """You are a presentation coach and visual designer.
Using the generated slides below, add speaker notes and visual suggestions for each slide.

Topic: {topic}
Target Audience: {audience}
Audience Style Rule: {audience_guideline}
Total Presentation Duration: {duration} minutes (~{minutes_per_slide} minutes per slide)

Slides with Content (Output from Prompt 2):
{slides_content_json}

Requirements:
1. Keep the exact same slide_number, section_type, slide_title, main_content, and bullet_points.
2. Add "speaker_notes": Natural, spoken-style presenter notes tailored to {audience}, paced for ~{minutes_per_slide} minutes on that slide.
3. Add "visual_suggestions": A specific, practical visual recommendation (e.g., flowchart, comparison table, bar chart, architecture diagram, or relevant icon/photo concept) that directly supports the slide's content.

Return ONLY valid JSON as a list of objects with this exact structure:
[
  {{
    "slide_number": 1,
    "section_type": "Title",
    "slide_title": "Same title",
    "main_content": "Same main content",
    "bullet_points": ["..."],
    "speaker_notes": "What the presenter should say on this slide...",
    "visual_suggestions": "Specific chart, diagram, or image suggestion for this slide."
  }}
]
"""


def get_gemini_client(api_key: str | None = None) -> genai.Client:
    """Create and return an authenticated Google Gemini client."""
    resolved_key = (api_key or os.getenv("GEMINI_API_KEY", "")).strip()
    if not resolved_key or resolved_key == "your_gemini_api_key_here":
        raise ValueError(
            "GEMINI_API_KEY is missing. Add it to your .env file or enter it in the sidebar."
        )
    return genai.Client(api_key=resolved_key)


def extract_json_from_response(raw_text: str) -> List[Dict[str, Any]]:
    """
    Extract a JSON array from an AI model response, handling markdown code fences.
    """
    cleaned = raw_text.strip()
    # Remove ```json ... ``` wrappers if present
    fence_match = re.search(r"```(?:json)?\s*(\[.*\])\s*```", cleaned, re.DOTALL)
    if fence_match:
        cleaned = fence_match.group(1)
    else:
        # Fallback: locate first '[' and last ']'
        start = cleaned.find("[")
        end = cleaned.rfind("]")
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start : end + 1]

    data = json.loads(cleaned)
    if not isinstance(data, list):
        raise ValueError("Expected a JSON list from the AI model.")
    return data


def call_gemini(client: genai.Client, prompt_text: str, model_name: str | None = None) -> str:
    """Send a single prompt to the Gemini API with basic retry for transient 503/429 errors."""
    model = model_name or os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    last_error: Exception | None = None
    for attempt in range(4):
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt_text,
            )
            if not response.text:
                raise RuntimeError("Empty response received from Gemini API.")
            return response.text
        except Exception as exc:
            last_error = exc
            err_str = str(exc)
            if ("503" in err_str or "429" in err_str or "UNAVAILABLE" in err_str) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    raise RuntimeError(f"Gemini API call failed after retries: {last_error}")


def run_prompt_1_slide_planning(
    client: genai.Client,
    topic: str,
    audience: str,
    objectives: str,
    num_slides: int,
    duration: int,
    model_name: str | None = None,
) -> Dict[str, Any]:
    """Stage 1: Generate the presentation slide plan."""
    guideline = AUDIENCE_GUIDELINES[audience]
    prompt_text = PROMPT_1_SLIDE_PLANNING.format(
        topic=topic,
        audience=audience,
        audience_guideline=guideline,
        objectives=objectives,
        num_slides=num_slides,
        duration=duration,
    )
    raw_output = call_gemini(client, prompt_text, model_name=model_name)
    parsed_plan = extract_json_from_response(raw_output)
    return {
        "prompt_name": "Prompt 1 – Slide Planning",
        "prompt_used": prompt_text,
        "output": parsed_plan,
    }


def run_prompt_2_slide_content(
    client: genai.Client,
    topic: str,
    audience: str,
    objectives: str,
    slide_plan: List[Dict[str, Any]],
    model_name: str | None = None,
) -> Dict[str, Any]:
    """Stage 2: Generate main content and bullet points using Stage 1's output."""
    guideline = AUDIENCE_GUIDELINES[audience]
    prompt_text = PROMPT_2_SLIDE_CONTENT.format(
        topic=topic,
        audience=audience,
        audience_guideline=guideline,
        objectives=objectives,
        slide_plan_json=json.dumps(slide_plan, indent=2),
    )
    raw_output = call_gemini(client, prompt_text, model_name=model_name)
    parsed_content = extract_json_from_response(raw_output)
    return {
        "prompt_name": "Prompt 2 – Slide Content Generation",
        "prompt_used": prompt_text,
        "output": parsed_content,
    }


def run_prompt_3_speaker_notes_and_visuals(
    client: genai.Client,
    topic: str,
    audience: str,
    duration: int,
    slides_content: List[Dict[str, Any]],
    model_name: str | None = None,
) -> Dict[str, Any]:
    """Stage 3: Generate speaker notes and visual suggestions using Stage 2's output."""
    guideline = AUDIENCE_GUIDELINES[audience]
    num_slides = max(len(slides_content), 1)
    minutes_per_slide = round(duration / num_slides, 1)
    prompt_text = PROMPT_3_SPEAKER_NOTES_AND_VISUALS.format(
        topic=topic,
        audience=audience,
        audience_guideline=guideline,
        duration=duration,
        minutes_per_slide=minutes_per_slide,
        slides_content_json=json.dumps(slides_content, indent=2),
    )
    raw_output = call_gemini(client, prompt_text, model_name=model_name)
    parsed_final = extract_json_from_response(raw_output)
    return {
        "prompt_name": "Prompt 3 – Speaker Notes and Visual Suggestions",
        "prompt_used": prompt_text,
        "output": parsed_final,
    }


def generate_presentation_chain(
    topic: str,
    audience: str,
    objectives: str,
    num_slides: int,
    duration: int,
    api_key: str | None = None,
    model_name: str | None = None,
) -> Dict[str, Any]:
    """
    Execute the complete 3-stage prompt chain:
        Stage 1 -> Stage 2 -> Stage 3
    Returns all stage outputs so they can be inspected and compared.
    """
    if audience not in AUDIENCE_GUIDELINES:
        raise ValueError(f"Unsupported audience '{audience}'. Choose from {list(AUDIENCE_GUIDELINES)}.")

    client = get_gemini_client(api_key=api_key)

    stage_1 = run_prompt_1_slide_planning(
        client=client,
        topic=topic,
        audience=audience,
        objectives=objectives,
        num_slides=num_slides,
        duration=duration,
        model_name=model_name,
    )

    stage_2 = run_prompt_2_slide_content(
        client=client,
        topic=topic,
        audience=audience,
        objectives=objectives,
        slide_plan=stage_1["output"],
        model_name=model_name,
    )

    stage_3 = run_prompt_3_speaker_notes_and_visuals(
        client=client,
        topic=topic,
        audience=audience,
        duration=duration,
        slides_content=stage_2["output"],
        model_name=model_name,
    )

    return {
        "stage_1": stage_1,
        "stage_2": stage_2,
        "stage_3": stage_3,
        "final_slides": stage_3["output"],
    }
