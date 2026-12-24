"""
🐍 Python Functools — Runnable Learning Lab

Run: python -X utf8 functools_example.py
Python: 3.11+

Topics:
01. Caching repeated work
02. Partial application and reduction

lru_cache hashable arguments require karta hai. partial arguments pre-bind karta hai. Sum ke liye built-in sum reduce se clearer hai.
"""

from __future__ import annotations

from functools import lru_cache, partial, reduce, wraps


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. CACHING REPEATED WORK
# ============================================================

def demo_01() -> None:
    section('01 🧪 Caching repeated work')
    @lru_cache(maxsize=16)
    def fib(number: int) -> int:
        return number if number < 2 else fib(number - 1) + fib(number - 2)

    print(fib(20), fib.cache_info())


# ============================================================
# 02. PARTIAL APPLICATION AND REDUCTION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Partial application and reduction')
    def power(base: int, exponent: int) -> int:
        return base ** exponent

    square = partial(power, exponent=2)
    print(square(5))
    print(reduce(lambda product, number: product * number, [2, 3, 4], 1))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
