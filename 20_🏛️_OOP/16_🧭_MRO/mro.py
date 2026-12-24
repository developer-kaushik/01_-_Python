"""
🐍 Python Mro — Runnable Learning Lab

Run: python -X utf8 mro.py
Python: 3.11+

Topics:
01. Diamond method resolution order
02. Inspect inherited implementation

Python C3 linearization use karta hai. MRO ordered class sequence hai, simple recursive tree traversal nahi.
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
# 01. DIAMOND METHOD RESOLUTION ORDER
# ============================================================

def demo_01() -> None:
    section('01 🧪 Diamond method resolution order')
    class Root:
        pass

    class Left(Root):
        pass

    class Right(Root):
        pass

    class Diamond(Left, Right):
        pass

    print([cls.__name__ for cls in Diamond.mro()])
    print("Root occurs once:", Diamond.mro().count(Root) == 1)


# ============================================================
# 02. INSPECT INHERITED IMPLEMENTATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Inspect inherited implementation')
    class Base:
        def identify(self) -> str:
            return "Base.identify"

    class Child(Base):
        pass

    print(Child().identify())
    print(Child.identify.__qualname__)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
