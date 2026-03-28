# Local AI ISO 27001 Readiness Assistant (MVP1)

A local-first Streamlit MVP that lets you type or say **"Start the assessment"** and then runs a lightweight ISO 27001-style readiness review.

## What it does
- accepts text or voice trigger
- ingests local evidence files
- evaluates 12 readiness controls using deterministic rules
- produces a readiness score and prioritized findings
- suggests safeguards and improvements
- generates markdown and JSON reports
- includes showcase extras:
  - top 3 fixes
  - evidence confidence meter
  - auditor interview mode
  - follow-up Q&A over the latest report

## Local stack
- Streamlit UI
- optional local speech-to-text with faster-whisper
- optional local LLM with Ollama
- SQLite for report history
- JSON/Markdown report output

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
streamlit run main.py
```

## Optional local AI
### Ollama
Install and run Ollama locally, then pull a model such as:
```bash
ollama pull llama3.1:8b
```

### Whisper
Voice transcription uses `faster-whisper`. The app falls back gracefully if transcription is unavailable.

## Suggested demo flow
1. open the app
2. upload example evidence files
3. say or type: `Start the assessment`
4. review findings, top fixes, and safeguards
5. run auditor interview mode
6. export the report

## Notes
- This is a readiness/gap assessment MVP, not a certification tool.
- Deterministic rules decide control status.
- LLMs are used for summaries, explanations, and recommendations only.
