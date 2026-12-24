"""
🐍 Python Class Attributes — Runnable Learning Lab

Run: python -X utf8 class_attributes.py
Python: 3.11+

Topics:
01. Shared defaults and shadowing
02. Mutable class attribute pitfall

Class attributes shared lookup defaults hain. Instance assignment shadow karta hai; shared mutable lists accidental cross-instance state bana sakti hain.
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
# 01. SHARED DEFAULTS AND SHADOWING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Shared defaults and shadowing')
    class Employee:
        company = "Python Lab"

    first, second = Employee(), Employee()
    first.company = "Personal override"
    Employee.company = "New company"
    print(first.company, second.company)
    print(vars(first), vars(second))


# ============================================================
# 02. MUTABLE CLASS ATTRIBUTE PITFALL
# ============================================================

def demo_02() -> None:
    section('02 🧪 Mutable class attribute pitfall')
    class Team:
        def __init__(self):
            # Mutable containers belong to each instance when state is independent.
            self.members: list[str] = []

    first, second = Team(), Team()
    first.members.append("A")
    print(first.members, second.members)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
