from io import BytesIO
import pandas as pd

def extract_text(uploaded_file):
    name = uploaded_file.name.lower()
    data = uploaded_file.getvalue()
    if name.endswith(".pdf"):
        import fitz
        doc = fitz.open(stream=data, filetype="pdf")
        return "\n\n".join(page.get_text("text") for page in doc)
    if name.endswith(".txt"):
        return data.decode("utf-8", errors="replace")
    if name.endswith(".csv"):
        return pd.read_csv(BytesIO(data)).to_string(index=False)
    if name.endswith(".xlsx"):
        return pd.read_excel(BytesIO(data)).to_string(index=False)
    raise ValueError("Unsupported file type")
