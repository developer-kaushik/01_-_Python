"""
🐍 Python Aggregation — Runnable Learning Lab

Run: python -X utf8 aggregation.py
Python: 3.11+

Topics:
01. Independent objects supplied to owner
02. Shared dependency

Aggregation mein components independently exist karte hain aur caller se supply hote hain. Ownership design convention hai.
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
# 01. INDEPENDENT OBJECTS SUPPLIED TO OWNER
# ============================================================

def demo_01() -> None:
    section('01 🧪 Independent objects supplied to owner')
    class Teacher:
        def __init__(self, name: str):
            self.name = name

    class Department:
        def __init__(self, teachers: list[Teacher]):
            self.teachers = list(teachers)

    teacher = Teacher("Asha")
    department = Department([teacher])
    print(department.teachers[0] is teacher)
    del department
    print("Teacher still referenced:", teacher.name)


# ============================================================
# 02. SHARED DEPENDENCY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Shared dependency')
    class Logger:
        def log(self, message: str) -> str:
            return f"LOG: {message}"

    shared = Logger()
    services = [{"logger": shared}, {"logger": shared}]
    print(services[0]["logger"] is services[1]["logger"])
    print(shared.log("two services share one logger"))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
