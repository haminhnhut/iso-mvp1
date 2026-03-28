from __future__ import annotations

import json

import streamlit as st

from app.orchestrator import run_assessment
from app.report_generator import export_report_markdown
from app.showcase import generate_auditor_questions, top_fixes
from app.storage import get_report_history
from app.voice import transcribe_audio

st.set_page_config(page_title="ISO MVP1", page_icon="🛡️", layout="wide")

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "latest_followup" not in st.session_state:
    st.session_state.latest_followup = ""

st.title("🛡️ Local AI ISO 27001 Readiness Assistant")
st.caption("Type or say 'Start the assessment' to run a local readiness review.")

with st.sidebar:
    st.header("Assessment Setup")
    company_name = st.text_input("Company / Product Name", value="My SaaS Product")
    assessment_mode = st.selectbox("Mode", ["Quick", "Standard"], index=1)
    st.write("Optional local AI")
    use_ollama = st.toggle("Use Ollama for summaries", value=True)
    st.write("Optional voice input")
    audio = st.audio_input("Record a command")
    transcribed_text = ""
    if audio is not None:
        transcribed_text = transcribe_audio(audio)
        if transcribed_text:
            st.success(f"Transcribed: {transcribed_text}")
        else:
            st.info("Could not transcribe audio. You can still use text input.")

st.subheader("1) Evidence Upload")
uploaded_files = st.file_uploader(
    "Upload policies, CSV exports, docs, notes, or screenshots-as-text exports",
    accept_multiple_files=True,
    type=["txt", "md", "csv", "json", "pdf", "docx"],
)

st.subheader("2) Quick Questionnaire")
col1, col2 = st.columns(2)
with col1:
    mfa_admin = st.selectbox("Is MFA enforced for admins?", ["Unknown", "Yes", "No"], index=0)
    access_review = st.selectbox("Do you perform periodic access reviews?", ["Unknown", "Yes", "No"], index=0)
    encrypted_backups = st.selectbox("Are backups encrypted?", ["Unknown", "Yes", "No"], index=0)
    incident_plan = st.selectbox("Do you have an incident response plan?", ["Unknown", "Yes", "No"], index=0)
    offboarding = st.selectbox("Is offboarding completed within 24h?", ["Unknown", "Yes", "No"], index=0)
with col2:
    asset_inventory = st.selectbox("Do you maintain an asset inventory?", ["Unknown", "Yes", "No"], index=0)
    vuln_scanning = st.selectbox("Do you run vulnerability scanning?", ["Unknown", "Yes", "No"], index=0)
    vendor_reviews = st.selectbox("Do you review supplier security?", ["Unknown", "Yes", "No"], index=0)
    logging_monitoring = st.selectbox("Do you retain security logs?", ["Unknown", "Yes", "No"], index=0)
    secure_prs = st.selectbox("Are code changes reviewed via PR approval?", ["Unknown", "Yes", "No"], index=0)

answers = {
    "mfa_admin": mfa_admin,
    "access_review": access_review,
    "encrypted_backups": encrypted_backups,
    "incident_plan": incident_plan,
    "offboarding_24h": offboarding,
    "asset_inventory": asset_inventory,
    "vulnerability_scanning": vuln_scanning,
    "vendor_reviews": vendor_reviews,
    "logging_monitoring": logging_monitoring,
    "secure_pr_reviews": secure_prs,
}

st.subheader("3) Trigger")
command = st.text_input("Command", value=transcribed_text or "")
start_clicked = st.button("Start Assessment", type="primary")

should_run = start_clicked or command.strip().lower() in {
    "start the assessment",
    "start assessment",
    "run assessment",
    "assess my readiness",
    "run a quick assessment",
}

if should_run:
    with st.spinner("Running assessment..."):
        st.session_state.latest_result = run_assessment(
            company_name=company_name,
            uploaded_files=uploaded_files or [],
            questionnaire_answers=answers,
            mode=assessment_mode,
            use_ollama=use_ollama,
        )
        st.session_state.chat_history = []
        st.session_state.latest_followup = ""

result = st.session_state.latest_result

if result is not None:
    st.success("Assessment complete.")

    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Readiness Score", f"{result.summary.readiness_score}/100")
    col_b.metric("Critical Gaps", result.summary.critical_gaps)
    col_c.metric("Missing Evidence", result.summary.missing_evidence)

    st.subheader("Executive Summary")
    st.write(result.summary.executive_summary)

    st.subheader("Control Findings")
    for finding in result.findings:
        with st.expander(f"{finding.control_id} — {finding.title} ({finding.status.upper()})"):
            st.write(f"**Why:** {finding.rationale}")
            st.write(f"**Evidence confidence:** {finding.evidence_confidence}")
            if finding.evidence_hits:
                st.write("**Evidence found:**")
                for hit in finding.evidence_hits:
                    st.write(f"- {hit}")
            st.write("**Suggested safeguards:**")
            for item in finding.safeguards:
                st.write(f"- {item}")

    st.subheader("Top 3 Fixes")
    for item in top_fixes(result.findings):
        st.write(f"- {item}")

    st.subheader("Auditor Interview Mode")
    for q in generate_auditor_questions(result.findings):
        st.write(f"- {q}")

    st.subheader("Export")
    markdown_report = export_report_markdown(result)
    st.download_button(
        "Download Markdown Report",
        data=markdown_report,
        file_name=f"{result.summary.assessment_id}.md",
        mime="text/markdown",
    )
    st.download_button(
        "Download JSON Findings",
        data=json.dumps(result.model_dump(), indent=2),
        file_name=f"{result.summary.assessment_id}.json",
        mime="application/json",
    )

    st.subheader("Ask About the Latest Report")
    with st.form("followup_form", clear_on_submit=True):
        followup = st.text_input(
            "Example: What should I fix first?",
            value="",
            key="followup_input",
        )
        ask_clicked = st.form_submit_button("Ask")

    if ask_clicked and followup.strip():
        answer = result.answer_followup(followup)
        st.session_state.chat_history.append((followup, answer))

    if st.session_state.chat_history:
        for q, a in st.session_state.chat_history:
            st.write(f"**You:** {q}")
            st.write(a)

st.subheader("Recent Assessments")
history = get_report_history(limit=10)
if history:
    for item in history:
        st.write(
            f"- {item['assessment_id']} | {item['company_name']} | score {item['readiness_score']} | {item['created_at']}"
        )
else:
    st.caption("No assessments have been run yet.")
