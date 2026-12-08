"""
app.py
------
Streamlit web application for Case Study 37:
AI-Based Presentation & Visual Content Production System.

Sections included:
1. Presentation Input
2. Audience Selection
3. Generate Presentation (with 3-Stage Prompt Chaining & Comparison)
4. Generated Slide Content
5. Speaker Notes
6. Visual Suggestions
7. Content Review and Approval
8. Export or Transfer Presentation
"""

import os
import streamlit as st
from dotenv import load_dotenv

from content_validator import validate_presentation
from presentation_generator import (
    create_platform_transfer_markdown,
    create_pptx_presentation,
)
from prompts import AUDIENCE_GUIDELINES, generate_presentation_chain

load_dotenv(override=True)

st.set_page_config(
    page_title="AI Presentation & Visual Content System",
    page_icon="📊",
    layout="wide",
)

# Initialize session state keys
for key, default in [
    ("chain_result", None),
    ("validation_result", None),
    ("is_approved", False),
    ("pptx_path", None),
    ("md_path", None),
    ("last_inputs", None),
]:
    if key not in st.session_state:
        st.session_state[key] = default

st.title("AI-Based Presentation & Visual Content Production System")
st.caption("Case Study 37 | Prompt Chaining, Audience Adaptation, Validation & Export")

# Sidebar: API Key Configuration
with st.sidebar:
    st.header("API Configuration")
    env_key = os.getenv("GEMINI_API_KEY", "")
    api_key_input = st.text_input(
        "Gemini API Key (optional if set in .env)",
        value="" if env_key and env_key != "your_gemini_api_key_here" else "",
        type="password",
        help="Reads GEMINI_API_KEY from .env automatically if left blank.",
    )
    if env_key and env_key != "your_gemini_api_key_here":
        st.success("GEMINI_API_KEY loaded from .env")
    elif api_key_input:
        st.success("Using API key entered above")
    else:
        st.warning("No API key found. Add GEMINI_API_KEY to .env or enter it here.")

    st.markdown("---")
    st.markdown("**Workflow:**")
    st.markdown(
        "1. Input & Audience\n"
        "2. Prompt 1: Slide Planning\n"
        "3. Prompt 2: Slide Content\n"
        "4. Prompt 3: Notes & Visuals\n"
        "5. Validation & User Approval\n"
        "6. Export (.pptx & Gamma/Canva .md)"
    )

# ==============================================================================
# 1. PRESENTATION INPUT & 2. AUDIENCE SELECTION
# ==============================================================================
st.header("1. Presentation Input & 2. Audience Selection")

col1, col2 = st.columns([2, 1])

with col1:
    topic = st.text_input(
        "Presentation Topic",
        placeholder="e.g., Introduction to Cloud Computing",
    )
    objectives = st.text_area(
        "Presentation Objectives",
        placeholder="e.g., Explain cloud service models, key benefits, and real-world use cases.",
        height=100,
    )

with col2:
    audience = st.selectbox(
        "Target Audience",
        options=list(AUDIENCE_GUIDELINES.keys()),
    )
    st.info(f"**Style:** {AUDIENCE_GUIDELINES[audience]}")
    num_slides = st.number_input("Number of Slides", min_value=4, max_value=15, value=6, step=1)
    duration = st.number_input("Presentation Duration (minutes)", min_value=3, max_value=60, value=10, step=1)

# ==============================================================================
# 3. GENERATE PRESENTATION
# ==============================================================================
st.header("3. Generate Presentation")

if st.button("Generate Presentation (Run 3-Stage Prompt Chain)", type="primary"):
    if not topic.strip() or not objectives.strip():
        st.error("Please enter both a Presentation Topic and Presentation Objectives.")
    else:
        st.session_state.is_approved = False
        st.session_state.pptx_path = None
        st.session_state.md_path = None

        with st.spinner("Running Prompt 1 (Planning) -> Prompt 2 (Content) -> Prompt 3 (Notes & Visuals)..."):
            try:
                chain_result = generate_presentation_chain(
                    topic=topic.strip(),
                    audience=audience,
                    objectives=objectives.strip(),
                    num_slides=int(num_slides),
                    duration=int(duration),
                    api_key=api_key_input.strip() or None,
                )
                validation_result = validate_presentation(
                    topic=topic.strip(),
                    audience=audience,
                    objectives=objectives.strip(),
                    expected_slide_count=int(num_slides),
                    slides=chain_result["final_slides"],
                )
                st.session_state.chain_result = chain_result
                st.session_state.validation_result = validation_result
                st.session_state.last_inputs = {
                    "topic": topic.strip(),
                    "audience": audience,
                    "objectives": objectives.strip(),
                    "num_slides": int(num_slides),
                    "duration": int(duration),
                }
                st.success("Presentation generated and validated successfully!")
            except Exception as exc:
                st.error(f"Generation failed: {exc}")

