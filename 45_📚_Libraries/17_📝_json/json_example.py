"""
🐍 Python Json — Runnable Learning Lab

Run: python -X utf8 json_example.py
Python: 3.11+

Topics:
01. Serialize and deserialize
02. Invalid documents and strict numbers

JSON keys strings hote hain aur Python tuples arrays ban jaate hain. allow_nan=False strict interoperable JSON ke liye useful hai.
"""

from __future__ import annotations

import json


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. SERIALIZE AND DESERIALIZE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Serialize and deserialize')
    data = {"name": "Kaushik", "languages": ["Python"], "active": True}
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    print(payload)
    print(json.loads(payload) == data)


# ============================================================
# 02. INVALID DOCUMENTS AND STRICT NUMBERS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Invalid documents and strict numbers')
    try:
        json.loads('{"name":}')
    except json.JSONDecodeError as error:
        print("Invalid JSON at:", error.lineno, error.colno)
    try:
        json.dumps(float("nan"), allow_nan=False)
    except ValueError as error:
        print(error)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
