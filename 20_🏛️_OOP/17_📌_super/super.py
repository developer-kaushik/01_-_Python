"""
🐍 Python Super — Runnable Learning Lab

Run: python -X utf8 super.py
Python: 3.11+

Topics:
01. Extend parent initialization
02. Cooperative method chain

super() current MRO mein next implementation ko delegate karta hai. Multiple inheritance mein next class direct parent se different ho sakti hai.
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
# 01. EXTEND PARENT INITIALIZATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Extend parent initialization')
    class Person:
        def __init__(self, name: str):
            self.name = name

    class Student(Person):
        def __init__(self, name: str, course: str):
            super().__init__(name)
            self.course = course

    print(vars(Student("Kaushik", "Python")))


# ============================================================
# 02. COOPERATIVE METHOD CHAIN
# ============================================================

def demo_02() -> None:
    section('02 🧪 Cooperative method chain')
    class Base:
        def steps(self) -> list[str]:
            return ["base"]

    class Audit(Base):
        def steps(self) -> list[str]:
            return ["audit"] + super().steps()

    class Cache(Base):
        def steps(self) -> list[str]:
            return ["cache"] + super().steps()

    class Service(Audit, Cache):
        pass

    print(Service().steps())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
