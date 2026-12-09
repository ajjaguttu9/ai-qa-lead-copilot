
from pydantic import BaseModel
from utils.gemini_client import ask_gemini


class QAReview(BaseModel):
    overall_quality_summary: str
    major_quality_risks: list[str]
    testing_gaps: list[str]
    critical_defect_concerns: list[str]
    recommended_actions: list[str]
    release_recommendation: str
    release_decision_rationale: str


def generate_qa_review(
    requirement_analysis: str,
    test_strategy: str,
    defect_assessments: str
) -> QAReview:

    prompt = f"""
    Act as an experienced QA Manager reviewing a release.

    Review all three reports.

    Provide:
    1. Overall quality summary.
    2. Major quality risks.
    3. Missing testing activities.
    4. Critical defect concerns.
    5. Recommended QA Lead actions.
    6. Release recommendation:
       Go, No-Go, or Conditional Go.
    7. Reasoning behind the recommendation.

    Do not assume tests have passed unless evidence
    explicitly confirms their execution.
    Do not treat AI-generated recommendations as
    confirmed facts.

    REQUIREMENT ANALYSIS:
    {requirement_analysis}

    TEST STRATEGY:
    {test_strategy}

    DEFECT ASSESSMENTS:
    {defect_assessments}
    """

    return ask_gemini(prompt, QAReview)
