from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def build_dpr_pdf(data):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = [Paragraph("Daily Progress Report", styles["Title"]), Spacer(1, 16)]
    fields = [
        ("Date", data["date"]), ("Site", data["site"]), ("Activity", data["activity"]),
        ("Planned quantity", str(data["planned"])), ("Actual quantity", str(data["actual"])),
        ("Completion", f'{data["completion_pct"]:.1f}%'), ("Workers", str(data["workers"])),
        ("Equipment", data["equipment"]), ("Issues / delays", data["issues"]),
        ("Management summary", data["management_summary"])
    ]
    for label, value in fields:
        safe = str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        story.append(Paragraph(f"<b>{label}:</b> {safe}", styles["BodyText"]))
        story.append(Spacer(1, 8))
    doc.build(story)
    return buffer.getvalue()
