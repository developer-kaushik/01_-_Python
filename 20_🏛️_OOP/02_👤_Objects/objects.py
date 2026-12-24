"""
🐍 Python Objects — Runnable Learning Lab

Run: python -X utf8 objects.py
Python: 3.11+

Topics:
01. Independent object state
02. Identity versus equality

`is` identity check karta hai; `==` value equality. Har construction se normally naya instance banta hai.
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
# 01. INDEPENDENT OBJECT STATE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Independent object state')
    class Cart:
        def __init__(self):
            self.items: list[str] = []

    first = Cart()
    second = Cart()
    first.items.append("book")
    print("First:", first.items)
    print("Second:", second.items)


# ============================================================
# 02. IDENTITY VERSUS EQUALITY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Identity versus equality')
    left = [1, 2]
    right = [1, 2]
    alias = left
    print("Equal values:", left == right)
    print("Same object:", left is right)
    print("Alias:", left is alias)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
