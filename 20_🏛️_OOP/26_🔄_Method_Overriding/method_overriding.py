"""
🐍 Python Method Overriding — Runnable Learning Lab

Run: python -X utf8 method_overriding.py
Python: 3.11+

Topics:
01. Override a parent method
02. Extend instead of replace

Overriding inherited behavior replace ya extend karta hai. Compatible signature aur caller expectations preserve karo.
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
# 01. OVERRIDE A PARENT METHOD
# ============================================================

def demo_01() -> None:
    section('01 🧪 Override a parent method')
    class Animal:
        def speak(self) -> str:
            return "sound"

    class Dog(Animal):
        def speak(self) -> str:
            return "woof"

    for animal in [Animal(), Dog()]:
        print(animal.speak())


# ============================================================
# 02. EXTEND INSTEAD OF REPLACE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Extend instead of replace')
    class Report:
        def render(self) -> str:
            return "report body"

    class SignedReport(Report):
        def render(self) -> str:
            return super().render() + " | signed"

    print(SignedReport().render())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
