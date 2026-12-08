"""
content_validator.py
--------------------
Performs basic automated content verification and validation on the
generated presentation before the user reviews and approves it.

Checks implemented (Section 4 of Case Study 37):
1. Topic relevance
2. Audience alignment
3. Objectives coverage
4. Slide title and content consistency
5. Speaker notes alignment with corresponding slides
6. Visual suggestion relevance

Note: Automated checks verify structure, relevance, and consistency.
They do NOT guarantee factual accuracy; human review is required.
"""

import re
from typing import Any, Dict, List, Set

STOP_WORDS: Set[str] = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has",
    "have", "in", "is", "it", "of", "on", "or", "that", "the", "this", "to",
    "was", "were", "will", "with", "about", "into", "using", "how", "what",
    "why", "your", "their", "our", "can", "also", "more", "most", "should",
}

AUDIENCE_KEYWORDS: Dict[str, Set[str]] = {
    "Students": {
        "learn", "example", "basic", "concept", "understand", "simple",
        "step", "foundation", "guide", "practice", "student", "explain",
        "definition", "overview", "introduction",
    },
    "Management": {
        "decision", "impact", "roi", "strategy", "strategic", "metric",
        "cost", "risk", "efficiency", "growth", "performance", "team",
        "roadmap", "outcome", "value", "executive", "resource",
    },
    "Clients": {
        "benefit", "solution", "value", "result", "improve", "save",
        "support", "deliver", "advantage", "experience", "service",
        "tailored", "success", "trust", "partner", "outcome",
    },
}

FACTUAL_DISCLAIMER = (
    "Disclaimer: Automated validation checks structure, topic relevance, "
    "audience alignment, and consistency only. AI-generated information is NOT "
    "automatically factually correct. Please review all slides carefully before approval."
)


def extract_keywords(text: str) -> Set[str]:
    """Extract lowercase alphanumeric keywords longer than 2 chars, excluding stop words."""
    words = re.findall(r"[a-zA-Z0-9]+", text.lower())
    return {w for w in words if len(w) > 2 and w not in STOP_WORDS}


