from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from app.config import settings


def _connect() -> sqlite3.Connection:
    path = Path(settings.sqlite_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS assessments (
            assessment_id TEXT PRIMARY KEY,
            company_name TEXT NOT NULL,
            readiness_score INTEGER NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def save_assessment(assessment_id: str, company_name: str, readiness_score: int, created_at: str) -> None:
    conn = _connect()
    conn.execute(
        "INSERT OR REPLACE INTO assessments (assessment_id, company_name, readiness_score, created_at) VALUES (?, ?, ?, ?)",
        (assessment_id, company_name, readiness_score, created_at),
    )
    conn.commit()
    conn.close()


def get_report_history(limit: int = 10) -> list[dict[str, Any]]:
    conn = _connect()
    rows = conn.execute(
        "SELECT assessment_id, company_name, readiness_score, created_at FROM assessments ORDER BY created_at DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return [
        {
            "assessment_id": row[0],
            "company_name": row[1],
            "readiness_score": row[2],
            "created_at": row[3],
        }
        for row in rows
    ]
