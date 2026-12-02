# AI-Powered Construction Project Intelligence & Automation System

A Streamlit portfolio MVP demonstrating document extraction, BOQ variance analysis, daily progress reporting and document question answering.

## Features
- Upload PDF, TXT, CSV and XLSX documents and extract readable text.
- Analyze BOQ planned vs actual quantities, rates and costs.
- Generate a Daily Progress Report (DPR) and export it as PDF.
- Ask questions about uploaded documents.
- Optional Gemini API integration; without a key, the assistant uses transparent keyword-based excerpt retrieval.

## Tech stack
Python, Streamlit, Pandas, PyMuPDF, ReportLab, Gemini API (optional), Plotly-ready data workflow.

## Setup (Windows / VS Code)

```bash
# 1. Extract the ZIP and open this folder in VS Code
# 2. Create a virtual environment
python -m venv .venv

# 3. Activate it (PowerShell)
.venv\\Scripts\\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the application
streamlit run app.py
```

## Enable Gemini (optional)
1. Copy `.env.example` to `.env`.
2. Add your own key as `GEMINI_API_KEY=...`.
3. Load the environment variable before running the app. For PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_KEY"
streamlit run app.py
```

Do not commit `.env` or API keys to GitHub. For Streamlit Community Cloud, add the key under App Settings → Secrets and adapt the app to read `st.secrets` if desired.

## Sample data
- `data/sample_boq.csv`: fictional BOQ values for testing.
- `data/sample_tender.txt`: fictional tender excerpt.

## Expected BOQ columns
`item`, `unit`, `planned_qty`, `actual_qty`, `planned_rate`, `actual_rate`

## GitHub upload
1. Create a new public or private GitHub repository.
2. Extract this ZIP.
3. In the project folder, open terminal and run:

```bash
git init
git add .
git commit -m "Initial construction intelligence MVP"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

## Important limitations
- This is a starter MVP, not a certified construction/engineering system.
- Sample data is synthetic.
- AI answers may be incomplete or incorrect. Verify every quantity, rate, clause and recommendation with qualified project staff.
- BOQ comparison is arithmetic variance analysis, not a formal cost estimate.
- Do not upload confidential payroll, personal or client data to public AI services.
