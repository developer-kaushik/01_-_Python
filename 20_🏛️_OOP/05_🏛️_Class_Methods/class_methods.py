"""
🐍 Python Class Methods — Runnable Learning Lab

Run: python -X utf8 class_methods.py
Python: 3.11+

Topics:
01. Alternate constructor
02. Subclass-aware construction

`@classmethod` ko cls milta hai. Alternate constructors mein cls(...) use karne se subclasses preserve hote hain.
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
# 01. ALTERNATE CONSTRUCTOR
# ============================================================

def demo_01() -> None:
    section('01 🧪 Alternate constructor')
    class User:
        def __init__(self, name: str, age: int):
            self.name = name
            self.age = age

        @classmethod
        def from_csv(cls, row: str):
            name, age = row.split(",")
            return cls(name.strip(), int(age))

    print(vars(User.from_csv("Kaushik, 21")))


# ============================================================
# 02. SUBCLASS-AWARE CONSTRUCTION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Subclass-aware construction')
    class Record:
        @classmethod
        def create(cls):
            return cls()

    class SpecialRecord(Record):
        pass

    print(type(Record.create()).__name__)
    print(type(SpecialRecord.create()).__name__)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
