# Case Study 37: Complete Presentation, Viva & Project Guide

**Course:** B.Tech CSE (2025–29) – Semester II  
**Subject:** AI and Prompt Engineering  
**Institution:** ITM Skills University – School of Future Tech  
**Project Title:** AI-Based Presentation & Visual Content Production System  

---

## 1. What Is This Project? (Layman Explanation)

Imagine you are asked to explain the exact same topic—for example, **Cloud Computing**—to three different groups:
1. **Students** (who need simple words and everyday examples),
2. **Management** (who want business impact, costs, risks, and decisions), and
3. **Clients** (who want clear benefits and solutions).

Doing this manually means writing three different slide decks, three sets of speaker notes, and thinking of diagrams for every slide.

**Our system automates this.** You enter the topic, choose the audience, write your objectives, and pick the number of slides and duration. The system uses **3-stage Prompt Chaining** with Google Gemini AI to:
1. Plan the slide order and titles,
2. Write audience-tailored slide content and bullet points, and
3. Write timed speaker notes and visual suggestions.

Then it **validates** the content, asks **you** to review and approve it, and automatically generates a ready-to-use **PowerPoint (`.pptx`)** file and a **Gamma/Canva transfer (`.md`)** file.

---

## 2. How Each File Works

| File / Folder | Role in Simple Words | What It Actually Does |
| :--- | :--- | :--- |
| **`app.py`** | The Website Screen | Runs the 8-section Streamlit web interface (`http://localhost:8501`) for inputs, audience selection, prompt inspection, review/approval, and downloads. |
| **`prompts.py`** | The AI Brain | Stores 3 separate prompt templates (`PROMPT_1_SLIDE_PLANNING`, `PROMPT_2_SLIDE_CONTENT`, `PROMPT_3_SPEAKER_NOTES_AND_VISUALS`) and `AUDIENCE_GUIDELINES`. Chains Stage 1 → Stage 2 → Stage 3 using `google-genai` with retry handling. |
| **`content_validator.py`** | The Quality Inspector | Runs 7 automated checks (topic relevance, audience alignment, objectives coverage, title/content consistency, speaker notes alignment, visual relevance, slide count match) and displays the factual accuracy disclaimer. |
| **`presentation_generator.py`** | The File Builder | Uses `python-pptx` to build a styled 16:9 `.pptx` deck with embedded speaker notes and visual suggestion boxes, plus a `_transfer.md` file formatted for Gamma/Canva. |
| **`.env`** | The Secret Vault | Stores `GEMINI_API_KEY` and `GEMINI_MODEL=gemini-3.5-flash-lite` securely outside the Python code. |
| **`outputs/generated_presentations/`** | The Export Folder | Saves generated `.pptx` and `_transfer.md` files. |
| **`test_cases/`** | The Testing Lab | Contains `run_5_tests.py` and `test_results.md` with 5 live test cases across Students, Management, and Clients. |
| **`documentation/`** | The Report & Docs | Contains `workflow_diagram.png`, `prompt_comparisons.md`, `demo_video_script.md`, `final_report.pdf`, and this guide. |

---

## 3. Complete System Workflow

![Workflow Diagram](./workflow_diagram.png)

1. **User Input & Audience (`app.py`)** — User enters Topic, Objectives, Slide Count, Duration, and selects `Students`, `Management`, or `Clients`.
2. **Prompt 1: Slide Planning (`prompts.py`)** — AI generates a JSON plan of slide numbers, section types (Title, Introduction, Main, Supporting, Conclusion), and titles.
3. **Prompt 2: Slide Content (`prompts.py`)** — Takes Prompt 1's JSON plan and writes `main_content` and `bullet_points` tailored to the selected audience.
4. **Prompt 3: Speaker Notes & Visuals (`prompts.py`)** — Takes Prompt 2's JSON slides and adds timed `speaker_notes` (based on `duration / num_slides`) and `visual_suggestions`.
5. **Content Validation (`content_validator.py`)** — Runs 7 automated checks and reminds the user that AI content is not automatically factually accurate.
6. **User Approval (`app.py`)** — User reviews all slides and checks the approval box before export is unlocked.
7. **Presentation Generation (`presentation_generator.py`)** — Generates the `.pptx` deck (with embedded speaker notes) and `_transfer.md`.
8. **Transfer to Platform** — Upload `.pptx` to Canva (*Import file*) or paste/import `_transfer.md` into Gamma (*Paste in text*).

---

## 4. How to Present Your Case Study (Step-by-Step Live Demo Script)

### Before You Start
Open a terminal and run:
```bash
cd /Users/jaikishansuthar/Desktop/AI-project/presentation-ai-system
./venv/bin/streamlit run app.py
```
Keep `http://localhost:8501` open in your browser, and also keep `documentation/workflow_diagram.png` and `outputs/generated_presentations/` ready to show.

### Demo Script (3–4 Minutes)

1. **Introduction (30 sec):**
   > *"Good morning/afternoon. My Case Study 37 is an AI-Based Presentation & Visual Content Production System. The problem is that a team often needs to present the same topic to Students, Management, and Clients—and each audience needs a different tone and focus. My system automates this using Python, Streamlit, and 3-stage Prompt Chaining."*

2. **Show Inputs & Audience Adaptation (30 sec):**
   - Point to **Sections 1 & 2** in the Streamlit app.
   - Enter Topic: `Introduction to Cloud Computing`, Objectives: `Explain IaaS, PaaS, SaaS and real-world benefits`, Slides: `6`, Duration: `10`.
   - Switch the dropdown between `Students`, `Management`, and `Clients` to show the **Style** box changing live. Select `Students` and click **Generate Presentation**.

