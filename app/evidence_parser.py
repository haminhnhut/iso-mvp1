from __future__ import annotations

import csv
import io
import json
from pathlib import Path
from typing import Iterable

from PyPDF2 import PdfReader
from docx import Document


def parse_uploaded_files(uploaded_files: Iterable) -> tuple[str, list[str]]:
    combined_text: list[str] = []
    sources: list[str] = []

    for uploaded_file in uploaded_files:
        name = uploaded_file.name
        suffix = Path(name).suffix.lower()
        text = ""
        try:
            if suffix in {".txt", ".md"}:
                text = uploaded_file.read().decode("utf-8", errors="ignore")
            elif suffix == ".csv":
                raw = uploaded_file.read().decode("utf-8", errors="ignore")
                reader = csv.reader(io.StringIO(raw))
                rows = [", ".join(row) for row in reader]
                text = "\n".join(rows)
            elif suffix == ".json":
                payload = json.loads(uploaded_file.read().decode("utf-8", errors="ignore"))
                text = json.dumps(payload, indent=2)
            elif suffix == ".pdf":
                reader = PdfReader(uploaded_file)
                pages = []
                for page in reader.pages:
                    pages.append(page.extract_text() or "")
                text = "\n".join(pages)
            elif suffix == ".docx":
                doc = Document(uploaded_file)
                text = "\n".join([p.text for p in doc.paragraphs])
        except Exception:
            text = ""

        if text.strip():
            combined_text.append(f"\n\n### SOURCE: {name}\n{text}")
            sources.append(name)

    return "\n".join(combined_text), sources
