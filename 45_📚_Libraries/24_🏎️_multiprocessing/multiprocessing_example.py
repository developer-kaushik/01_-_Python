"""
🐍 Python Multiprocessing — Runnable Learning Lab

Run: python -X utf8 multiprocessing_example.py
Python: 3.11+

Topics:
01. Spawn-safe process pool
02. Process metadata

Windows spawn ke liye worker module scope aur main guard zaroori hain. Process arguments/results pickle-compatible hone chahiye.
"""

from __future__ import annotations

import multiprocessing as mp


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. SPAWN-SAFE PROCESS POOL
# ============================================================

def square_worker(number: int) -> int:
    return number ** 2


def demo_01() -> None:
    section('01 🧪 Spawn-safe process pool')
    context = mp.get_context("spawn")
    with context.Pool(processes=2) as pool:
        print(pool.map(square_worker, range(5)))


# ============================================================
# 02. PROCESS METADATA
# ============================================================

def demo_02() -> None:
    section('02 🧪 Process metadata')
    print("Current process:", mp.current_process().name)
    print("Logical CPUs:", mp.cpu_count())
    print("Start methods:", mp.get_all_start_methods())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
