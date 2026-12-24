"""
🐍 Python Codecs — Runnable Learning Lab

Run: python -X utf8 codecs_example.py
Python: 3.11+

Topics:
01. Encoding and decoding
02. Incremental decoding across byte boundaries

Incremental decoder multi-byte sequences ko chunk boundaries ke across handle karta hai.
"""

from __future__ import annotations

import codecs


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. ENCODING AND DECODING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Encoding and decoding')
    text = "Python नमस्ते"
    encoded = codecs.encode(text, "utf-8")
    print(encoded)
    print(codecs.decode(encoded, "utf-8") == text)


# ============================================================
# 02. INCREMENTAL DECODING ACROSS BYTE BOUNDARIES
# ============================================================

def demo_02() -> None:
    section('02 🧪 Incremental decoding across byte boundaries')
    data = "é🐍".encode("utf-8")
    decoder = codecs.getincrementaldecoder("utf-8")()
    parts = [decoder.decode(bytes([value])) for value in data]
    parts.append(decoder.decode(b"", final=True))
    print("".join(parts))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
