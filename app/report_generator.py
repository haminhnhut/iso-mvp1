from __future__ import annotations

import json
from pathlib import Path

from app.models import AssessmentResult


def export_report_markdown(result: AssessmentResult) -> str:
    lines = [
        f"# {result.summary.assessment_name}",
        "",
        f"- Assessment ID: {result.summary.assessment_id}",
        f"- Company: {result.summary.company_name}",
        f"- Readiness Score: {result.summary.readiness_score}/100",
        f"- Critical Gaps: {result.summary.critical_gaps}",
        f"- Missing Evidence: {result.summary.missing_evidence}",
        "",
        "## Executive Summary",
        result.summary.executive_summary,
        "",
        "## Findings",
    ]

    for finding in result.findings:
        lines.extend(
            [
                f"### {finding.control_id} — {finding.title}",
                f"- Status: {finding.status}",
                f"- Evidence Confidence: {finding.evidence_confidence}",
                f"- Why: {finding.rationale}",
                "- Evidence Hits:",
            ]
        )
        for hit in finding.evidence_hits or ["None"]:
            lines.append(f"  - {hit}")
        lines.append("- Suggested Safeguards:")
        for safeguard in finding.safeguards:
            lines.append(f"  - {safeguard}")
        lines.append("")

    return "\n".join(lines)


def persist_report_files(result: AssessmentResult) -> None:
    md_path = Path(result.report_path_md)
    json_path = Path(result.report_path_json)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(export_report_markdown(result), encoding="utf-8")
    json_path.write_text(json.dumps(result.model_dump(), indent=2), encoding="utf-8")
