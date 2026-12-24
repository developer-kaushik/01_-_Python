"""
🐍 Python Static Methods — Runnable Learning Lab

Run: python -X utf8 static_methods.py
Python: 3.11+

Topics:
01. Stateless utility
02. Validation helper

`@staticmethod` ko self ya cls automatically nahi milta. Related stateless utility class ke namespace mein rakh sakte ho.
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
# 01. STATELESS UTILITY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Stateless utility')
    class Temperature:
        @staticmethod
        def celsius_to_fahrenheit(value: float) -> float:
            return value * 9 / 5 + 32

    print(Temperature.celsius_to_fahrenheit(0))
    print(Temperature().celsius_to_fahrenheit(100))


# ============================================================
# 02. VALIDATION HELPER
# ============================================================

def demo_02() -> None:
    section('02 🧪 Validation helper')
    class Username:
        @staticmethod
        def is_valid(value: str) -> bool:
            return value.isidentifier() and len(value) >= 3

    for candidate in ["kaushik", "12name", "ab"]:
        print(candidate, Username.is_valid(candidate))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
