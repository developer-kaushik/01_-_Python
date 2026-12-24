"""
🐍 Python Websocket Client — Runnable Learning Lab

Run: python -X utf8 websocket_client_example.py
Python: 3.11+

Topics:
01. Construct a text frame
02. Configure callbacks without opening a socket

websocket-client synchronous callback client hai. Demo locally callbacks invoke karta hai; run_forever server connection start karega.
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
# 01. CONSTRUCT A TEXT FRAME
# ============================================================

def demo_01() -> None:
    section('01 🧪 Construct a text frame')
    from websocket import ABNF
    frame = ABNF.create_frame("Hello Python", ABNF.OPCODE_TEXT)
    print("Opcode:", frame.opcode, "FIN:", frame.fin)
    print("Frame byte length:", len(frame.format()))


# ============================================================
# 02. CONFIGURE CALLBACKS WITHOUT OPENING A SOCKET
# ============================================================

def demo_02() -> None:
    section('02 🧪 Configure callbacks without opening a socket')
    from websocket import WebSocketApp
    messages: list[str] = []
    def on_message(connection, message):
        messages.append(message)

    app = WebSocketApp("wss://example.com/chat", on_message=on_message)
    app.on_message(app, "local demo message")
    print(messages)
    # run_forever() would start a live connection; it isn't called here.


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
        print("Install: python -m pip install websocket-client")
        raise SystemExit(1) from error
