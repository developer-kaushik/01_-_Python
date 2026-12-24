"""
🐍 Python Object Identity — Runnable Learning Lab

Run: python -X utf8 object_identity.py
Python: 3.11+

Topics:
01. Identity and equality
02. Sentinel identity

id live object ke lifetime tak unique hai; reuse possible hai. None ya sentinel compare karne ke liye is use karo.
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
# 01. IDENTITY AND EQUALITY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Identity and equality')
    first = {"score": 10}
    second = {"score": 10}
    alias = first
    print("Value equality:", first == second)
    print("Distinct identity:", first is second)
    print("Alias identity:", first is alias)
    print("Live object ids:", id(first), id(second))


# ============================================================
# 02. SENTINEL IDENTITY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Sentinel identity')
    missing = object()
    settings = {"theme": None}
    for key in ["theme", "language"]:
        value = settings.get(key, missing)
        print(key, "absent" if value is missing else value)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
