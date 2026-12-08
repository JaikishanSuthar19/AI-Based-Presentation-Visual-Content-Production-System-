# Demonstration Video Sequence & Script (Case Study 37)

**Recommended Video Length:** 3 to 4 minutes

## Scene 1: Introduction & Problem Statement (0:00 – 0:35)
- **Visual:** Show the `README.md` or project folder structure in VS Code / terminal.
- **Narration:** "Hello, I am presenting Case Study 37: AI-Based Presentation and Visual Content Production System. Often, the same topic needs to be presented differently to Students, Management, or Clients. This system uses a 3-stage prompt chaining workflow to generate audience-adapted slide content, speaker notes, and visual suggestions, validates the output, and exports an import-ready presentation."

## Scene 2: Launching the Streamlit App (0:35 – 1:00)
- **Visual:** Run `streamlit run app.py` in the terminal and open `http://localhost:8501`. Point out the sidebar showing `GEMINI_API_KEY loaded from .env`.
- **Narration:** "Here is our clean Streamlit web interface. The Gemini API key is loaded securely from the `.env` file."

## Scene 3: Entering Inputs & Selecting Audience (1:00 – 1:30)
- **Visual:** Enter Topic (e.g., *Introduction to Cloud Computing*), Objectives, Number of Slides (`6`), Duration (`10` minutes), and select **Students** as the Target Audience.
- **Narration:** "We enter the topic, objectives, slide count, and duration, and select Students as our target audience. Notice how the audience guideline updates automatically."

## Scene 4: Running the 3-Stage Prompt Chain (1:30 – 2:15)
- **Visual:** Click **Generate Presentation**. Once complete, expand **Inspect & Compare the 3 Chained Prompts and Their Outputs**.
- **Narration:** "Clicking Generate runs our three chained prompts in sequence: Prompt 1 plans the slide structure, Prompt 2 writes the main content and bullet points using Prompt 1's output, and Prompt 3 generates timed speaker notes and visual suggestions using Prompt 2's output."

## Scene 5: Reviewing Slides, Validation & Approval (2:15 – 2:55)
- **Visual:** Scroll through Sections 4, 5, 6, and 7. Highlight the validation checks and the factual accuracy disclaimer, then check the approval checkbox.
- **Narration:** "Every slide shows its main content, bullet points, speaker notes, and visual suggestion. In Section 7, automated checks verify topic relevance, audience alignment, objectives coverage, and slide consistency. Because AI content is not automatically factually correct, the user must review and approve before exporting."

## Scene 6: Exporting & Platform Transfer (2:55 – 3:30)
- **Visual:** Click **Build Export Files**, download the `.pptx` and `_transfer.md` files, and open the `.pptx` in PowerPoint / LibreOffice / Keynote to show the formatted slides and speaker notes.
- **Narration:** "After approval, the system generates an import-ready PowerPoint `.pptx` file with embedded speaker notes and a structured Markdown `.md` file that can be uploaded to Canva or pasted into Gamma. Thank you!"
