"""
🐍 Python Xlsxwriter — Runnable Learning Lab

Run: python -X utf8 xlsxwriter_example.py
Python: 3.11+

Topics:
01. Create an Excel file in memory
02. Add a chart to another workbook

XlsxWriter new workbooks create karta hai; existing files edit/read nahi karta. Formula cached result manually provided hai; engine recalculation nahi hoti.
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
# 01. CREATE AN EXCEL FILE IN MEMORY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Create an Excel file in memory')
    import io
    import xlsxwriter
    buffer = io.BytesIO()
    with xlsxwriter.Workbook(buffer, {"in_memory": True}) as workbook:
        sheet = workbook.add_worksheet("Scores")
        heading = workbook.add_format({"bold": True, "bg_color": "#D9EAF7"})
        sheet.write_row("A1", ["Name", "Score"], heading)
        sheet.write_row("A2", ["Asha", 95])
        sheet.write_row("A3", ["Dev", 85])
        sheet.write_formula("B4", "=AVERAGE(B2:B3)", None, 90)
    print("Workbook bytes:", len(buffer.getvalue()))


# ============================================================
# 02. ADD A CHART TO ANOTHER WORKBOOK
# ============================================================

def demo_02() -> None:
    section('02 🧪 Add a chart to another workbook')
    import io
    import xlsxwriter
    buffer = io.BytesIO()
    with xlsxwriter.Workbook(buffer, {"in_memory": True}) as workbook:
        sheet = workbook.add_worksheet()
        sheet.write_column("A1", ["Learn", "Practice"])
        sheet.write_column("B1", [3, 5])
        chart = workbook.add_chart({"type": "column"})
        chart.add_series({"categories": "=Sheet1!$A$1:$A$2", "values": "=Sheet1!$B$1:$B$2"})
        sheet.insert_chart("D1", chart)
    print("Chart workbook bytes:", len(buffer.getvalue()))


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
        print("Install: python -m pip install xlsxwriter")
        raise SystemExit(1) from error
