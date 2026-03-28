from __future__ import annotations

from datetime import datetime
from pathlib import Path

from app.config import settings
from app.control_catalog import load_controls
from app.evidence_parser import parse_uploaded_files
from app.llm import LocalLLM
from app.models import AssessmentResult, AssessmentSummary, Finding
from app.report_generator import persist_report_files
from app.rule_engine import evaluate_control
from app.storage import save_assessment


def run_assessment(
    company_name: str,
    uploaded_files: list,
    questionnaire_answers: dict[str, str],
    mode: str,
    use_ollama: bool,
) -> AssessmentResult:
    evidence_text, sources = parse_uploaded_files(uploaded_files)
    controls = load_controls()
    if mode.lower() == "quick":
        controls = controls[:8]

    findings: list[Finding] = [
        evaluate_control(control, evidence_text, questionnaire_answers)
        for control in controls
    ]

    score = calculate_score(findings)
    llm = LocalLLM(enabled=use_ollama)

    assessment_id = datetime.utcnow().strftime("assessment-%Y%m%d-%H%M%S")
    summary = AssessmentSummary(
        assessment_id=assessment_id,
        company_name=company_name,
        assessment_name=settings.assessment_name,
        readiness_score=score,
        critical_gaps=sum(1 for f in findings if f.priority_score >= 20 and f.status != "pass"),
        missing_evidence=sum(1 for f in findings if f.status == "missing"),
        executive_summary=llm.summarize_assessment(company_name, findings, score),
    )

    base_path = Path("data/outputs")
    result = AssessmentResult(
        summary=summary,
        findings=findings,
        report_path_md=str(base_path / f"{assessment_id}.md"),
        report_path_json=str(base_path / f"{assessment_id}.json"),
    )
    persist_report_files(result)
    save_assessment(assessment_id, company_name, score, datetime.utcnow().isoformat())
    result._followup_handler = lambda question: llm.answer_question(question, findings, summary.executive_summary)
    return result


def calculate_score(findings: list[Finding]) -> int:
    if not findings:
        return 0
    points = 0
    for finding in findings:
        if finding.status == "pass":
            points += 100
        elif finding.status == "partial":
            points += 60
        elif finding.status == "missing":
            points += 35
        else:
            points += 10
    return round(points / len(findings))
