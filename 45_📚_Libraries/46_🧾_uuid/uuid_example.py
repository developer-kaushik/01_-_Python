"""
🐍 Python Uuid — Runnable Learning Lab

Run: python -X utf8 uuid_example.py
Python: 3.11+

Topics:
01. Random identifiers
02. Deterministic namespaced identifiers

uuid4 random identifier hai; uuid5 namespace/name se deterministic hai. UUID ko secret authentication token assume mat karo.
"""

from __future__ import annotations

import uuid


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. RANDOM IDENTIFIERS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Random identifiers')
    identifier = uuid.uuid4()
    print(identifier, identifier.version)
    print(uuid.UUID(str(identifier)) == identifier)


# ============================================================
# 02. DETERMINISTIC NAMESPACED IDENTIFIERS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Deterministic namespaced identifiers')
    first = uuid.uuid5(uuid.NAMESPACE_URL, "https://example.com/python")
    second = uuid.uuid5(uuid.NAMESPACE_URL, "https://example.com/python")
    print(first, first == second)
    print("Hex:", first.hex)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
