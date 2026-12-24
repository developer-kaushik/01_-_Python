"""
🐍 Python Gc — Runnable Learning Lab

Run: python -X utf8 gc_example.py
Python: 3.11+

Topics:
01. Collector state
02. Collect an unreachable cycle

gc cyclic garbage handle karta hai. Collection timing implementation-dependent hai; resources ke liye explicit close/with use karo.
"""

from __future__ import annotations

import gc
import weakref


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. COLLECTOR STATE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Collector state')
    print("Enabled:", gc.isenabled())
    print("Thresholds:", gc.get_threshold())
    print("Tracked list:", gc.is_tracked([]))


# ============================================================
# 02. COLLECT AN UNREACHABLE CYCLE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Collect an unreachable cycle')
    class Node:
        pass

    node = Node()
    node.link = node
    reference = weakref.ref(node)
    del node
    gc.collect()
    print("Cycle collected:", reference() is None)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
