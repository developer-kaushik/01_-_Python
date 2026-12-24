"""
🐍 Python Properties — Runnable Learning Lab

Run: python -X utf8 properties.py
Python: 3.11+

Topics:
01. Validated property setter
02. Computed property

Property attribute syntax ke saath method behavior deta hai. Backing attribute alag rakho taaki setter recursion na ho.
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
# 01. VALIDATED PROPERTY SETTER
# ============================================================

def demo_01() -> None:
    section('01 🧪 Validated property setter')
    class Temperature:
        def __init__(self, celsius: float):
            self.celsius = celsius

        @property
        def celsius(self) -> float:
            return self._celsius

        @celsius.setter
        def celsius(self, value: float) -> None:
            if value < -273.15:
                raise ValueError("below absolute zero")
            self._celsius = value

    temperature = Temperature(25)
    print(temperature.celsius)
    try:
        temperature.celsius = -300
    except ValueError as error:
        print(error)


# ============================================================
# 02. COMPUTED PROPERTY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Computed property')
    class Rectangle:
        def __init__(self, width: int, height: int):
            self.width, self.height = width, height

        @property
        def area(self) -> int:
            return self.width * self.height

    rectangle = Rectangle(3, 4)
    print(rectangle.area)
    rectangle.width = 5
    print(rectangle.area)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
