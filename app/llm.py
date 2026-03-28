from __future__ import annotations

import json
from typing import Iterable

import requests

from app.config import settings
from app.models import Finding


class LocalLLM:
    def __init__(self, enabled: bool = True):
        self.enabled = enabled

    def summarize_assessment(self, company_name: str, findings: Iterable[Finding], score: int) -> str:
        findings_list = list(findings)
        if not self.enabled:
            return heuristic_summary(company_name, findings_list, score)

        prompt = {
            "company": company_name,
            "score": score,
            "findings": [f.model_dump() for f in findings_list],
            "task": (
                "Write a concise executive summary for an ISO 27001 readiness assessment. "
                "Mention the overall posture, the top risks, and the most important next steps."
            ),
        }

        try:
            response = requests.post(
                f"{settings.ollama_base_url}/api/generate",
                json={"model": settings.ollama_model, "prompt": json.dumps(prompt), "stream": False},
                timeout=45,
            )
            response.raise_for_status()
            return response.json().get("response", "").strip() or heuristic_summary(company_name, findings_list, score)
        except Exception:
            return heuristic_summary(company_name, findings_list, score)

    def answer_question(self, question: str, findings: Iterable[Finding], summary: str) -> str:
        findings_list = list(findings)
        if not self.enabled:
            return heuristic_answer(question, findings_list, summary)
        prompt = {
            "summary": summary,
            "findings": [f.model_dump() for f in findings_list],
            "question": question,
            "task": "Answer the user's question about the latest assessment. Keep it practical and concise.",
        }
        try:
            response = requests.post(
                f"{settings.ollama_base_url}/api/generate",
                json={"model": settings.ollama_model, "prompt": json.dumps(prompt), "stream": False},
                timeout=45,
            )
            response.raise_for_status()
            return response.json().get("response", "").strip() or heuristic_answer(question, findings_list, summary)
        except Exception:
            return heuristic_answer(question, findings_list, summary)


def heuristic_summary(company_name: str, findings: list[Finding], score: int) -> str:
    critical = [f for f in findings if f.priority_score >= 20 and f.status != "pass"]
    top_names = ", ".join(f.title for f in critical[:3]) if critical else "no severe control gaps"
    return (
        f"{company_name} currently scores {score}/100 on this local readiness review. "
        f"The most important issues are {top_names}. "
        f"Focus first on high-impact safeguards, direct evidence collection, and repeatable operating procedures."
    )


def heuristic_answer(question: str, findings: list[Finding], summary: str) -> str:
    q = question.lower()
    if "fix first" in q or "priority" in q:
        ranked = sorted((f for f in findings if f.status != "pass"), key=lambda x: x.priority_score, reverse=True)[:3]
        if not ranked:
            return "The highest priorities are already in good shape. The next step is to collect stronger evidence for passed controls."
        return "Start with: " + "; ".join(f"{f.title} ({f.status})" for f in ranked)
    if "missing evidence" in q:
        missing = [f.title for f in findings if f.status == "missing"]
        return "Missing evidence areas: " + (", ".join(missing) if missing else "none.")
    if "score" in q:
        return summary
    return "The latest report suggests focusing on the failed and partial controls first, then improving evidence confidence for the rest."
