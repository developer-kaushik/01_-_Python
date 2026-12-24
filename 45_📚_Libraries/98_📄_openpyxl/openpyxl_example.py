"""
🐍 Python Openpyxl — Runnable Learning Lab

Run: python -X utf8 openpyxl_example.py
Python: 3.11+

Topics:
01. Workbook cells formulas and styles
02. Save and reload entirely in memory

openpyxl formulas store karta hai; calculate nahi karta. data_only=True cached Excel results read karega, computed answers generate nahi karega.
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
# 01. WORKBOOK CELLS FORMULAS AND STYLES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Workbook cells formulas and styles')
    from openpyxl import Workbook
    from openpyxl.styles import Font
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Scores"
    sheet.append(["Name", "Score"])
    sheet.append(["Asha", 95])
    sheet.append(["Dev", 85])
    sheet["D2"] = "=AVERAGE(B2:B3)"
    sheet["A1"].font = Font(bold=True)
    print(sheet["A2"].value, sheet["D2"].value)


# ============================================================
# 02. SAVE AND RELOAD ENTIRELY IN MEMORY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Save and reload entirely in memory')
    import io
    from openpyxl import Workbook, load_workbook
    buffer = io.BytesIO()
    workbook = Workbook()
    workbook.active["A1"] = "Python"
    workbook.save(buffer)
    buffer.seek(0)
    restored = load_workbook(buffer)
    print(restored.active["A1"].value)
    restored.close()
    workbook.close()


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
        print("Install: python -m pip install openpyxl")
        raise SystemExit(1) from error
