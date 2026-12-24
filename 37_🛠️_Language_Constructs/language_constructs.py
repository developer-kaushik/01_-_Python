"""
🐍 Python Language Constructs — Runnable Learning Lab

Run: python -X utf8 language_constructs.py
Python: 3.11+

Topics:
01. Unpacking and starred expressions
02. Loop else and assignment expression
03. Yield from delegation
04. Context manager and exception flow

Loop else tab chalta hai jab break nahi hua. yield from iterable delegate karta hai. finally exception ke time bhi cleanup execute karta hai.
"""

from __future__ import annotations

from contextlib import contextmanager


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. UNPACKING AND STARRED EXPRESSIONS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Unpacking and starred expressions')
    first, *middle, last = range(5)
    print(first, middle, last)
    settings = {"theme": "light", **{"theme": "dark", "size": 12}}
    print(settings)


# ============================================================
# 02. LOOP ELSE AND ASSIGNMENT EXPRESSION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Loop else and assignment expression')
    for number in [1, 3, 5]:
        if number % 2 == 0:
            break
    else:
        print("No even value found")
    if (length := len("Python")) > 3:
        print("Length:", length)


# ============================================================
# 03. YIELD FROM DELEGATION
# ============================================================

def demo_03() -> None:
    section('03 🧪 Yield from delegation')
    def values():
        yield "start"
        yield from range(3)
        yield "end"

    print(list(values()))


# ============================================================
# 04. CONTEXT MANAGER AND EXCEPTION FLOW
# ============================================================

def demo_04() -> None:
    section('04 🧪 Context manager and exception flow')
    @contextmanager
    def traced_scope():
        print("enter")
        try:
            yield "resource"
        finally:
            print("cleanup")

    with traced_scope() as resource:
        print(resource)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()
    demo_03()
    demo_04()


if __name__ == "__main__":
    main()
