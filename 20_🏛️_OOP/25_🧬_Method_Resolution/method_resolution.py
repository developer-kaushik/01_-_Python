"""
🐍 Python Method Resolution — Runnable Learning Lab

Run: python -X utf8 method_resolution.py
Python: 3.11+

Topics:
01. Find the defining class
02. Instance shadowing of ordinary methods

Ordinary method lookup MRO ke first definition ko use karta hai, lekin instance attribute non-data descriptors ko shadow kar sakta hai.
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
# 01. FIND THE DEFINING CLASS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Find the defining class')
    class Root:
        def action(self) -> str:
            return "root"

    class Left(Root):
        pass

    class Right(Root):
        def action(self) -> str:
            return "right"

    class Leaf(Left, Right):
        pass

    print(Leaf().action())
    for cls in Leaf.__mro__:
        if "action" in vars(cls):
            print("First defining class:", cls.__name__)
            break


# ============================================================
# 02. INSTANCE SHADOWING OF ORDINARY METHODS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Instance shadowing of ordinary methods')
    class Service:
        def name(self) -> str:
            return "class method"

    service = Service()
    print(service.name())
    service.name = lambda: "instance override"
    print(service.name())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
