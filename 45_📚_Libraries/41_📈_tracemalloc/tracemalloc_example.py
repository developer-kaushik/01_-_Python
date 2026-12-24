"""
🐍 Python Tracemalloc — Runnable Learning Lab

Run: python -X utf8 tracemalloc_example.py
Python: 3.11+

Topics:
01. Track current and peak allocations
02. Compare allocation snapshots

tracemalloc traced Python allocations measure karta hai, total process RSS ya har native allocation nahi.
"""

from __future__ import annotations

import tracemalloc


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. TRACK CURRENT AND PEAK ALLOCATIONS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Track current and peak allocations')
    tracemalloc.start()
    try:
        values = [str(number) for number in range(1000)]
        current, peak = tracemalloc.get_traced_memory()
        print("Current:", current, "Peak:", peak, "Items:", len(values))
    finally:
        tracemalloc.stop()


# ============================================================
# 02. COMPARE ALLOCATION SNAPSHOTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Compare allocation snapshots')
    tracemalloc.start()
    try:
        before = tracemalloc.take_snapshot()
        values = [bytearray(100) for _ in range(100)]
        after = tracemalloc.take_snapshot()
        for change in after.compare_to(before, "lineno")[:3]:
            print(change)
    finally:
        tracemalloc.stop()


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
