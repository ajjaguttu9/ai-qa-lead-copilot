
import json
from pathlib import Path

import streamlit as st

OUTPUT_DIR = Path("data/outputs")

st.set_page_config(
    page_title="AI QA Lead Copilot",
    page_icon="🧪",
    layout="wide"
)

st.title("AI QA Lead Copilot")
st.caption(
    "AI-powered support for requirement analysis, "
    "test strategy, defect triage and release review."
)


def load_report(filename):
    file_path = OUTPUT_DIR / filename

    if not file_path.exists():
        return None

    return json.loads(
        file_path.read_text(encoding="utf-8")
    )


def show_list(title, items):
    st.subheader(title)

    if items:
        for item in items:
            st.markdown(f"- {item}")
    else:
        st.write("No information available.")


# Sidebar navigation
page = st.sidebar.radio(
    "Select QA Module",
    [
        "Project Overview",
        "Requirement Analysis",
        "Test Strategy",
        "Defect Management",
        "Release Readiness"
    ]
)


if page == "Project Overview":

    st.header("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Agents", "4")
    col2.metric("Sample Defects", "3")
    col3.metric("Generated Reports", "6")

    st.info(
        "E-commerce Checkout Release - Version 2.0"
    )

    st.markdown("""
    ### Available QA capabilities

    - Requirement analysis and ambiguity detection
    - Test strategy generation
    - Defect triage and root-cause analysis
    - Consolidated release readiness review
    """)


elif page == "Requirement Analysis":

    st.header("Requirement Analysis")

    report = load_report("requirement_analysis.json")

    if report:
        st.write(report["feature_summary"])

        show_list(
            "Functional Requirements",
            report["functional_requirements"]
        )

        show_list(
            "Acceptance Criteria",
            report["acceptance_criteria"]
        )

        show_list(
            "Ambiguities",
            report["ambiguities"]
        )

        show_list(
            "Clarification Questions",
            report["clarification_questions"]
        )

        show_list(
            "Quality Risks",
            report["risks"]
        )

    else:
        st.warning("Requirement report not found.")


elif page == "Test Strategy":

    st.header("Test Strategy")

    report = load_report("test_strategy.json")

    if report:
        st.write(report["objective"])

        show_list("Scope", report["scope"])
        show_list("Out of Scope", report["out_of_scope"])
        show_list("Testing Types", report["testing_types"])
        show_list("Test Environment", report["test_environment"])
        show_list("Major Risks", report["major_risks"])
        show_list("Entry Criteria", report["entry_criteria"])
        show_list("Exit Criteria", report["exit_criteria"])

        st.subheader("Estimated Effort")
        st.write(report["estimated_effort"])

        show_list(
            "Resource Recommendations",
            report["resource_recommendations"]
        )

    else:
        st.warning("Test strategy report not found.")


elif page == "Defect Management":

    st.header("Defect Management")

    for defect_id in ["BUG-101", "BUG-102", "BUG-103"]:

        report = load_report(
            f"{defect_id}_assessment.json"
        )

        if report:
            with st.expander(
                f"{defect_id} - {report['summary']}"
            ):

                col1, col2 = st.columns(2)

                col1.metric(
                    "Severity",
                    report["recommended_severity"]
                )

                col2.metric(
                    "Priority",
                    report["recommended_priority"]
                )

                st.write("Business Impact")
                st.write(report["business_impact"])

                show_list(
                    "Likely Root Causes",
                    report["likely_root_causes"]
                )

                show_list(
                    "Investigation Steps",
                    report["investigation_steps"]
                )

                show_list(
                    "Preventive Actions",
                    report["preventive_actions"]
                )


elif page == "Release Readiness":

    st.header("QA Lead Release Review")

    report = load_report("qa_lead_review.json")

    if report:

        st.subheader("Overall Quality Summary")
        st.write(report["overall_quality_summary"])

        st.subheader("Release Recommendation")
        st.write(report["release_recommendation"])

        st.write(report["release_decision_rationale"])

        show_list(
            "Major Quality Risks",
            report["major_quality_risks"]
        )

        show_list(
            "Testing Gaps",
            report["testing_gaps"]
        )

        show_list(
            "Critical Defect Concerns",
            report["critical_defect_concerns"]
        )

        show_list(
            "Recommended QA Lead Actions",
            report["recommended_actions"]
        )

    else:
        st.warning("QA Lead review report not found.")
