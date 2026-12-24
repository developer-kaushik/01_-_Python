"""
🐍 Python Object Initialization — Runnable Learning Lab

Run: python -X utf8 object_initialization.py
Python: 3.11+

Topics:
01. Validate before publishing state
02. Fresh mutable defaults

Initialization object ke invariants establish karta hai. Mutable defaults ke liye None sentinel aur defensive copies use karo.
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
# 01. VALIDATE BEFORE PUBLISHING STATE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Validate before publishing state')
    class Range:
        def __init__(self, start: int, stop: int):
            if start > stop:
                raise ValueError("start must not exceed stop")
            self.start = start
            self.stop = stop

    print(vars(Range(1, 5)))
    try:
        Range(9, 2)
    except ValueError as error:
        print(error)


# ============================================================
# 02. FRESH MUTABLE DEFAULTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Fresh mutable defaults')
    class Notebook:
        def __init__(self, notes: list[str] | None = None):
            self.notes = list(notes) if notes is not None else []

    source = ["first"]
    notebook = Notebook(source)
    source.append("outside")
    print(notebook.notes, source)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
