"""
🐍 Python Classes — Runnable Learning Lab

Run: python -X utf8 classes.py
Python: 3.11+

Topics:
01. Class definition and instances
02. Class namespace versus instance namespace

Class ek blueprint hai; instance apna state rakhta hai. Methods class mein define hote hain aur instance ke saath bind hote hain.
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
# 01. CLASS DEFINITION AND INSTANCES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Class definition and instances')
    class Student:
        school = "Python Lab"

        def __init__(self, name: str):
            self.name = name

        def introduce(self) -> str:
            return f"{self.name} studies at {self.school}"

    student = Student("Kaushik")
    print(student.introduce())
    print("Type:", type(student).__name__)


# ============================================================
# 02. CLASS NAMESPACE VERSUS INSTANCE NAMESPACE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Class namespace versus instance namespace')
    class Course:
        language = "Python"
        level: str

    course = Course()
    course.level = "beginner"
    print("Class:", Course.language)
    print("Instance:", vars(course))
    print("Inherited lookup:", course.language)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
