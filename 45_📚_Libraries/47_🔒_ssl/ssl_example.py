"""
🐍 Python Ssl — Runnable Learning Lab

Run: python -X utf8 ssl_example.py
Python: 3.11+

Topics:
01. Verified client context
02. TLS capabilities

create_default_context certificate verification aur hostname checks enable karta hai. Demo handshake/network call nahi karta.
"""

from __future__ import annotations

import ssl


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. VERIFIED CLIENT CONTEXT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Verified client context')
    context = ssl.create_default_context()
    print("Hostname checking:", context.check_hostname)
    print("Certificate required:", context.verify_mode == ssl.CERT_REQUIRED)
    print("Minimum version:", context.minimum_version)


# ============================================================
# 02. TLS CAPABILITIES
# ============================================================

def demo_02() -> None:
    section('02 🧪 TLS capabilities')
    print("OpenSSL:", ssl.OPENSSL_VERSION)
    print("TLS 1.3 support:", ssl.HAS_TLSv1_3)
    print("CA paths:", ssl.get_default_verify_paths())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