# Display results if available
if st.session_state.chain_result:
    chain = st.session_state.chain_result
    slides = chain["final_slides"]
    inputs = st.session_state.last_inputs

    # Prompt Chaining Comparison Expander
    with st.expander("Inspect & Compare the 3 Chained Prompts and Their Outputs", expanded=False):
        p_col1, p_col2, p_col3 = st.columns(3)
        with p_col1:
            st.subheader("Prompt 1: Slide Planning")
            st.text_area("Prompt 1 Input", chain["stage_1"]["prompt_used"], height=180, key="p1_in")
            st.json(chain["stage_1"]["output"])
        with p_col2:
            st.subheader("Prompt 2: Content Generation")
            st.text_area("Prompt 2 Input", chain["stage_2"]["prompt_used"], height=180, key="p2_in")
            st.json(chain["stage_2"]["output"])
        with p_col3:
            st.subheader("Prompt 3: Notes & Visuals")
            st.text_area("Prompt 3 Input", chain["stage_3"]["prompt_used"], height=180, key="p3_in")
            st.json(chain["stage_3"]["output"])

    # ==========================================================================
    # 4. GENERATED SLIDE CONTENT, 5. SPEAKER NOTES, 6. VISUAL SUGGESTIONS
    # ==========================================================================
    st.header("4. Generated Slide Content, 5. Speaker Notes & 6. Visual Suggestions")

    for slide in slides:
        s_num = slide.get("slide_number", "")
        s_type = slide.get("section_type", "Content")
        s_title = slide.get("slide_title", "Untitled")

        with st.container(border=True):
            st.subheader(f"Slide {s_num} ({s_type}): {s_title}")
            c_left, c_right = st.columns([3, 2])

            with c_left:
                st.markdown("**4. Main Slide Content:**")
                st.write(slide.get("main_content", ""))
                st.markdown("**Important Bullet Points:**")
                for bullet in slide.get("bullet_points", []):
                    st.markdown(f"- {bullet}")

            with c_right:
                st.markdown("**5. Speaker Notes:**")
                st.info(slide.get("speaker_notes", ""))
                st.markdown("**6. Visual Suggestions:**")
                st.success(slide.get("visual_suggestions", ""))

    # ==========================================================================
    # 7. CONTENT REVIEW AND APPROVAL
    # ==========================================================================
    st.header("7. Content Review and Approval")

    val = st.session_state.validation_result
    st.warning(val["disclaimer"])
    st.write(f"**Validation Summary:** {val['summary']}")

    for check in val["checks"]:
        icon = "✅" if check["passed"] else "⚠️"
        st.write(f"{icon} **{check['check_name']}**: {check['details']}")

    st.session_state.is_approved = st.checkbox(
        "I have reviewed the generated slides, speaker notes, and visual suggestions, and approve this content for export.",
        value=st.session_state.is_approved,
    )

    # ==========================================================================
    # 8. EXPORT OR TRANSFER PRESENTATION
    # ==========================================================================
    st.header("8. Export or Transfer Presentation")

    if not st.session_state.is_approved:
        st.info("Please complete the Content Review and check the approval box above before exporting.")
    else:
        if st.button("Build Export Files (.pptx + Gamma/Canva Transfer .md)"):
            pptx_path = create_pptx_presentation(
                topic=inputs["topic"],
                audience=inputs["audience"],
                objectives=inputs["objectives"],
                duration=inputs["duration"],
                slides_data=slides,
            )
            md_path = create_platform_transfer_markdown(
                topic=inputs["topic"],
                audience=inputs["audience"],
                objectives=inputs["objectives"],
                duration=inputs["duration"],
                slides_data=slides,
            )
            st.session_state.pptx_path = pptx_path
            st.session_state.md_path = md_path
            st.success("Presentation and platform-transfer files generated!")

        if st.session_state.pptx_path and st.session_state.md_path:
            d_col1, d_col2 = st.columns(2)
            with d_col1:
                with open(st.session_state.pptx_path, "rb") as f:
                    st.download_button(
                        label="Download PowerPoint (.pptx)",
                        data=f,
                        file_name=os.path.basename(st.session_state.pptx_path),
                        mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                    )
            with d_col2:
                with open(st.session_state.md_path, "rb") as f:
                    st.download_button(
                        label="Download Gamma / Canva Transfer (.md)",
                        data=f,
                        file_name=os.path.basename(st.session_state.md_path),
                        mime="text/markdown",
                    )

            st.markdown(
                """
                **How Transfer Works (Automated vs. Manual Steps):**
                - **Automated:** The system automatically builds a formatted `.pptx` deck (with embedded speaker notes) and a structured `.md` transfer file.
                - **Transfer to Canva (Manual Import):** Open Canva → *Create a design* → *Import file* → upload the `.pptx` file.
                - **Transfer to Gamma (Manual Paste/Import):** Open Gamma → *Create new AI* → *Paste in text* (or *Import file*) → paste the `.md` transfer file or upload the `.pptx`.
                """
            )
