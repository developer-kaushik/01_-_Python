"""
🐍 Python Pandas — Runnable Learning Lab

Run: python -X utf8 pandas_example.py
Python: 3.11+

Topics:
01. DataFrames filtering and derived columns
02. Grouping missing data and CSV round trip

loc explicit row/column selection deta hai. Missing data policy domain-specific hai; mean default se missing values skip karta hai.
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
# 01. DATAFRAMES FILTERING AND DERIVED COLUMNS
# ============================================================

def demo_01() -> None:
    section('01 🧪 DataFrames filtering and derived columns')
    import pandas as pd
    frame = pd.DataFrame({"name": ["Asha", "Dev", "Mira"], "team": ["A", "B", "A"], "score": [90, 70, 95]})
    frame["passed"] = frame["score"] >= 80
    print(frame)
    print(frame.loc[frame["passed"], ["name", "score"]])


# ============================================================
# 02. GROUPING MISSING DATA AND CSV ROUND TRIP
# ============================================================

def demo_02() -> None:
    section('02 🧪 Grouping missing data and CSV round trip')
    import io
    import pandas as pd
    frame = pd.DataFrame({"team": ["A", "A", "B"], "score": [90, None, 70]})
    print(frame.groupby("team")["score"].mean())
    clean = frame.assign(score=frame["score"].fillna(0))
    restored = pd.read_csv(io.StringIO(clean.to_csv(index=False)))
    print(restored)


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
        print("Install: python -m pip install pandas")
        raise SystemExit(1) from error
