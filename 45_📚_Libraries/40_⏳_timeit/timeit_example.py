"""
🐍 Python Timeit — Runnable Learning Lab

Run: python -X utf8 timeit_example.py
Python: 3.11+

Topics:
01. Repeat a short benchmark
02. Compare equivalent computations

Microbenchmarks environment-dependent hain. Equivalent work, repeated runs aur representative workloads compare karo; fixed speedup assume mat karo.
"""

from __future__ import annotations

import timeit


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. REPEAT A SHORT BENCHMARK
# ============================================================

def demo_01() -> None:
    section('01 🧪 Repeat a short benchmark')
    samples = timeit.repeat("sum(range(100))", repeat=3, number=1000)
    print("Seconds per run:", samples)
    print("Best seconds per call:", min(samples) / 1000)


# ============================================================
# 02. COMPARE EQUIVALENT COMPUTATIONS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Compare equivalent computations')
    comprehension = timeit.timeit("[x*x for x in range(100)]", number=1000)
    loop = timeit.timeit("result=[]\nfor x in range(100): result.append(x*x)", number=1000)
    print("Comprehension:", comprehension, "Loop:", loop)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
