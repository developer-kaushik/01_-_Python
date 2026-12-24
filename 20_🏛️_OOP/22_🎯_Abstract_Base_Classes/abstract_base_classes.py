"""
🐍 Python Abstract Base Classes — Runnable Learning Lab

Run: python -X utf8 abstract_base_classes.py
Python: 3.11+

Topics:
01. Abstract contract
02. Incomplete implementation is rejected

ABC explicit inheritance-based interface hai. Abstract methods implement hue bina instance create nahi hota.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. ABSTRACT CONTRACT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Abstract contract')
    class Shape(ABC):
        @abstractmethod
        def area(self) -> float:
            raise NotImplementedError

    class Square(Shape):
        def __init__(self, side: float):
            self.side = side

        def area(self) -> float:
            return self.side ** 2

    print(Square(4).area())


# ============================================================
# 02. INCOMPLETE IMPLEMENTATION IS REJECTED
# ============================================================

def demo_02() -> None:
    section('02 🧪 Incomplete implementation is rejected')
    class Shape(ABC):
        @abstractmethod
        def area(self) -> float:
            raise NotImplementedError

    class Incomplete(Shape):
        pass

    try:
        Incomplete()
    except TypeError as error:
        print("Abstract class:", error)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
