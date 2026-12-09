
from unittest.mock import patch
from agents.defect_agent import (
    triage_defect,
    DefectAssessment
)


def test_defect_agent_returns_triage():

    expected = DefectAssessment(
        defect_id="BUG-101",
        summary="Order confirmation missing",
        recommended_severity="Critical",
        recommended_priority="P1",
        business_impact="Customer payment risk",
        likely_root_causes=["Order persistence failure"],
        investigation_steps=["Review payment logs"],
        corrective_actions=["Fix order creation flow"],
        preventive_actions=["Add payment reconciliation tests"],
        qa_lead_recommendation="Investigate before release",
        confidence="Medium",
        assumptions=["Payment gateway success is confirmed"]
    )

    defect = {
        "defect_id": "BUG-101",
        "title": "Order confirmation missing"
    }

    with patch(
        "agents.defect_agent.ask_gemini",
        return_value=expected
    ):

        result = triage_defect(defect)

        assert result.defect_id == "BUG-101"
        assert result.recommended_severity == "Critical"
        assert result.assumptions
