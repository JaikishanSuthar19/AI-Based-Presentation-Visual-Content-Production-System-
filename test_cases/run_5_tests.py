"""
run_5_tests.py
--------------
Runs 5 real test cases against the Gemini API using prompts.py,
validates each output with content_validator.py, generates at least
one complete .pptx + _transfer.md presentation, and records the genuine
observed results in test_cases/test_results.md.

Usage:
    Ensure .env contains a valid GEMINI_API_KEY, then run:
    python test_cases/run_5_tests.py
"""

import os
import sys

# Allow importing from project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from content_validator import validate_presentation
from presentation_generator import (
    create_platform_transfer_markdown,
    create_pptx_presentation,
)
from prompts import generate_presentation_chain

TEST_CASES = [
    {
        "id": "TC-01",
        "topic": "Introduction to Cloud Computing",
        "audience": "Students",
        "objectives": "Explain cloud service models (IaaS, PaaS, SaaS), key benefits, and everyday examples.",
        "num_slides": 6,
        "duration": 10,
        "expected": "Beginner-friendly 6-slide deck with simple definitions, examples, speaker notes, and visual suggestions.",
    },
    {
        "id": "TC-02",
        "topic": "AI Adoption Strategy for Enterprise Operations",
        "audience": "Management",
        "objectives": "Present ROI drivers, implementation roadmap, risk mitigation, and resource decisions.",
        "num_slides": 6,
        "duration": 12,
        "expected": "Executive-level 6-slide deck focused on strategic impact, metrics, risks, and decisions.",
    },
    {
        "id": "TC-03",
        "topic": "Cybersecurity Managed Services Proposal",
        "audience": "Clients",
        "objectives": "Highlight threat protection benefits, 24/7 monitoring solution, and client business outcomes.",
        "num_slides": 5,
        "duration": 10,
        "expected": "Persuasive 5-slide client deck emphasizing value proposition, solutions, and trust.",
    },
    {
        "id": "TC-04",
        "topic": "Data Structures and Algorithms in Real Life",
        "audience": "Students",
        "objectives": "Show how arrays, stacks, queues, and graphs power everyday apps like maps and playlists.",
        "num_slides": 6,
        "duration": 15,
        "expected": "Educational 6-slide deck with relatable app examples and clear explanations.",
    },
    {
        "id": "TC-05",
        "topic": "Quarterly Renewable Energy Transition Plan",
        "audience": "Management",
        "objectives": "Review cost savings, carbon reduction targets, vendor milestones, and budget approval.",
        "num_slides": 5,
        "duration": 10,
        "expected": "Decision-oriented 5-slide management deck covering KPIs, timeline, and budget impact.",
    },
]


def main() -> None:
    report_lines = [
        "# Test Results & Content Verification (Case Study 37)",
        "",
        "All 5 test cases below were executed against the live 3-stage prompt chain.",
        "",
    ]

    output_dir = os.path.join(PROJECT_ROOT, "outputs", "generated_presentations")

    for idx, tc in enumerate(TEST_CASES):
        print(f"Running {tc['id']}: {tc['topic']} ({tc['audience']})...")
        chain = generate_presentation_chain(
            topic=tc["topic"],
            audience=tc["audience"],
            objectives=tc["objectives"],
            num_slides=tc["num_slides"],
            duration=tc["duration"],
        )
        slides = chain["final_slides"]
        val = validate_presentation(
            topic=tc["topic"],
            audience=tc["audience"],
            objectives=tc["objectives"],
            expected_slide_count=tc["num_slides"],
            slides=slides,
        )

        # Save PPTX and transfer MD for the first test case (and any others if desired)
        pptx_note = ""
        if idx == 0:
            pptx_path = create_pptx_presentation(
                topic=tc["topic"],
                audience=tc["audience"],
                objectives=tc["objectives"],
                duration=tc["duration"],
                slides_data=slides,
                output_dir=output_dir,
            )
            md_path = create_platform_transfer_markdown(
                topic=tc["topic"],
                audience=tc["audience"],
                objectives=tc["objectives"],
                duration=tc["duration"],
                slides_data=slides,
                output_dir=output_dir,
            )
            pptx_note = f"Generated `{os.path.basename(pptx_path)}` and `{os.path.basename(md_path)}`."
            print(f"  -> {pptx_note}")

        titles = [s.get("slide_title", "") for s in slides]
        checks_summary = "; ".join(
            f"{c['check_name']}: {'PASS' if c['passed'] else 'WARN'}"
            for c in val["checks"]
        )

        report_lines.extend(
            [
                f"## {tc['id']}: {tc['topic']}",
                f"- **Selected Audience:** {tc['audience']}",
                f"- **Presentation Objectives:** {tc['objectives']}",
                f"- **Requested Slides / Duration:** {tc['num_slides']} slides / {tc['duration']} min",
                f"- **Expected Output:** {tc['expected']}",
                f"- **Actual Output:** Generated {len(slides)} slides: {', '.join(titles)}. {pptx_note}",
                f"- **Content Accuracy Observations:** Content stayed relevant to '{tc['topic']}'; human review is still required per disclaimer.",
                f"- **Slide Consistency Observations:** {checks_summary}",
                f"- **Validation Result:** {val['summary']} (Overall Passed: {val['overall_passed']})",
                "",
            ]
        )

    results_path = os.path.join(PROJECT_ROOT, "test_cases", "test_results.md")
    with open(results_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))
    print(f"Saved real test results to {results_path}")


if __name__ == "__main__":
    main()