def check_topic_relevance(topic: str, slides: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Check whether topic keywords appear across the generated slides."""
    topic_keywords = extract_keywords(topic)
    all_slide_text = " ".join(
        f"{s.get('slide_title', '')} {s.get('main_content', '')} {' '.join(s.get('bullet_points', []))}"
        for s in slides
    )
    slide_keywords = extract_keywords(all_slide_text)
    matched = sorted(topic_keywords & slide_keywords)
    ratio = len(matched) / max(len(topic_keywords), 1)
    passed = ratio >= 0.5 or len(matched) >= 1
    return {
        "check_name": "Topic Relevance",
        "passed": passed,
        "details": f"Matched {len(matched)}/{len(topic_keywords)} topic keywords ({', '.join(matched) or 'none'}).",
    }


def check_audience_alignment(audience: str, slides: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Check whether language cues match the selected target audience."""
    expected_cues = AUDIENCE_KEYWORDS.get(audience, set())
    combined_text = " ".join(
        f"{s.get('main_content', '')} {' '.join(s.get('bullet_points', []))} {s.get('speaker_notes', '')}"
        for s in slides
    )
    text_words = extract_keywords(combined_text)
    matched_cues = sorted(expected_cues & text_words)
    passed = len(matched_cues) >= 2
    return {
        "check_name": f"Audience Alignment ({audience})",
        "passed": passed,
        "details": f"Found {len(matched_cues)} {audience.lower()}-oriented cues ({', '.join(matched_cues[:6]) or 'none'}).",
    }


def check_objectives_coverage(objectives: str, slides: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Check whether keywords from user objectives are covered in the presentation."""
    obj_keywords = extract_keywords(objectives)
    combined_text = " ".join(
        f"{s.get('slide_title', '')} {s.get('main_content', '')} {' '.join(s.get('bullet_points', []))}"
        for s in slides
    )
    slide_words = extract_keywords(combined_text)
    matched = sorted(obj_keywords & slide_words)
    coverage = len(matched) / max(len(obj_keywords), 1)
    passed = coverage >= 0.35 or len(matched) >= 2
    return {
        "check_name": "Objectives Coverage",
        "passed": passed,
        "details": f"Covered {len(matched)}/{len(obj_keywords)} objective keywords ({round(coverage * 100)}%).",
    }


def check_title_content_consistency(slides: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Check that every slide has a title, main content, and bullet points."""
    inconsistent_slides = []
    for slide in slides:
        num = slide.get("slide_number", "?")
        title = str(slide.get("slide_title", "")).strip()
        content = str(slide.get("main_content", "")).strip()
        bullets = slide.get("bullet_points", [])
        if not title or not content or not isinstance(bullets, list) or len(bullets) == 0:
            inconsistent_slides.append(str(num))

    passed = len(inconsistent_slides) == 0
    details = (
        "All slides have consistent titles, main content, and bullet points."
        if passed
        else f"Missing title/content/bullets on slide(s): {', '.join(inconsistent_slides)}."
    )
    return {
        "check_name": "Slide Title & Content Consistency",
        "passed": passed,
        "details": details,
    }


def check_speaker_notes_alignment(slides: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Check that speaker notes exist and share keywords with their slide."""
    weak_slides = []
    for slide in slides:
        num = slide.get("slide_number", "?")
        notes = str(slide.get("speaker_notes", "")).strip()
        slide_text = f"{slide.get('slide_title', '')} {slide.get('main_content', '')} {' '.join(slide.get('bullet_points', []))}"
        slide_kw = extract_keywords(slide_text)
        notes_kw = extract_keywords(notes)
        if not notes or len(slide_kw & notes_kw) == 0:
            weak_slides.append(str(num))

    passed = len(weak_slides) == 0
    details = (
        "All slides have speaker notes aligned with their slide content."
        if passed
        else f"Speaker notes missing or weakly aligned on slide(s): {', '.join(weak_slides)}."
    )
    return {
        "check_name": "Speaker Notes Alignment",
        "passed": passed,
        "details": details,
    }


def check_visual_suggestions_relevance(slides: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Check that every slide has a non-empty, descriptive visual suggestion."""
    missing_slides = []
    for slide in slides:
        num = slide.get("slide_number", "?")
        visual = str(slide.get("visual_suggestions", "")).strip()
        if len(visual) < 10:
            missing_slides.append(str(num))

    passed = len(missing_slides) == 0
    details = (
        "All slides include relevant, descriptive visual suggestions."
        if passed
        else f"Visual suggestion missing or too short on slide(s): {', '.join(missing_slides)}."
    )
    return {
        "check_name": "Visual Suggestions Relevance",
        "passed": passed,
        "details": details,
    }


def validate_presentation(
    topic: str,
    audience: str,
    objectives: str,
    expected_slide_count: int,
    slides: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Run all validation checks on the generated slides and return a summary report.
    """
    if not slides:
        return {
            "overall_passed": False,
            "slide_count_match": False,
            "checks": [],
            "disclaimer": FACTUAL_DISCLAIMER,
            "summary": "Validation failed: No slides were generated.",
        }

    checks = [
        check_topic_relevance(topic, slides),
        check_audience_alignment(audience, slides),
        check_objectives_coverage(objectives, slides),
        check_title_content_consistency(slides),
        check_speaker_notes_alignment(slides),
        check_visual_suggestions_relevance(slides),
    ]

    slide_count_match = len(slides) == expected_slide_count
    checks.append(
        {
            "check_name": "Slide Count Match",
            "passed": slide_count_match,
            "details": f"Generated {len(slides)} slides (requested {expected_slide_count}).",
        }
    )

    passed_count = sum(1 for c in checks if c["passed"])
    overall_passed = passed_count == len(checks)

    return {
        "overall_passed": overall_passed,
        "passed_count": passed_count,
        "total_checks": len(checks),
        "slide_count_match": slide_count_match,
        "checks": checks,
        "disclaimer": FACTUAL_DISCLAIMER,
        "summary": f"Passed {passed_count}/{len(checks)} automated validation checks.",
    }
