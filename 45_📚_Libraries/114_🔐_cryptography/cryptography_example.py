"""
🐍 Python Cryptography — Runnable Learning Lab

Run: python -X utf8 cryptography_example.py
Python: 3.11+

Topics:
01. Authenticated symmetric encryption
02. Reject a token with a different key

Fernet confidentiality aur integrity provide karta hai. Keys memory mein generate hoti hain aur print nahi hoti; real key storage separate design concern hai.
"""

from __future__ import annotations


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. AUTHENTICATED SYMMETRIC ENCRYPTION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Authenticated symmetric encryption')
    from cryptography.fernet import Fernet, InvalidToken
    key = Fernet.generate_key()
    cipher = Fernet(key)
    token = cipher.encrypt(b"Python private note")
    print("Encrypted bytes:", len(token))
    print(cipher.decrypt(token).decode())


# ============================================================
# 02. REJECT A TOKEN WITH A DIFFERENT KEY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Reject a token with a different key')
    from cryptography.fernet import Fernet, InvalidToken
    token = Fernet(Fernet.generate_key()).encrypt(b"message")
    try:
        Fernet(Fernet.generate_key()).decrypt(token)
    except InvalidToken:
        print("Authentication failed as expected")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        # Report the actual missing module, including optional dependencies.
        print(f"Missing module: {error.name}")
        print("Install: python -m pip install cryptography")
        raise SystemExit(1) from error
