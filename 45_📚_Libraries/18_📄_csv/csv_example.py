"""
🐍 Python Csv — Runnable Learning Lab

Run: python -X utf8 csv_example.py
Python: 3.11+

Topics:
01. Write CSV dictionaries
02. Read and convert types

CSV fields text hote hain; numeric conversion explicit karo. Real files open karte waqt newline="" aur encoding="utf-8" use karo.
"""

from __future__ import annotations

import csv
import io


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. WRITE CSV DICTIONARIES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Write CSV dictionaries')
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows([{"name": "Asha", "score": 95}, {"name": "Dev, Jr", "score": 88}])
    print(stream.getvalue())


# ============================================================
# 02. READ AND CONVERT TYPES
# ============================================================

def demo_02() -> None:
    section('02 🧪 Read and convert types')
    stream = io.StringIO("name,score\nAsha,95\nDev,88\n", newline="")
    rows = list(csv.DictReader(stream))
    print(rows)
    print("Average:", sum(int(row["score"]) for row in rows) / len(rows))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
