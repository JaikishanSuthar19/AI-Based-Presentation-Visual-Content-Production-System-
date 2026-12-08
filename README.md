# Case Study 37: AI-Based Presentation & Visual Content Production System

A beginner-friendly Python + Streamlit application that generates audience-adapted presentations using **3-stage Prompt Chaining**, **automated content validation**, **human-in-the-loop approval**, and **PowerPoint (`.pptx`) + Gamma/Canva transfer export**.

---

## Project Folder Structure

```text
presentation-ai-system/
├── app.py                        # Streamlit web interface (Sections 1-8)
├── prompts.py                    # 3-stage prompt chaining & Gemini API calls
├── content_validator.py          # Automated content & consistency checks
├── presentation_generator.py     # .pptx builder & Gamma/Canva .md transfer export
├── requirements.txt              # Python dependencies
├── .env.example                  # Template for GEMINI_API_KEY
├── README.md                     # Setup, usage, and viva explanation
├── outputs/
│   └── generated_presentations/  # Exported .pptx and _transfer.md files
├── test_cases/
│   └── test_results.md           # 5 test case records & observations
└── documentation/
    ├── workflow_diagram.png      # Visual workflow diagram
    ├── prompt_comparisons.md     # Comparison of Prompts 1, 2, and 3
    ├── demo_video_script.md      # College demonstration script
    └── final_report.pdf          # Complete Case Study 37 PDF report
```

---

## How Each File Works

1. **`prompts.py`**:
   - Stores three separate prompt templates: `PROMPT_1_SLIDE_PLANNING`, `PROMPT_2_SLIDE_CONTENT`, and `PROMPT_3_SPEAKER_NOTES_AND_VISUALS`.
   - Adapts tone using `AUDIENCE_GUIDELINES` for **Students**, **Management**, and **Clients**.
   - Chains the stages so Stage 1's JSON output feeds Stage 2, and Stage 2's JSON output feeds Stage 3.
2. **`content_validator.py`**:
   - Runs 7 automated checks: Topic Relevance, Audience Alignment, Objectives Coverage, Title & Content Consistency, Speaker Notes Alignment, Visual Suggestions Relevance, and Slide Count Match.
   - Displays an explicit disclaimer that AI-generated information is **not** automatically factually correct.
3. **`presentation_generator.py`**:
   - Uses `python-pptx` to create a styled 16:9 `.pptx` deck with a Title Slide, Introduction, Main/Supporting slides, Conclusion, visual suggestion boxes, and embedded speaker notes.
   - Generates a structured `_transfer.md` file formatted for Gamma and Canva.
4. **`app.py`**:
   - Implements the 8-section Streamlit UI, including an expander to inspect and compare all 3 prompts and their outputs.

---

## Installation & Execution Commands

### 1. Create and activate a virtual environment
```bash
cd presentation-ai-system
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure the AI API key securely
1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and replace `your_gemini_api_key_here` with your real Google Gemini API key (from Google AI Studio).
3. **Never commit `.env` to Git** or share it publicly.

### 4. Run the Streamlit web application
```bash
streamlit run app.py
```

---

## Automated vs. Manual Steps for Platform Transfer (Gamma / Canva)

- **Automated:** Generating the formatted `.pptx` presentation (with embedded speaker notes) and the structured `_transfer.md` file after user approval.
- **Manual:** Uploading the `.pptx` to **Canva** (*Create a design → Import file*) or pasting/importing the `.md` / `.pptx` into **Gamma** (*Create new AI → Paste in text / Import file*). Direct API publishing to Gamma/Canva requires paid/enterprise credentials and is therefore not faked.
