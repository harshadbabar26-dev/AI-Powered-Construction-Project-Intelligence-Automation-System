import streamlit as st
import pandas as pd
from pathlib import Path
from modules.documents import extract_text
from modules.analysis import compare_boq, summarize_dpr
from modules.assistant import answer_question
from modules.reports import build_dpr_pdf

st.set_page_config(page_title="Construction Project Intelligence", page_icon="🏗️", layout="wide")
st.title("🏗️ AI-Powered Construction Project Intelligence & Automation")
st.caption("A practical MVP for tender reading, BOQ checks, daily progress reporting and project-document Q&A.")

with st.sidebar:
    st.header("Project workspace")
    project_name = st.text_input("Project name", "Sample Commercial Building")
    st.info("Demo mode works without an API key. Add GEMINI_API_KEY to enable LLM-assisted document Q&A.")

tabs = st.tabs(["Overview", "Document Reader", "BOQ Analyzer", "Daily Progress Report", "AI Assistant"])

with tabs[0]:
    st.subheader(project_name)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Modules", "4")
    c2.metric("Document formats", "PDF / CSV / XLSX")
    c3.metric("Reporting", "PDF")
    c4.metric("AI mode", "Optional")
    st.markdown("### Workflow")
    st.markdown("1. Upload a tender, specification or project document.\n2. Review extracted text.\n3. Upload a BOQ to compare planned and actual quantities/rates.\n4. Enter daily site progress and export a PDF report.\n5. Ask questions about the extracted project documents.")
    st.warning("This is a portfolio MVP. Validate all extracted quantities, rates and AI-generated outputs before using them for real construction decisions.")

with tabs[1]:
    st.subheader("Tender & project document reader")
    uploaded = st.file_uploader("Upload PDF, TXT, CSV or XLSX", type=["pdf", "txt", "csv", "xlsx"], key="doc")
    if uploaded:
        try:
            extracted = extract_text(uploaded)
            st.session_state["document_text"] = extracted[:50000]
            st.success(f"Extracted {len(extracted):,} characters.")
            st.text_area("Extracted content (preview)", extracted[:12000], height=300)
            st.download_button("Download extracted text", extracted, file_name="extracted_document.txt")
        except Exception as e:
            st.error(f"Could not read this file: {e}")

with tabs[2]:
    st.subheader("BOQ quantity and rate analyzer")
    st.write("Upload a CSV/XLSX with columns: `item`, `unit`, `planned_qty`, `actual_qty`, `planned_rate`, `actual_rate`.")
    boq_file = st.file_uploader("Upload BOQ file", type=["csv", "xlsx"], key="boq")
    if boq_file:
        try:
            df = pd.read_csv(boq_file) if boq_file.name.endswith(".csv") else pd.read_excel(boq_file)
            result = compare_boq(df)
            st.dataframe(result, use_container_width=True)
            st.metric("Total planned cost", f"₹{result['planned_cost'].sum():,.2f}")
            st.metric("Total actual cost", f"₹{result['actual_cost'].sum():,.2f}")
            st.download_button("Download BOQ analysis CSV", result.to_csv(index=False), "boq_analysis.csv", "text/csv")
        except Exception as e:
            st.error(f"BOQ validation failed: {e}")
    else:
        st.caption("Try the sample file in data/sample_boq.csv.")

with tabs[3]:
    st.subheader("Daily Progress Report (DPR)")
    with st.form("dpr_form"):
        col1, col2 = st.columns(2)
        date = col1.date_input("Report date")
        site = col2.text_input("Site / location", "Pune")
        activity = st.text_input("Main activity", "Concrete work")
        planned = st.number_input("Planned quantity", min_value=0.0, value=100.0)
        actual = st.number_input("Actual completed quantity", min_value=0.0, value=75.0)
        workers = st.number_input("Workers deployed", min_value=0, value=25)
        equipment = st.text_input("Equipment used", "Concrete mixer, transit mixer")
        issues = st.text_area("Issues / delays", "Material delivery delayed by 1 hour")
        submitted = st.form_submit_button("Generate DPR")
    if submitted:
        summary = summarize_dpr(date, site, activity, planned, actual, workers, equipment, issues)
        st.session_state["last_dpr"] = summary
    if "last_dpr" in st.session_state:
        dpr = st.session_state["last_dpr"]
        st.markdown(f"**Completion:** {dpr['completion_pct']:.1f}%")
        st.write(dpr["management_summary"])
        pdf = build_dpr_pdf(dpr)
        st.download_button("Download DPR PDF", pdf, "daily_progress_report.pdf", "application/pdf")

with tabs[4]:
    st.subheader("Project document assistant")
    question = st.text_input("Ask a question about the uploaded document", placeholder="What are the key project requirements?")
    if st.button("Ask AI", type="primary"):
        context = st.session_state.get("document_text", "")
        if not context:
            st.warning("Upload a document in the Document Reader tab first.")
        elif not question.strip():
            st.warning("Enter a question.")
        else:
            with st.spinner("Preparing answer..."):
                st.markdown(answer_question(question, context))
