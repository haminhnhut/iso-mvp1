from __future__ import annotations

from app.models import ControlDefinition, Finding


def evaluate_control(control: ControlDefinition, evidence_text: str, answers: dict[str, str]) -> Finding:
    evidence_lower = evidence_text.lower()
    hits = []
    for keyword in control.keywords:
        if keyword.lower() in evidence_lower:
            hits.append(keyword)

    answer_value = None
    if control.questionnaire_key:
        answer_value = answers.get(control.questionnaire_key, "Unknown")

    status = "missing"
    rationale = "No evidence or questionnaire answer matched this control yet."
    confidence = "low"

    if hits and answer_value == "Yes":
        status = "pass"
        rationale = "Direct evidence keywords were found and the questionnaire confirms implementation."
        confidence = "high"
    elif hits and answer_value in {None, "Unknown"}:
        status = "partial"
        rationale = "Some evidence was found, but confirmation is incomplete or not explicit."
        confidence = "medium"
    elif hits and answer_value == "No":
        status = "partial"
        rationale = "Evidence exists, but the questionnaire indicates the control is not consistently enforced."
        confidence = "medium"
    elif not hits and answer_value == "Yes":
        status = "partial"
        rationale = "The questionnaire indicates implementation, but no direct evidence file was found."
        confidence = "low"
    elif not hits and answer_value == "No":
        status = "fail"
        rationale = "The questionnaire indicates the control is not implemented and no supporting evidence was found."
        confidence = "medium"

    priority = base_priority(control.criticality, status)

    return Finding(
        control_id=control.control_id,
        title=control.title,
        status=status,
        rationale=rationale,
        evidence_hits=hits,
        safeguards=control.safeguards,
        evidence_confidence=confidence,
        priority_score=priority,
    )


def base_priority(criticality: str, status: str) -> int:
    crit_weight = {"high": 5, "medium": 3, "low": 1}.get(criticality, 2)
    status_weight = {"fail": 5, "partial": 3, "missing": 4, "pass": 0}.get(status, 1)
    return crit_weight * status_weight
