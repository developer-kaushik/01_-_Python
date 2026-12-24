"""
🐍 Python Reportlab — Runnable Learning Lab

Run: python -X utf8 reportlab_example.py
Python: 3.11+

Topics:
01. Draw a PDF page in memory
02. Build a structured story

Canvas coordinates bottom-left origin use karte hain. Platypus paragraphs layout flow manage karte hain. Demo PDFs sirf memory mein create hote hain.
"""

from __future__ import annotations


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. DRAW A PDF PAGE IN MEMORY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Draw a PDF page in memory')
    import io
    from reportlab.pdfgen import canvas
    buffer = io.BytesIO()
    document = canvas.Canvas(buffer, pagesize=(595, 842))
    document.setTitle("Python Learning Lab")
    document.setFont("Helvetica", 18)
    document.drawString(50, 780, "Python Learning Lab")
    document.line(50, 765, 540, 765)
    document.save()
    print("PDF header:", buffer.getvalue()[:8])


# ============================================================
# 02. BUILD A STRUCTURED STORY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Build a structured story')
    import io
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    buffer = io.BytesIO()
    styles = getSampleStyleSheet()
    story = [Paragraph("Learning Python", styles["Title"]), Spacer(1, 12), Paragraph("Practice with small examples.", styles["BodyText"])]
    SimpleDocTemplate(buffer).build(story)
    print("PDF bytes:", len(buffer.getvalue()))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        # Report the actual missing module, including optional dependencies.
        print(f"Missing module: {error.name}")
        print("Install: python -m pip install reportlab")
        raise SystemExit(1) from error
