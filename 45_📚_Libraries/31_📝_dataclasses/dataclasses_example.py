"""
🐍 Python Dataclasses — Runnable Learning Lab

Run: python -X utf8 dataclasses_example.py
Python: 3.11+

Topics:
01. Generated initializer equality and repr
02. Frozen value objects

Mutable defaults ke liye default_factory use karo. frozen=True attribute reassignment block karta hai; nested mutables deeply immutable nahi bante.
"""

from __future__ import annotations

from dataclasses import dataclass, field, asdict, replace


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. GENERATED INITIALIZER EQUALITY AND REPR
# ============================================================

def demo_01() -> None:
    section('01 🧪 Generated initializer equality and repr')
    @dataclass
    class Student:
        name: str
        scores: list[int] = field(default_factory=list)

    first, second = Student("Asha"), Student("Dev")
    first.scores.append(95)
    print(first, second)
    print(asdict(first))


# ============================================================
# 02. FROZEN VALUE OBJECTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Frozen value objects')
    @dataclass(frozen=True)
    class Point:
        x: int
        y: int

    point = Point(1, 2)
    print(point == Point(1, 2))
    print(replace(point, x=5))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
