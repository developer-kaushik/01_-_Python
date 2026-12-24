"""
🐍 Python Unicodedata — Runnable Learning Lab

Run: python -X utf8 unicodedata_example.py
Python: 3.11+

Topics:
01. Character names and categories
02. Normalize equivalent spellings

Normalization canonical representations reconcile karta hai; visually similar characters always equivalent nahi hote.
"""

from __future__ import annotations

import unicodedata


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. CHARACTER NAMES AND CATEGORIES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Character names and categories')
    for character in ["A", "é", "₹", "🐍"]:
        print(character, unicodedata.name(character), unicodedata.category(character))


# ============================================================
# 02. NORMALIZE EQUIVALENT SPELLINGS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Normalize equivalent spellings')
    first, second = "é", "e\u0301"
    print("Raw equal:", first == second)
    print("NFC equal:", unicodedata.normalize("NFC", first) == unicodedata.normalize("NFC", second))
    print("Digit value:", unicodedata.digit("५"))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
