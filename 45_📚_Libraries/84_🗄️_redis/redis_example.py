"""
🐍 Python Redis — Runnable Learning Lab

Run: python -X utf8 redis_example.py
Python: 3.11+

Topics:
01. Encode Redis protocol locally
02. Build a transaction without executing

Commands queue/serialize hote hain; execute nahi hota aur server required nahi. Redis API internals vary kar sakte hain; production code public client methods use kare.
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
# 01. ENCODE REDIS PROTOCOL LOCALLY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Encode Redis protocol locally')
    from redis.connection import PythonRespSerializer
    serializer = PythonRespSerializer(buffer_cutoff=6000, encode=lambda value: str(value).encode())
    print(b"".join(serializer.pack("SET", "learning:topic", "Python")))


# ============================================================
# 02. BUILD A TRANSACTION WITHOUT EXECUTING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Build a transaction without executing')
    from redis import Redis
    client = Redis(host="localhost", port=6379, socket_connect_timeout=1, decode_responses=True)
    try:
        with client.pipeline(transaction=True) as pipeline:
            pipeline.set("learning:topic", "Python", ex=60)
            pipeline.get("learning:topic")
            print("Queued commands:", len(pipeline.command_stack))
            # pipeline.execute() would contact a running Redis server.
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
        print("Install: python -m pip install redis")
        raise SystemExit(1) from error
