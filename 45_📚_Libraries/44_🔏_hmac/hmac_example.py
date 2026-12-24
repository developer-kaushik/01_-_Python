"""
🐍 Python Hmac — Runnable Learning Lab

Run: python -X utf8 hmac_example.py
Python: 3.11+

Topics:
01. Authenticate a message
02. Reject modified data

HMAC integrity aur authenticity shared secret par depend karte hain. compare_digest use karo; demo key production mein reuse mat karo.
"""

from __future__ import annotations

import hashlib
import hmac


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. AUTHENTICATE A MESSAGE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Authenticate a message')
    key = b"local-demo-key-not-for-production"
    message = b"amount=100"
    signature = hmac.new(key, message, hashlib.sha256).hexdigest()
    print("Signature:", signature)
    print("Verified:", hmac.compare_digest(signature, hmac.new(key, message, hashlib.sha256).hexdigest()))


# ============================================================
# 02. REJECT MODIFIED DATA
# ============================================================

def demo_02() -> None:
    section('02 🧪 Reject modified data')
    expected = hmac.new(b"demo", b"original", hashlib.sha256).digest()
    modified = hmac.new(b"demo", b"modified", hashlib.sha256).digest()
    print("Tampered matches:", hmac.compare_digest(expected, modified))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
