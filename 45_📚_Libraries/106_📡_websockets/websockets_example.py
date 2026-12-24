"""
🐍 Python Websockets — Runnable Learning Lab

Run: python -X utf8 websockets_example.py
Python: 3.11+

Topics:
01. Parse WebSocket addresses locally
02. Sans I/O frame serialization

Sans I/O frame demo socket connect nahi karta. Client-to-server frames protocol ke according masked hone chahiye; mask=False server frame example hai.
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
# 01. PARSE WEBSOCKET ADDRESSES LOCALLY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse WebSocket addresses locally')
    from websockets.uri import parse_uri
    address = parse_uri("wss://example.com/chat?room=python")
    print(address.host, address.port, address.secure, address.resource_name)


# ============================================================
# 02. SANS I/O FRAME SERIALIZATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Sans I/O frame serialization')
    from websockets.frames import Frame, OP_TEXT
    frame = Frame(OP_TEXT, "Hello Python".encode("utf-8"))
    payload = frame.serialize(mask=False)
    print("Opcode:", frame.opcode, "Payload:", frame.data)
    print("Wire bytes:", payload)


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
        print("Install: python -m pip install websockets")
        raise SystemExit(1) from error
