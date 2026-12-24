"""
🐍 Python String — Runnable Learning Lab

Run: python -X utf8 string_example.py
Python: 3.11+

Topics:
01. Character classes
02. Templates and translation

ascii_letters ASCII-only hai; Unicode letters ke liye str.isalpha consider karo. Template missing keys par substitute KeyError raise karta hai.
"""

from __future__ import annotations

import string


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. CHARACTER CLASSES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Character classes')
    print(string.ascii_letters)
    print(string.digits)
    print(string.punctuation)
    print(all(character in string.hexdigits for character in "aF09"))


# ============================================================
# 02. TEMPLATES AND TRANSLATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Templates and translation')
    template = string.Template("Hello $name, welcome to $language")
    print(template.substitute(name="Kaushik", language="Python"))
    translation = str.maketrans({" ": "_", "!": None})
    print("Python notes!".translate(translation))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
