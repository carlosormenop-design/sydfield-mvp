import io
from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas

def build_pdf_report(title: str, result_dict: dict) -> bytes:
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=LETTER)
    width, height = LETTER

    x = 50
    y = height - 60

    c.setFont("Helvetica-Bold", 16)
    c.drawString(x, y, title)
    y -= 30

    c.setFont("Helvetica", 11)
    c.drawString(x, y, f"Overall score: {result_dict.get('overall_score')}")
    y -= 20

    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "Structure scores:")
    y -= 16

    structure = (result_dict.get("structure") or {})
    for k, label in [
        ("act1","Act I"),
        ("plot_point_1","Plot Point 1"),
        ("act2","Act II"),
        ("midpoint","Midpoint"),
        ("plot_point_2","Plot Point 2"),
        ("act3","Act III"),
    ]:
        sec = structure.get(k) or {}
        line = f"- {label}: {sec.get('score')} (found={sec.get('found')})"
        c.setFont("Helvetica", 10)
        c.drawString(x, y, line[:110])
        y -= 14
        if y < 80:
            c.showPage()
            y = height - 60

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "Top issues:")
    y -= 16

    issues = result_dict.get("issues") or []
    c.setFont("Helvetica", 10)
    for it in issues[:8]:
        msg = f"[{it.get('severity')}] {it.get('message')}"
        c.drawString(x, y, msg[:110])
        y -= 14
        if y < 80:
            c.showPage()
            y = height - 60

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "Recommendations:")
    y -= 16

    recs = result_dict.get("recommendations") or []
    c.setFont("Helvetica", 10)
    for r in recs[:8]:
        c.drawString(x, y, f"(P{r.get('priority')}) {r.get('title')}"[:110])
        y -= 14
        for step in (r.get("steps") or [])[:4]:
            c.drawString(x + 14, y, f"- {step}"[:100])
            y -= 12
            if y < 80:
                c.showPage()
                y = height - 60
        y -= 6
        if y < 80:
            c.showPage()
            y = height - 60

    c.showPage()
    c.save()
    return buffer.getvalue()
