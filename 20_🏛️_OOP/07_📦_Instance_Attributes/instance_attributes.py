"""
🐍 Python Instance Attributes — Runnable Learning Lab

Run: python -X utf8 instance_attributes.py
Python: 3.11+

Topics:
01. Per-instance attributes
02. Dynamic attributes and slots

Instance attributes har object ka state hain. __slots__ undeclared attributes ko restrict kar sakta hai.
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
# 01. PER-INSTANCE ATTRIBUTES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Per-instance attributes')
    class Player:
        def __init__(self, name: str):
            self.name = name
            self.score = 0

    first = Player("A")
    second = Player("B")
    first.score = 50
    print(vars(first))
    print(vars(second))


# ============================================================
# 02. DYNAMIC ATTRIBUTES AND SLOTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Dynamic attributes and slots')
    class Point:
        __slots__ = ("x", "y")

        def __init__(self, x: int, y: int):
            self.x, self.y = x, y

    point = Point(2, 3)
    print(point.x, point.y)
    try:
        point.z = 4
    except AttributeError as error:
        print("Restricted attributes:", error)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
