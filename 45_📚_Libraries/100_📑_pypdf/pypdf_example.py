"""
🐍 Python Pypdf — Runnable Learning Lab

Run: python -X utf8 pypdf_example.py
Python: 3.11+

Topics:
01. Create and read a blank PDF
02. Merge pages in memory

pypdf PDF structure read/write karta hai. Blank page mein text nahi hota; scanned image PDFs ke text extraction ke liye OCR alag chahiye.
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
# 01. CREATE AND READ A BLANK PDF
# ============================================================

def demo_01() -> None:
    section('01 🧪 Create and read a blank PDF')
    import io
    from pypdf import PdfWriter, PdfReader
    buffer = io.BytesIO()
    writer = PdfWriter()
    writer.add_blank_page(width=595, height=842)
    writer.add_metadata({"/Title": "Python PDF Lab"})
    writer.write(buffer)
    buffer.seek(0)
    reader = PdfReader(buffer)
    print("Pages:", len(reader.pages), "Title:", reader.metadata.title)


# ============================================================
# 02. MERGE PAGES IN MEMORY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Merge pages in memory')
    import io
    from pypdf import PdfWriter
    writer = PdfWriter()
    writer.add_blank_page(width=300, height=300)
    writer.add_blank_page(width=300, height=300)
    writer.pages[0].rotate(90)
    buffer = io.BytesIO()
    writer.write(buffer)
    print("Pages:", len(writer.pages), "Bytes:", len(buffer.getvalue()))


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
        print("Install: python -m pip install pypdf")
        raise SystemExit(1) from error
