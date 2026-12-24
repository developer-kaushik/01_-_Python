"""
🐍 Python Re — Runnable Learning Lab

Run: python -X utf8 re_example.py
Python: 3.11+

Topics:
01. Compiled matching and groups
02. Substitution and literal escaping

Raw strings regex escaping simplify karte hain. search anywhere match karta hai; fullmatch complete validation karta hai.
"""

from __future__ import annotations

import re


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. COMPILED MATCHING AND GROUPS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Compiled matching and groups')
    pattern = re.compile(r"(?P<name>[A-Za-z]+)=(?P<value>\d+)")
    for match in pattern.finditer("books=3 pens=7"):
        print(match.groupdict())
    print(bool(re.fullmatch(r"[A-Z]{2}-\d{3}", "PY-123")))


# ============================================================
# 02. SUBSTITUTION AND LITERAL ESCAPING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Substitution and literal escaping')
    print(re.sub(r"\s+", " ", "Python   text\ncleanup"))
    literal = "a+b[0]"
    print(bool(re.fullmatch(re.escape(literal), literal)))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
