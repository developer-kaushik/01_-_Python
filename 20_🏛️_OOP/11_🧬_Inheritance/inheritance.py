"""
🐍 Python Inheritance — Runnable Learning Lab

Run: python -X utf8 inheritance.py
Python: 3.11+

Topics:
01. Inherited behavior
02. Relationship checks

Inheritance is-a relationship model karta hai. Child class parent behavior inherit ya override kar sakti hai.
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
# 01. INHERITED BEHAVIOR
# ============================================================

def demo_01() -> None:
    section('01 🧪 Inherited behavior')
    class Animal:
        def __init__(self, name: str):
            self.name = name

        def describe(self) -> str:
            return f"Animal: {self.name}"

    class Dog(Animal):
        def speak(self) -> str:
            return "woof"

    dog = Dog("Bruno")
    print(dog.describe(), dog.speak())


# ============================================================
# 02. RELATIONSHIP CHECKS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Relationship checks')
    class Parent:
        pass

    class Child(Parent):
        pass

    print(issubclass(Child, Parent))
    print(isinstance(Child(), Parent))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
