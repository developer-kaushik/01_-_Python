"""
🐍 Python Composition — Runnable Learning Lab

Run: python -X utf8 composition.py
Python: 3.11+

Topics:
01. Owner creates its component
02. Delegation

Composition has-a relationship hai. Owner yahan components create karta hai; Python lifetime actual references se decide karta hai.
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
# 01. OWNER CREATES ITS COMPONENT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Owner creates its component')
    class Engine:
        def start(self) -> str:
            return "engine started"

    class Car:
        def __init__(self):
            self.engine = Engine()

        def drive(self) -> str:
            return f"{self.engine.start()}: driving"

    print(Car().drive())


# ============================================================
# 02. DELEGATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Delegation')
    class Formatter:
        def format(self, text: str) -> str:
            return text.upper()

    class Printer:
        def __init__(self):
            self.formatter = Formatter()

        def render(self, text: str) -> str:
            return self.formatter.format(text)

    print(Printer().render("composition"))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
