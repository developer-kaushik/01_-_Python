"""
🐍 Python Orjson — Runnable Learning Lab

Run: python -X utf8 orjson_example.py
Python: 3.11+

Topics:
01. Fast bytes-oriented JSON serialization
02. Datetime and sorted pretty output

orjson.dumps bytes return karta hai, stdlib json.dumps str. JSON round trip datetime ko string bana deta hai.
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
# 01. FAST BYTES-ORIENTED JSON SERIALIZATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Fast bytes-oriented JSON serialization')
    import orjson
    record = {"name": "Kaushik", "score": 95}
    payload = orjson.dumps(record)
    print(type(payload).__name__, payload)
    print(orjson.loads(payload) == record)


# ============================================================
# 02. DATETIME AND SORTED PRETTY OUTPUT
# ============================================================

def demo_02() -> None:
    section('02 🧪 Datetime and sorted pretty output')
    from datetime import datetime, timezone
    import orjson
    data = {"time": datetime(2026, 1, 1, tzinfo=timezone.utc), "active": True}
    payload = orjson.dumps(data, option=orjson.OPT_INDENT_2 | orjson.OPT_SORT_KEYS)
    print(payload.decode("utf-8"))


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
        print("Install: python -m pip install orjson")
        raise SystemExit(1) from error
