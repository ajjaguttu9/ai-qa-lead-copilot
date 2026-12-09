
from pydantic import BaseModel
from utils.gemini_client import ask_gemini


class DefectAssessment(BaseModel):
    defect_id: str
    summary: str
    recommended_severity: str
    recommended_priority: str
    business_impact: str
    likely_root_causes: list[str]
    investigation_steps: list[str]
    corrective_actions: list[str]
    preventive_actions: list[str]
    qa_lead_recommendation: str
    confidence: str
    assumptions: list[str]


def triage_defect(defect: dict) -> DefectAssessment:

    prompt = f"""
    Act as a senior QA Lead conducting a defect triage.

    Review the defect and recommend:
    - Severity: Critical, High, Medium or Low.
    - Priority: P0, P1, P2 or P3.
    - Business impact.
    - Possible root causes.
    - Investigation steps.
    - Corrective actions.
    - Preventive actions.
    - QA Lead recommendation.
    - Confidence level and assumptions.

    Use the following principles:
    Severity reflects technical and business impact.
    Priority reflects urgency of fixing the issue.

    Do not claim a root cause is confirmed without
    supporting evidence. Separate hypotheses from facts.
    Do not make an unsupported release decision.

    Defect details:
    {defect}
    """

    return ask_gemini(prompt, DefectAssessment)
