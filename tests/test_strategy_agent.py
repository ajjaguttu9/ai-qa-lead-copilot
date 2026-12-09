
from unittest.mock import patch
from agents.strategy_agent import (
    generate_test_strategy,
    TestStrategy
)


def test_strategy_agent_returns_scope_and_criteria():

    expected = TestStrategy(
        objective="Validate checkout",
        scope=["Payment", "Coupon"],
        out_of_scope=["Warehouse operations"],
        testing_types=["Functional", "Regression"],
        test_environment=["Staging"],
        test_data_needs=["Valid and expired coupons"],
        major_risks=["Payment failure"],
        entry_criteria=["Build deployed"],
        exit_criteria=["Critical defects resolved"],
        estimated_effort="10 person-days, illustrative",
        resource_recommendations=["Two testers"]
    )

    with patch(
        "agents.strategy_agent.ask_gemini",
        return_value=expected
    ):

        result = generate_test_strategy("Analysis")

        assert "Payment" in result.scope
        assert result.exit_criteria
