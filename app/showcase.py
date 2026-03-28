from __future__ import annotations

from app.models import Finding


def top_fixes(findings: list[Finding]) -> list[str]:
    ranked = sorted((f for f in findings if f.status != "pass"), key=lambda x: x.priority_score, reverse=True)[:3]
    return [
        f"{finding.title}: {finding.safeguards[0]}" for finding in ranked
    ]


def generate_auditor_questions(findings: list[Finding]) -> list[str]:
    risky = sorted((f for f in findings if f.status != "pass"), key=lambda x: x.priority_score, reverse=True)[:5]
    return [
        f"Show evidence that {f.title.lower()} is implemented and reviewed regularly."
        for f in risky
    ]