3. **Show Prompt Chaining (45 sec):**
   - Open the expander **"Inspect & Compare the 3 Chained Prompts and Their Outputs"**.
   - > *"Here you can see all three prompts kept separate. Prompt 1 plans the slide titles, Prompt 2 uses Prompt 1's JSON output to write the content, and Prompt 3 uses Prompt 2's output to write timed speaker notes and visual suggestions."*

4. **Show Content, Validation & Human Approval (45 sec):**
   - Scroll through **Sections 4, 5, 6** showing a slide's content, bullets, speaker notes, and visual suggestion.
   - Point to **Section 7 (Content Review and Approval)**.
   - > *"Before exporting, `content_validator.py` runs 7 automated checks. Importantly, we explicitly display a disclaimer that AI content is not automatically factually correct, so the user must review and tick the approval checkbox."*
   - Tick the approval checkbox.

5. **Show Export & Platform Transfer (45 sec):**
   - Click **Build Export Files**, download the `.pptx` and `_transfer.md`, and open the `.pptx` to show the formatted slides and speaker notes.
   - > *"Generating the `.pptx` and `_transfer.md` files is automated. To transfer to Canva or Gamma, the user imports the `.pptx` into Canva or pastes the `.md` into Gamma—we keep automated and manual steps clearly separated without faking any API."*

---

## 5. Mapping to the 20-Mark Evaluation Rubric

| Evaluation Parameter | Marks | What to Show & Highlight |
| :--- | :---: | :--- |
| **Working Prototype & Implementation** | 5 | Live Streamlit app (`app.py`), clean modular code (`prompts.py`, `content_validator.py`, `presentation_generator.py`), secure `.env` key loading. |
| **Prompt Engineering & Workflow Design** | 5 | `workflow_diagram.png`, the 3-prompt comparison expander in the UI, `prompt_comparisons.md`, and audience adaptation across Students/Management/Clients. |
| **Output Validation & Testing** | 5 | 7 automated checks + factual accuracy disclaimer + human approval gate, plus `test_cases/test_results.md` showing 5 live topics passing 7/7 checks. |
| **Automation, Demonstration & Explanation** | 5 | Automated `.pptx` (with speaker notes) + `_transfer.md` generation, honest explanation of Canva/Gamma import, `final_report.pdf`, and clear viva answers. |

---

## 6. Viva Questions & Answers (Easy to Remember)

**Q1. What is Prompt Chaining, and why did you use 3 prompts instead of 1?**  
**A:** Prompt Chaining means splitting one complex task into smaller prompts where the output of one prompt becomes the input of the next. I used 3 prompts—(1) Slide Planning, (2) Slide Content, and (3) Speaker Notes & Visuals—because it keeps slide titles consistent, prevents clutter, and ensures speaker notes and visuals match the exact finalized slide text.

**Q2. How does your system adapt content for different audiences?**  
**A:** In `prompts.py`, `AUDIENCE_GUIDELINES` injects different instructions into all 3 prompts: simple educational examples for **Students**, ROI/risks/decisions for **Management**, and benefits/solutions for **Clients**.

**Q3. Can your system guarantee that the AI-generated facts are 100% true?**  
**A:** No. Our validator checks structure, topic relevance, audience alignment, objectives coverage, and slide consistency, and explicitly displays a disclaimer that AI-generated information is not automatically factually correct. That is why human review and approval are mandatory before export.

**Q4. How do you handle the transfer to Gamma or Canva? Is it fully automated?**  
**A:** Generating the import-ready `.pptx` (with embedded speaker notes) and the structured `_transfer.md` file is fully automated. Uploading the `.pptx` into Canva (*Import file*) or pasting the `_transfer.md` into Gamma (*Paste in text*) is a manual import step because direct API publishing requires paid/enterprise platform credentials, and we did not fake an API integration.

**Q5. How do you keep your AI API key secure?**  
**A:** The `GEMINI_API_KEY` is stored in a `.env` file and loaded at runtime using `python-dotenv` (`load_dotenv(override=True)`), never hardcoded in source files or committed to Git.

**Q6. What happens if the AI API is temporarily busy (e.g., 503 error)?**  
**A:** `call_gemini()` in `prompts.py` includes automatic retry with backoff for transient `503` / `429` errors so temporary traffic spikes don't crash the generation.

**Q7. What did your 5 test cases show?**  
**A:** I tested 5 different topics across Students, Management, and Clients using `test_cases/run_5_tests.py`. All 5 test cases passed 7/7 automated validation checks and adapted their tone and structure to each audience (recorded in `test_cases/test_results.md`).

---

## 7. Final Submission Checklist (Case Study 37)

- [x] **1. Working presentation generation workflow:** `app.py`, `prompts.py`, `content_validator.py`, `presentation_generator.py`
- [x] **2. Three prompts and output comparisons:** `prompts.py` + `documentation/prompt_comparisons.md` + UI expander
- [x] **3. Minimum one complete presentation:** `outputs/generated_presentations/introduction_to_cloud_computing_students_20261208_211636.pptx`
- [x] **4. Five test cases and content verification:** `test_cases/run_5_tests.py` & `test_cases/test_results.md`
- [x] **5. Workflow diagram and automation evidence:** `documentation/workflow_diagram.png` & `_transfer.md` / `.pptx` exports
- [x] **6. Final PDF report and demonstration script:** `documentation/final_report.pdf` & `documentation/demo_video_script.md`
