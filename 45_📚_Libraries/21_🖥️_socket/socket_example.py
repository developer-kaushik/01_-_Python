"""
🐍 Python Socket — Runnable Learning Lab

Run: python -X utf8 socket_example.py
Python: 3.11+

Topics:
01. Address parsing without network access
02. Socket configuration and cleanup

TCP stream sockets message boundaries preserve nahi karte. Demo connection open nahi karta; socket context manager close handle karta hai.
"""

from __future__ import annotations

import socket
import ipaddress


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. ADDRESS PARSING WITHOUT NETWORK ACCESS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Address parsing without network access')
    address = ipaddress.ip_address("127.0.0.1")
    print("Loopback:", address.is_loopback)
    packed = socket.inet_pton(socket.AF_INET, str(address))
    print(packed, socket.inet_ntop(socket.AF_INET, packed))


# ============================================================
# 02. SOCKET CONFIGURATION AND CLEANUP
# ============================================================

def demo_02() -> None:
    section('02 🧪 Socket configuration and cleanup')
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as connection:
        connection.settimeout(2.0)
        print("Family:", connection.family)
        print("Type:", connection.type)
        print("Timeout:", connection.gettimeout())
    # No bind, listen or connect is performed.


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
