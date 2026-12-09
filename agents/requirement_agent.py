
from pydantic import BaseModel
from utils.gemini_client import ask_gemini


class RequirementAnalysis(BaseModel):
    feature_summary: str
    functional_requirements: list[str]
    acceptance_criteria: list[str]
    ambiguities: list[str]
    clarification_questions: list[str]
    risks: list[str]
    missing_test_scenarios: list[str]


def analyse_requirement(requirement: str) -> RequirementAnalysis:

    prompt = f"""
    Act as a senior QA Lead.

    Analyse the following software requirement.

    Identify:
    1. A short feature summary.
    2. Functional requirements.
    3. Measurable acceptance criteria.
    4. Ambiguous or incomplete requirements.
    5. Questions to ask the Product Owner.
    6. Potential quality and delivery risks.
    7. Important missing test scenarios.

    Do not invent business rules.
    Clearly identify assumptions.
    Focus on practical software testing.

    Requirement:
    {requirement}
    """

    return ask_gemini(prompt, RequirementAnalysis)
