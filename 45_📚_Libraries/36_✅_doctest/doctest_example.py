"""
🐍 Python Doctest — Runnable Learning Lab

Run: python -X utf8 doctest_example.py
Python: 3.11+

Topics:
01. Executable documentation
02. Direct docstring inspection

Doctest examples expected textual output compare karte hain. Nondeterministic repr, timing aur unordered output ko avoid karo.
"""

from __future__ import annotations

import doctest


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. EXECUTABLE DOCUMENTATION
# ============================================================

def double(number: int) -> int:
    """Double a number.

    >>> double(3)
    6
    >>> double(-2)
    -4
    """
    return number * 2


def demo_01() -> None:
    section('01 🧪 Executable documentation')
    runner = doctest.DocTestRunner()
    test = doctest.DocTestFinder().find(double)[0]
    runner.run(test)
    summary = runner.summarize()
    print(summary)
    assert summary.failed == 0


# ============================================================
# 02. DIRECT DOCSTRING INSPECTION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Direct docstring inspection')
    print(double.__doc__)
    print("Result:", double(21))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
