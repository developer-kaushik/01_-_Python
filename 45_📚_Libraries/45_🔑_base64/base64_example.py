"""
🐍 Python Base64 — Runnable Learning Lab

Run: python -X utf8 base64_example.py
Python: 3.11+

Topics:
01. Binary to base64 and back
02. URL-safe encoding and validation

Base64 binary-to-text encoding hai, encryption nahi. Encoded payload generally original se bada hota hai.
"""

from __future__ import annotations

import base64


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. BINARY TO BASE64 AND BACK
# ============================================================

def demo_01() -> None:
    section('01 🧪 Binary to base64 and back')
    data = b"Python\x00bytes"
    encoded = base64.b64encode(data)
    print(encoded)
    print(base64.b64decode(encoded, validate=True) == data)


# ============================================================
# 02. URL-SAFE ENCODING AND VALIDATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 URL-safe encoding and validation')
    print(base64.urlsafe_b64encode(b"\xfb\xff"))
    try:
        base64.b64decode(b"not!base64", validate=True)
    except ValueError as error:
        print(type(error).__name__)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
