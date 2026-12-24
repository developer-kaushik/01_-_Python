"""
🐍 Python Bcrypt — Runnable Learning Lab

Run: python -X utf8 bcrypt_example.py
Python: 3.11+

Topics:
01. Hash and verify a password
02. Salt makes repeated hashes different

rounds=4 sirf fast learning demo ke liye hai; production cost separately calibrate karo. bcrypt input byte length restrictions ko account karo.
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
# 01. HASH AND VERIFY A PASSWORD
# ============================================================

def demo_01() -> None:
    section('01 🧪 Hash and verify a password')
    import bcrypt
    password = b"local-demo-password"
    hashed = bcrypt.hashpw(password, bcrypt.gensalt(rounds=4))
    print("Valid:", bcrypt.checkpw(password, hashed))
    print("Wrong password:", bcrypt.checkpw(b"wrong", hashed))


# ============================================================
# 02. SALT MAKES REPEATED HASHES DIFFERENT
# ============================================================

def demo_02() -> None:
    section('02 🧪 Salt makes repeated hashes different')
    import bcrypt
    first = bcrypt.hashpw(b"demo", bcrypt.gensalt(rounds=4))
    second = bcrypt.hashpw(b"demo", bcrypt.gensalt(rounds=4))
    print("Different hashes:", first != second)
    print("Both verify:", bcrypt.checkpw(b"demo", first) and bcrypt.checkpw(b"demo", second))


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
        print("Install: python -m pip install bcrypt")
        raise SystemExit(1) from error
