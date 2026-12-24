"""
🐍 Python Functional Programming — Runnable Learning Lab

Run: python -X utf8 functional_programming.py
Python: 3.11+

Topics:
01. Pure transformations
02. Map filter reduce
03. Partial application and closures
04. Lazy pipelines and caching

Pure functions input mutate nahi karte. Lazy iterators demand par values produce karte hain. Cache keys hashable honi chahiye aur cache result shared ho sakta hai.
"""

from __future__ import annotations

from functools import partial, reduce, lru_cache
from itertools import islice


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. PURE TRANSFORMATIONS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Pure transformations')
    def discounted(price: float, rate: float) -> float:
        return round(price * (1 - rate), 2)

    prices = [100, 200, 300]
    print([discounted(price, 0.1) for price in prices])
    print("Original:", prices)


# ============================================================
# 02. MAP FILTER REDUCE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Map filter reduce')
    values = [1, 2, 3, 4, 5]
    print(list(map(lambda value: value ** 2, values)))
    print(list(filter(lambda value: value % 2 == 0, values)))
    print(reduce(lambda total, value: total + value, values, 0))


# ============================================================
# 03. PARTIAL APPLICATION AND CLOSURES
# ============================================================

def demo_03() -> None:
    section('03 🧪 Partial application and closures')
    def multiply(left: int, right: int) -> int:
        return left * right

    double = partial(multiply, 2)
    print(double(8))
    def make_adder(offset: int):
        return lambda value: value + offset

    print(make_adder(5)(10))


# ============================================================
# 04. LAZY PIPELINES AND CACHING
# ============================================================

def demo_04() -> None:
    section('04 🧪 Lazy pipelines and caching')
    stream = (number ** 2 for number in range(1_000_000))
    print(list(islice(stream, 5)))
    @lru_cache(maxsize=32)
    def fib(number: int) -> int:
        return number if number < 2 else fib(number - 1) + fib(number - 2)

    print(fib(20), fib.cache_info())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()
    demo_03()
    demo_04()


if __name__ == "__main__":
    main()
