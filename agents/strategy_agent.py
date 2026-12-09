
from pydantic import BaseModel
from utils.gemini_client import ask_gemini


class TestStrategy(BaseModel):
    objective: str
    scope: list[str]
    out_of_scope: list[str]
    testing_types: list[str]
    test_environment: list[str]
    test_data_needs: list[str]
    major_risks: list[str]
    entry_criteria: list[str]
    exit_criteria: list[str]
    estimated_effort: str
    resource_recommendations: list[str]


def generate_test_strategy(analysis: str) -> TestStrategy:

    prompt = f"""
    Act as an experienced QA Test Lead.

    Prepare a practical test strategy using this
    requirement analysis.

    Include:
    - Test objective
    - In-scope and out-of-scope areas
    - Testing types
    - Test environment requirements
    - Test data requirements
    - Major risks and mitigation considerations
    - Entry and exit criteria
    - A high-level effort estimate
    - Resource recommendations

    State assumptions behind estimates.
    Do not present estimates as confirmed commitments.
    Consider functional, integration, regression,
    compatibility, security and performance testing
    where relevant.

    Requirement analysis:
    {analysis}
    """

    return ask_gemini(prompt, TestStrategy)
