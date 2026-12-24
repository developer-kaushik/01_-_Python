"""
🐍 Python Concurrent Futures — Runnable Learning Lab

Run: python -X utf8 concurrent_futures_example.py
Python: 3.11+

Topics:
01. Ordered executor map
02. Futures and error propagation

map input order preserve karta hai; as_completed completion order deta hai. Worker errors future.result() par re-raise hote hain.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. ORDERED EXECUTOR MAP
# ============================================================

def demo_01() -> None:
    section('01 🧪 Ordered executor map')
    def square(number: int) -> int:
        return number ** 2

    with ThreadPoolExecutor(max_workers=2) as executor:
        print(list(executor.map(square, range(5))))


# ============================================================
# 02. FUTURES AND ERROR PROPAGATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Futures and error propagation')
    def divide(number: int) -> float:
        return 10 / number

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(divide, number) for number in [2, 0, 5]]
        for future in as_completed(futures):
            try:
                print(future.result())
            except ZeroDivisionError:
                print("Worker division failed")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
