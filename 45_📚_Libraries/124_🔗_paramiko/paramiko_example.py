"""
🐍 Python Paramiko — Runnable Learning Lab

Run: python -X utf8 paramiko_example.py
Python: 3.11+

Topics:
01. Generate a temporary public key
02. Configure strict host-key checking without connecting

No SSH connection is opened. RejectPolicy unknown hosts reject karta hai; real trusted host keys provision karo. Private key print/save nahi hoti.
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
# 01. GENERATE A TEMPORARY PUBLIC KEY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Generate a temporary public key')
    import paramiko
    key = paramiko.RSAKey.generate(bits=2048)
    print("Type:", key.get_name(), "Bits:", key.get_bits())
    print("Public key prefix:", key.get_base64()[:24])


# ============================================================
# 02. CONFIGURE STRICT HOST-KEY CHECKING WITHOUT CONNECTING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Configure strict host-key checking without connecting')
    import paramiko
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.RejectPolicy())
    try:
        print("Known hosts in local client:", len(client.get_host_keys()))
    finally:
        client.close()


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
        print("Install: python -m pip install paramiko")
        raise SystemExit(1) from error
