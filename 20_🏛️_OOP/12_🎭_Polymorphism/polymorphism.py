"""
🐍 Python Polymorphism — Runnable Learning Lab

Run: python -X utf8 polymorphism.py
Python: 3.11+

Topics:
01. Same interface different behavior
02. Built-in polymorphism

Polymorphism same operation ko different objects par use karta hai. Python mein duck typing common hai.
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
# 01. SAME INTERFACE DIFFERENT BEHAVIOR
# ============================================================

def demo_01() -> None:
    section('01 🧪 Same interface different behavior')
    class Square:
        def __init__(self, side: float):
            self.side = side

        def area(self) -> float:
            return self.side ** 2

    class Circle:
        def __init__(self, radius: float):
            self.radius = radius

        def area(self) -> float:
            return 3.141592653589793 * self.radius ** 2

    for shape in [Square(4), Circle(2)]:
        print(type(shape).__name__, round(shape.area(), 2))


# ============================================================
# 02. BUILT-IN POLYMORPHISM
# ============================================================

def demo_02() -> None:
    section('02 🧪 Built-in polymorphism')
    for value in ["Python", [1, 2], {"a": 1}]:
        print(type(value).__name__, len(value))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
