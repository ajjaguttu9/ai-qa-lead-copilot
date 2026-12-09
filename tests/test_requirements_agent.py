
from unittest.mock import patch
from agents.requirement_agent import (
    analyse_requirement,
    RequirementAnalysis
)


def test_requirement_agent_returns_analysis():

    expected = RequirementAnalysis(
        feature_summary="Checkout feature",
        functional_requirements=["Apply coupon"],
        acceptance_criteria=["Valid coupon applies discount"],
        ambiguities=["Coupon expiry behaviour unclear"],
        clarification_questions=["Can coupons be combined?"],
        risks=["Incorrect discount calculation"],
        missing_test_scenarios=["Expired coupon"]
    )

    with patch(
        "agents.requirement_agent.ask_gemini",
        return_value=expected
    ) as mocked:

        result = analyse_requirement("Checkout feature")

        assert result.feature_summary == "Checkout feature"
        assert "Expired coupon" in result.missing_test_scenarios
        mocked.assert_called_once()
