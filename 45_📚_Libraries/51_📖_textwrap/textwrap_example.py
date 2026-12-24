"""
🐍 Python Textwrap — Runnable Learning Lab

Run: python -X utf8 textwrap_example.py
Python: 3.11+

Topics:
01. Wrap and shorten text
02. Dedent and indent blocks

dedent common leading indentation remove karta hai; shorten whitespace collapse karta hai aur word boundaries preserve karta hai.
"""

from __future__ import annotations

import textwrap


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. WRAP AND SHORTEN TEXT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Wrap and shorten text')
    text = "Python makes text formatting readable and convenient."
    print(textwrap.fill(text, width=24))
    print(textwrap.shorten(text, width=30, placeholder="..."))


# ============================================================
# 02. DEDENT AND INDENT BLOCKS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Dedent and indent blocks')
    source = "    first line\n    second line\n"
    cleaned = textwrap.dedent(source)
    print(cleaned)
    print(textwrap.indent(cleaned, "> "))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
