# Prompt Chaining & Output Comparison (Case Study 37)

This document compares the three separate prompts used in `prompts.py` and shows how the output of each stage feeds into the next stage.

## 1. Side-by-Side Comparison of the Three Prompts

| Feature | Prompt 1: Slide Planning | Prompt 2: Slide Content Generation | Prompt 3: Speaker Notes & Visual Suggestions |
| :--- | :--- | :--- | :--- |
| **Role Assigned to AI** | Expert presentation planner | Expert presentation content writer | Presentation coach and visual designer |
| **Inputs Provided** | Topic, Target Audience, Audience Style Rule, Objectives, Slide Count, Duration | Topic, Audience, Style Rule, Objectives, **Stage 1 Slide Plan (JSON)** | Topic, Audience, Style Rule, Duration, Minutes/Slide, **Stage 2 Slide Content (JSON)** |
| **Primary Goal** | Decide slide sequence, section types (Title, Intro, Main, Supporting, Conclusion), and slide titles | Write `main_content` summary and 3–4 `bullet_points` for each planned slide | Write timed `speaker_notes` and practical `visual_suggestions` for each slide |
| **Output Format** | JSON array with `slide_number`, `section_type`, `slide_title`, `topic_focus` | JSON array adding `main_content` and `bullet_points` | JSON array adding `speaker_notes` and `visual_suggestions` |
| **Why Kept Separate?** | Ensures logical deck structure before writing details | Prevents cluttering slides and keeps bullets aligned with planned titles | Ensures speaker notes and visuals match the finalized slide text |

## 2. How Audience Adaptation Changes the Output

- **Students:** Prompts instruct the AI to use simple explanations, beginner-friendly language, and relatable examples.
- **Management:** Prompts instruct the AI to focus on key findings, strategic impact, metrics, risks, and decisions.
- **Clients:** Prompts instruct the AI to emphasize benefits, practical solutions, and persuasive value propositions.

## 3. Why Prompt Chaining Is Better Than a Single Prompt

1. **Higher Consistency:** Locking slide titles in Prompt 1 prevents the model from drifting off-topic in Prompt 2.
2. **Better Timing & Visual Alignment:** Prompt 3 sees the exact bullet points from Prompt 2 and the total duration, so speaker notes and visual suggestions directly match each slide.
3. **Easier Debugging & Viva Demonstration:** Each stage's prompt and JSON output can be inspected independently in the Streamlit UI (`Inspect & Compare the 3 Chained Prompts and Their Outputs`).
