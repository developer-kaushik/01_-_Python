"""
🐍 Python Typing — Runnable Learning Lab

Run: python -X utf8 typing_example.py
Python: 3.11+

Topics:
01. Typed dictionary and function hints
02. Protocol-based interfaces

Type hints default se runtime enforce nahi hote. TypedDict ordinary dict hi hai; Protocol structural interfaces describe karta hai.
"""

from __future__ import annotations

from typing import TypedDict, Protocol, get_type_hints


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. TYPED DICTIONARY AND FUNCTION HINTS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Typed dictionary and function hints')
    class Student(TypedDict):
        name: str
        score: int

    def passed(student: Student) -> bool:
        return student["score"] >= 40

    print(passed({"name": "Asha", "score": 90}))
    print("Hints guide static analysis; runtime validation is separate.")


# ============================================================
# 02. PROTOCOL-BASED INTERFACES
# ============================================================

def demo_02() -> None:
    section('02 🧪 Protocol-based interfaces')
    class Renderable(Protocol):
        def render(self) -> str: ...

    class Card:
        def render(self) -> str:
            return "Python card"

    def show(value: Renderable) -> str:
        return value.render()

    print(show(Card()))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
