"""
🐍 Python Hashlib — Runnable Learning Lab

Run: python -X utf8 hashlib_example.py
Python: 3.11+

Topics:
01. Hash a byte payload
02. Incremental hashing

SHA-256 integrity fingerprint hai; password storage ke liye fast hash alone suitable nahi.
"""

from __future__ import annotations

import hashlib


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. HASH A BYTE PAYLOAD
# ============================================================

def demo_01() -> None:
    section('01 🧪 Hash a byte payload')
    data = b"Python learning lab"
    digest = hashlib.sha256(data).hexdigest()
    print(digest, len(digest))
    print(hashlib.sha256(data + b"!").hexdigest() != digest)


# ============================================================
# 02. INCREMENTAL HASHING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Incremental hashing')
    hasher = hashlib.sha256()
    for chunk in [b"Python ", b"learning ", b"lab"]:
        hasher.update(chunk)
    print(hasher.hexdigest())
    assert hasher.digest() == hashlib.sha256(b"Python learning lab").digest()


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
