"""
🐍 Python Unicode — Runnable Learning Lab

Run: python -X utf8 unicode.py
Python: 3.11+

Topics:
01. Code points bytes and text
02. Normalization
03. Character properties
04. Case folding and decoding errors

str Unicode code points store karta hai; bytes encoded representation hain. len() user-perceived grapheme count guarantee nahi karta. File encoding explicit rakho.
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
# 01. CODE POINTS BYTES AND TEXT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Code points bytes and text')
    text = "Python नमस्ते 🐍"
    encoded = text.encode("utf-8")
    print(text)
    print("Code points:", len(text), "UTF-8 bytes:", len(encoded))
    print(encoded.decode("utf-8") == text)


# ============================================================
# 02. NORMALIZATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Normalization')
    composed = "é"
    decomposed = "e\u0301"
    print("Before normalization:", composed == decomposed)
    print("After NFC:", unicodedata.normalize("NFC", composed) == unicodedata.normalize("NFC", decomposed))


# ============================================================
# 03. CHARACTER PROPERTIES
# ============================================================

def demo_03() -> None:
    section('03 🧪 Character properties')
    for character in ["A", "é", "🐍", "१"]:
        print(character, hex(ord(character)), unicodedata.name(character), unicodedata.category(character))


# ============================================================
# 04. CASE FOLDING AND DECODING ERRORS
# ============================================================

def demo_04() -> None:
    section('04 🧪 Case folding and decoding errors')
    print("Case-insensitive:", "Straße".casefold() == "STRASSE".casefold())
    try:
        b"\xff".decode("utf-8")
    except UnicodeDecodeError as error:
        print(type(error).__name__)
    print("Replacement:", b"\xff".decode("utf-8", errors="replace"))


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
