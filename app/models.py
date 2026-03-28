from __future__ import annotations

from typing import Callable, List, Optional

from pydantic import BaseModel, Field


class ControlDefinition(BaseModel):
    control_id: str
    title: str
    description: str
    keywords: List[str]
    questionnaire_key: Optional[str] = None
    safeguards: List[str]
    criticality: str = "medium"


class Finding(BaseModel):
    control_id: str
    title: str
    status: str
    rationale: str
    evidence_hits: List[str] = Field(default_factory=list)
    safeguards: List[str] = Field(default_factory=list)
    evidence_confidence: str = "low"
    priority_score: int = 0


class AssessmentSummary(BaseModel):
    assessment_id: str
    company_name: str
    assessment_name: str
    readiness_score: int
    critical_gaps: int
    missing_evidence: int
    executive_summary: str


class AssessmentResult(BaseModel):
    summary: AssessmentSummary
    findings: List[Finding]
    report_path_md: str
    report_path_json: str

    _followup_handler: Optional[Callable[[str], str]] = None

    def answer_followup(self, question: str) -> str:
        if self._followup_handler:
            return self._followup_handler(question)
        return "No follow-up handler is available for this result."
