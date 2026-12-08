"""
generate_pdf_report.py
----------------------
Generates documentation/final_report.pdf using ReportLab.
Includes:
1. Problem Statement & Objectives
2. Technologies Used
3. Prompt Engineering & Prompt Chaining Workflow (with workflow_diagram.png)
4. Implementation Overview
5. Testing & Content Verification Results (reads test_cases/test_results.md if available)
6. Conclusion
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def build_pdf_report() -> str:
    pdf_path = os.path.join(PROJECT_ROOT, "documentation", "final_report.pdf")
    diagram_path = os.path.join(PROJECT_ROOT, "documentation", "workflow_diagram.png")
    test_results_path = os.path.join(PROJECT_ROOT, "test_cases", "test_results.md")

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
    )

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    h1_style = styles["Heading1"]
    h2_style = styles["Heading2"]
    body_style = ParagraphStyle(
        "CustomBody",
        parent=styles["BodyText"],
        fontSize=10.5,
        leading=14,
        spaceAfter=8,
    )

    story = []

    # Cover / Title
    story.append(Paragraph("Case Study 37: AI-Based Presentation & Visual Content Production System", title_style))
    story.append(Paragraph("Subject: AI and Prompt Engineering (B.Tech CSE)", styles["Heading3"]))
    story.append(Spacer(1, 0.2 * inch))

    # 1. Problem Statement
    story.append(Paragraph("1. Problem Statement", h1_style))
    story.append(
        Paragraph(
            "A professional team frequently needs to present the same topic to different audiences—such as "
            "Students, Management, and Clients. Each audience requires a different tone, depth, and focus. "
            "Manually rewriting slides, speaker notes, and visual ideas for every audience is time-consuming. "
            "This project builds a simple AI-based system that adapts slide content, speaker notes, and visual "
            "suggestions to the target audience using user-supplied inputs.",
            body_style,
        )
    )

    # 2. Objectives
    story.append(Paragraph("2. Project Objectives", h1_style))
    objectives = [
        "• Accept topic, target audience (Students, Management, Clients), objectives, slide count, and duration.",
        "• Implement a transparent 3-stage Prompt Chaining workflow (Slide Planning → Content Generation → Speaker Notes & Visuals).",
        "• Validate generated content for topic relevance, audience alignment, objectives coverage, and consistency.",
        "• Require explicit human review and approval before export (avoiding false claims of automatic factual accuracy).",
        "• Generate an import-ready PowerPoint (.pptx) presentation and a Gamma/Canva transfer Markdown (.md) file.",
    ]
    for obj in objectives:
        story.append(Paragraph(obj, body_style))

    # 3. Technologies Used
    story.append(Paragraph("3. Technologies Used", h1_style))
    techs = [
        "• Python 3: Core programming language for modular logic and validation.",
        "• Streamlit: Beginner-friendly web interface with 8 clear workflow sections.",
        "• Google Gemini API (google-genai): Large Language Model for prompt chaining.",
        "• python-pptx: Automated generation of formatted 16:9 PowerPoint (.pptx) slides with speaker notes.",
        "• python-dotenv: Securely loads GEMINI_API_KEY from .env.",
        "• Matplotlib & ReportLab: Generates the workflow diagram and this final PDF report.",
    ]
    for t in techs:
        story.append(Paragraph(t, body_style))

    # 4. Prompt Engineering & Workflow
    story.append(Paragraph("4. Prompt Engineering & Chaining Workflow", h1_style))
    story.append(
        Paragraph(
            "Instead of a single monolithic prompt, the system chains three separate prompts in prompts.py: "
            "(1) Prompt 1 plans the slide sequence and titles; (2) Prompt 2 takes Prompt 1's JSON output to write "
            "main content and bullet points; (3) Prompt 3 takes Prompt 2's JSON output to generate timed speaker notes "
            "and visual suggestions. Keeping the three prompts separate makes them easy to inspect and compare.",
            body_style,
        )
    )
    if os.path.exists(diagram_path):
        story.append(Spacer(1, 0.1 * inch))
        story.append(Image(diagram_path, width=6.8 * inch, height=2.2 * inch))
        story.append(Spacer(1, 0.15 * inch))

    # 5. Implementation & Validation
    story.append(Paragraph("5. Implementation & Content Validation", h1_style))
    story.append(
        Paragraph(
            "The application is organized into four simple modules: app.py (Streamlit UI), prompts.py (3-stage prompt chain), "
            "content_validator.py (7 automated checks + factual accuracy disclaimer), and presentation_generator.py "
            "(.pptx builder and Gamma/Canva .md transfer export). After user approval, the system automatically builds "
            "the .pptx and .md files; uploading to Canva or pasting into Gamma is clearly documented as a manual import step.",
            body_style,
        )
    )

    # 6. Testing & Results
    story.append(Paragraph("6. Testing & Output Validation (5 Test Cases)", h1_style))
    if os.path.exists(test_results_path):
        with open(test_results_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        for line in lines:
            clean = line.strip()
            if not clean:
                continue
            if clean.startswith("## "):
                story.append(Paragraph(clean.replace("## ", ""), h2_style))
            elif clean.startswith("# "):
                continue
            else:
                story.append(Paragraph(clean.replace("**", ""), body_style))
    else:
        story.append(
            Paragraph(
                "Note: Run test_cases/run_5_tests.py with a valid GEMINI_API_KEY in .env, then re-run "
                "documentation/generate_pdf_report.py to embed the live 5-topic test results here.",
                body_style,
            )
        )

    # 7. Conclusion
    story.append(Paragraph("7. Conclusion", h1_style))
    story.append(
        Paragraph(
            "Case Study 37 demonstrates how structured prompt chaining, audience-specific style rules, automated "
            "validation checks, and human-in-the-loop approval work together to produce reliable, presentation-ready "
            "decks and platform-transfer files in a simple, easy-to-explain Python application.",
            body_style,
        )
    )

    doc.build(story)
    print(f"Generated {pdf_path}")
    return pdf_path


if __name__ == "__main__":
    build_pdf_report()
