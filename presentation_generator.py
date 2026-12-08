"""
presentation_generator.py
-------------------------
Generates:
1. A formatted PowerPoint (.pptx) presentation using python-pptx, including
   title slide, content slides, bullet points, visual suggestion boxes,
   and embedded speaker notes.
2. An import-ready Markdown (.md) transfer package formatted for platforms
   such as Gamma and Canva (honest, reliable alternative when direct platform
   API credentials are not configured).
"""

import os
import re
from datetime import datetime
from typing import Any, Dict, List, Tuple

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

# Simple audience-based color themes (Primary, Accent, Light Background)
AUDIENCE_COLORS: Dict[str, Tuple[RGBColor, RGBColor, RGBColor]] = {
    "Students": (
        RGBColor(30, 64, 175),    # Deep Blue
        RGBColor(59, 130, 246),   # Bright Blue
        RGBColor(239, 246, 255),  # Light Blue tint
    ),
    "Management": (
        RGBColor(15, 23, 42),     # Slate Navy
        RGBColor(71, 85, 105),    # Slate Gray
        RGBColor(241, 245, 249),  # Light Slate tint
    ),
    "Clients": (
        RGBColor(15, 118, 110),   # Deep Teal
        RGBColor(20, 184, 166),   # Bright Teal
        RGBColor(240, 253, 250),  # Light Teal tint
    ),
}


def sanitize_filename(name: str) -> str:
    """Convert a topic string into a safe filename."""
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "_", name.strip().lower())
    return cleaned.strip("_")[:50] or "presentation"


