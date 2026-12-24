"""
🐍 Python Itertools — Runnable Learning Lab

Run: python -X utf8 itertools_example.py
Python: 3.11+

Topics:
01. Lazy iteration and finite slices
02. Combinations and consecutive grouping

Infinite iterators ko list() mein directly mat consume karo. groupby consecutive equal keys group karta hai; global grouping ke liye pehle sort karo.
"""

from __future__ import annotations

from itertools import count, islice, chain, combinations, groupby, accumulate


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. LAZY ITERATION AND FINITE SLICES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Lazy iteration and finite slices')
    print(list(islice(count(10, 2), 5)))
    print(list(chain([1, 2], [3, 4])))
    print(list(accumulate([1, 2, 3, 4])))


# ============================================================
# 02. COMBINATIONS AND CONSECUTIVE GROUPING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Combinations and consecutive grouping')
    print(list(combinations("ABC", 2)))
    values = sorted(["red", "blue", "red", "green"])
    for key, group in groupby(values):
        print(key, list(group))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
