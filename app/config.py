from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
    sqlite_path: str = os.getenv("SQLITE_PATH", "data/outputs/assessments.db")
    whisper_model: str = os.getenv("WHISPER_MODEL", "base")
    assessment_name: str = os.getenv("ASSESSMENT_NAME", "ISO 27001 Readiness Assessment")


settings = Settings()