def create_pptx_presentation(
    topic: str,
    audience: str,
    objectives: str,
    duration: int,
    slides_data: List[Dict[str, Any]],
    output_dir: str = "outputs/generated_presentations",
) -> str:
    """
    Build a 16:9 PowerPoint (.pptx) file from the approved slide data
    and return the saved file path.
    """
    os.makedirs(output_dir, exist_ok=True)
    primary_color, accent_color, light_bg = AUDIENCE_COLORS.get(
        audience, AUDIENCE_COLORS["Students"]
    )

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    for index, slide_info in enumerate(slides_data):
        slide = prs.slides.add_slide(blank_layout)
        slide_num = slide_info.get("slide_number", index + 1)
        section_type = slide_info.get("section_type", "Content")
        title_text = slide_info.get("slide_title", f"Slide {slide_num}")
        main_content = slide_info.get("main_content", "")
        bullets = slide_info.get("bullet_points", [])
        speaker_notes = slide_info.get("speaker_notes", "")
        visual_suggestion = slide_info.get("visual_suggestions", "")

        # Slide 1: Dedicated Title Slide layout
        if index == 0:
            bg_shape = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5)
            )
            bg_shape.fill.solid()
            bg_shape.fill.fore_color.rgb = primary_color
            bg_shape.line.fill.background()

            # Title text box
            title_box = slide.shapes.add_textbox(
                Inches(1.0), Inches(1.8), Inches(11.3), Inches(1.8)
            )
            tf = title_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = title_text
            p.font.size = Pt(40)
            p.font.bold = True
            p.font.color.rgb = RGBColor(255, 255, 255)

            # Subtitle / Audience & Duration
            sub_box = slide.shapes.add_textbox(
                Inches(1.0), Inches(3.7), Inches(11.3), Inches(1.2)
            )
            stf = sub_box.text_frame
            stf.word_wrap = True
            sp = stf.paragraphs[0]
            sp.text = f"Target Audience: {audience}  |  Duration: {duration} minutes  |  Slides: {len(slides_data)}"
            sp.font.size = Pt(20)
            sp.font.color.rgb = RGBColor(226, 232, 240)

            # Objectives summary on Title Slide
            obj_box = slide.shapes.add_textbox(
                Inches(1.0), Inches(4.8), Inches(11.3), Inches(1.8)
            )
            otf = obj_box.text_frame
            otf.word_wrap = True
            op = otf.paragraphs[0]
            op.text = f"Objectives: {objectives}"
            op.font.size = Pt(16)
            op.font.color.rgb = RGBColor(241, 245, 249)

        else:
            # Top header bar
            header = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15)
            )
            header.fill.solid()
            header.fill.fore_color.rgb = primary_color
            header.line.fill.background()

            # Header Title
            ht_box = slide.shapes.add_textbox(
                Inches(0.7), Inches(0.2), Inches(9.5), Inches(0.8)
            )
            htf = ht_box.text_frame
            htf.word_wrap = True
            hp = htf.paragraphs[0]
            hp.text = title_text
            hp.font.size = Pt(26)
            hp.font.bold = True
            hp.font.color.rgb = RGBColor(255, 255, 255)

            # Section badge on top-right
            badge_box = slide.shapes.add_textbox(
                Inches(10.3), Inches(0.3), Inches(2.4), Inches(0.5)
            )
            btf = badge_box.text_frame
            bp = btf.paragraphs[0]
            bp.text = f"{section_type} | {slide_num}/{len(slides_data)}"
            bp.font.size = Pt(14)
            bp.font.bold = True
            bp.font.color.rgb = RGBColor(226, 232, 240)

            # Main Content Summary Box
            summary_box = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), Inches(1.4), Inches(11.9), Inches(1.2)
            )
            summary_box.fill.solid()
            summary_box.fill.fore_color.rgb = light_bg
            summary_box.line.color.rgb = accent_color
            stf = summary_box.text_frame
            stf.word_wrap = True
            stf.margin_left = Inches(0.2)
            stf.margin_right = Inches(0.2)
            stf.margin_top = Inches(0.15)
            sp = stf.paragraphs[0]
            sp.text = main_content
            sp.font.size = Pt(17)
            sp.font.color.rgb = RGBColor(30, 41, 59)

            # Bullet Points Area
            bullet_box = slide.shapes.add_textbox(
                Inches(0.8), Inches(2.85), Inches(11.7), Inches(2.9)
            )
            btf = bullet_box.text_frame
            btf.word_wrap = True
            for b_idx, bullet in enumerate(bullets):
                bp = btf.paragraphs[0] if b_idx == 0 else btf.add_paragraph()
                bp.text = f"•  {bullet}"
                bp.font.size = Pt(18)
                bp.font.color.rgb = RGBColor(15, 23, 42)
                bp.space_after = Pt(10)

            # Visual Suggestion Footer Box
            vis_box = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), Inches(6.05), Inches(11.9), Inches(1.05)
            )
            vis_box.fill.solid()
            vis_box.fill.fore_color.rgb = RGBColor(248, 250, 252)
            vis_box.line.color.rgb = accent_color
            vtf = vis_box.text_frame
            vtf.word_wrap = True
            vtf.margin_left = Inches(0.2)
            vtf.margin_top = Inches(0.1)
            vp = vtf.paragraphs[0]
            vp.text = f"Visual Suggestion: {visual_suggestion}"
            vp.font.size = Pt(13)
            vp.font.italic = True
            vp.font.color.rgb = RGBColor(51, 65, 85)

        # Embed Speaker Notes into the PowerPoint slide
        notes_slide = slide.notes_slide
        notes_tf = notes_slide.notes_text_frame
        notes_tf.text = speaker_notes

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{sanitize_filename(topic)}_{audience.lower()}_{timestamp}.pptx"
    filepath = os.path.join(output_dir, filename)
    prs.save(filepath)
    return filepath


def create_platform_transfer_markdown(
    topic: str,
    audience: str,
    objectives: str,
    duration: int,
    slides_data: List[Dict[str, Any]],
    output_dir: str = "outputs/generated_presentations",
) -> str:
    """
    Generate a clean, structured Markdown (.md) transfer package formatted
    for direct paste/import into Gamma ('Paste in text') or Canva.
    """
    os.makedirs(output_dir, exist_ok=True)
    lines = [
        f"# {topic}",
        f"**Target Audience:** {audience} | **Duration:** {duration} minutes",
        f"**Objectives:** {objectives}",
        "",
        "---",
        "",
    ]

    for slide in slides_data:
        num = slide.get("slide_number", "")
        section = slide.get("section_type", "Slide")
        title = slide.get("slide_title", "")
        main_content = slide.get("main_content", "")
        bullets = slide.get("bullet_points", [])
        notes = slide.get("speaker_notes", "")
        visual = slide.get("visual_suggestions", "")

        lines.append(f"## Slide {num} ({section}): {title}")
        lines.append("")
        if main_content:
            lines.append(main_content)
            lines.append("")
        for b in bullets:
            lines.append(f"- {b}")
        lines.append("")
        lines.append(f"> **Visual Suggestion:** {visual}")
        lines.append(f"> **Speaker Notes:** {notes}")
        lines.append("")
        lines.append("---")
        lines.append("")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{sanitize_filename(topic)}_{audience.lower()}_{timestamp}_transfer.md"
    filepath = os.path.join(output_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return filepath
