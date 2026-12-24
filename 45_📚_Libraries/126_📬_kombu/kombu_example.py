"""
🐍 Python Kombu — Runnable Learning Lab

Run: python -X utf8 kombu_example.py
Python: 3.11+

Topics:
01. In-memory message publishing and consumption
02. Declare routing objects locally

Memory transport sirf current process ke liye hai; durable distributed broker nahi. Successful processing ke baad message ack karo.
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
# 01. IN-MEMORY MESSAGE PUBLISHING AND CONSUMPTION
# ============================================================

def demo_01() -> None:
    section('01 🧪 In-memory message publishing and consumption')
    from kombu import Connection
    with Connection("memory://") as connection:
        queue = connection.SimpleQueue("learning-lab")
        try:
            queue.put({"topic": "Python"}, serializer="json")
            message = queue.get(block=False)
            print(message.payload)
            message.ack()
        finally:
            queue.close()


# ============================================================
# 02. DECLARE ROUTING OBJECTS LOCALLY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Declare routing objects locally')
    from kombu import Exchange, Queue
    exchange = Exchange("learning", type="direct")
    queue = Queue("python", exchange=exchange, routing_key="python")
    print(exchange.name, exchange.type, queue.name, queue.routing_key)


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
        print("Install: python -m pip install kombu")
        raise SystemExit(1) from error
