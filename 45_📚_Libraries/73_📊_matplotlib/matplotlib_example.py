"""
🐍 Python Matplotlib — Runnable Learning Lab

Run: python -X utf8 matplotlib_example.py
Python: 3.11+

Topics:
01. Create a figure using a noninteractive backend
02. Export a PNG to memory

Agg backend GUI window nahi kholta. Figure close karna repeated plotting mein memory release karta hai. Export memory mein hota hai.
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
# 01. CREATE A FIGURE USING A NONINTERACTIVE BACKEND
# ============================================================

def demo_01() -> None:
    section('01 🧪 Create a figure using a noninteractive backend')
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figure, axes = plt.subplots()
    axes.plot([1, 2, 3], [1, 4, 9], marker="o", label="square")
    axes.set(xlabel="Input", ylabel="Square", title="Python Plot")
    axes.legend()
    print("Lines:", len(axes.lines))
    plt.close(figure)


# ============================================================
# 02. EXPORT A PNG TO MEMORY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Export a PNG to memory')
    import io
    import matplotlib.pyplot as plt
    figure, axes = plt.subplots()
    axes.bar(["learn", "practice"], [3, 5])
    buffer = io.BytesIO()
    figure.savefig(buffer, format="png", dpi=100, bbox_inches="tight")
    print("PNG bytes:", len(buffer.getvalue()))
    plt.close(figure)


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
        print("Install: python -m pip install matplotlib")
        raise SystemExit(1) from error
