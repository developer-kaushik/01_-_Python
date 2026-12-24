"""
🐍 Python Instance Methods — Runnable Learning Lab

Run: python -X utf8 instance_methods.py
Python: 3.11+

Topics:
01. Methods read and update state
02. Bound and unbound calls

Instance method ka first parameter convention se self hai. Bound method call mein Python instance automatically pass karta hai.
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
# 01. METHODS READ AND UPDATE STATE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Methods read and update state')
    class Counter:
        def __init__(self, start: int = 0):
            self.value = start

        def increment(self, step: int = 1) -> int:
            self.value += step
            return self.value

    counter = Counter(10)
    print(counter.increment())
    print(counter.increment(5))


# ============================================================
# 02. BOUND AND UNBOUND CALLS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Bound and unbound calls')
    class Greeter:
        def greet(self, name: str) -> str:
            return f"Hello, {name}!"

    greeter = Greeter()
    print(greeter.greet("Python"))
    print(Greeter.greet(greeter, "Python"))
    print(greeter.greet.__self__ is greeter)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
