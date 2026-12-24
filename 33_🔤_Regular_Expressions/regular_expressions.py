"""
🐍 Python Regular Expressions — Runnable Learning Lab

Run: python -X utf8 regular_expressions.py
Python: 3.11+

Topics:
01. Search match and fullmatch
02. Named capture groups and iteration
03. Substitution splitting and escaping
04. Greedy lazy and flags

Raw strings regex backslashes ko readable rakhte hain. Validation ke liye fullmatch use karo. HTML parsing ke liye proper parser better hai; nested repetition pathological backtracking create kar sakta hai.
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
# 01. SEARCH MATCH AND FULLMATCH
# ============================================================

def demo_01() -> None:
    section('01 🧪 Search match and fullmatch')
    text = "Order PY-2026 costs 450 rupees"
    print("Search:", re.search(r"PY-\d+", text).group())
    print("Match at start:", re.match(r"PY-\d+", text))
    print("Full validation:", bool(re.fullmatch(r"PY-\d{4}", "PY-2026")))


# ============================================================
# 02. NAMED CAPTURE GROUPS AND ITERATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Named capture groups and iteration')
    pattern = re.compile(r"(?P<item>[A-Za-z]+):(?P<count>\d+)")
    for match in pattern.finditer("books:3 pens:5"):
        print(match.groupdict(), match.span())


# ============================================================
# 03. SUBSTITUTION SPLITTING AND ESCAPING
# ============================================================

def demo_03() -> None:
    section('03 🧪 Substitution splitting and escaping')
    print(re.sub(r"\s+", " ", "Python   makes\ttext easy"))
    print(re.split(r"[,;]\s*", "red, green; blue"))
    literal = "price[0]"
    print(bool(re.fullmatch(re.escape(literal), literal)))


# ============================================================
# 04. GREEDY LAZY AND FLAGS
# ============================================================

def demo_04() -> None:
    section('04 🧪 Greedy lazy and flags')
    text = "<b>one</b><b>two</b>"
    print("Greedy:", re.findall(r"<b>.*</b>", text))
    print("Lazy:", re.findall(r"<b>.*?</b>", text))
    print("Ignore case:", re.findall(r"python", "Python PYTHON", re.IGNORECASE))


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
