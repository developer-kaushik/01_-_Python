"""
🐍 Python Seaborn — Runnable Learning Lab

Run: python -X utf8 seaborn_example.py
Python: 3.11+

Topics:
01. Plot local tabular data
02. Compare categories without external datasets

Examples local data use karte hain; load_dataset network downloads avoid hote hain. Seaborn Matplotlib axes par statistical plots build karta hai.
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
# 01. PLOT LOCAL TABULAR DATA
# ============================================================

def demo_01() -> None:
    section('01 🧪 Plot local tabular data')
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import seaborn as sns
    data = {"hours": [1, 2, 3, 4], "score": [40, 55, 72, 90]}
    axes = sns.scatterplot(data=data, x="hours", y="score")
    print("Collections:", len(axes.collections))
    plt.close(axes.figure)


# ============================================================
# 02. COMPARE CATEGORIES WITHOUT EXTERNAL DATASETS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Compare categories without external datasets')
    import matplotlib.pyplot as plt
    import seaborn as sns
    axes = sns.barplot(x=["A", "B", "C"], y=[90, 75, 85], errorbar=None)
    axes.set(title="Local score data", ylabel="Score")
    print("Bars:", len(axes.patches))
    plt.close(axes.figure)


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
        print("Install: python -m pip install seaborn")
        raise SystemExit(1) from error
