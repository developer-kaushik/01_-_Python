"""
🐍 Python Object References — Runnable Learning Lab

Run: python -X utf8 object_references.py
Python: 3.11+

Topics:
01. Aliasing and shallow copies
02. Weak references do not keep objects alive

Assignment object copy nahi karta. Shallow copy nested references share karta hai; weak references ownership nahi rakhte.
"""

from __future__ import annotations

import copy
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
# 01. ALIASING AND SHALLOW COPIES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Aliasing and shallow copies')
    original = [[1, 2], [3]]
    alias = original
    shallow = copy.copy(original)
    deep = copy.deepcopy(original)
    original[0].append(99)
    print("Alias:", alias)
    print("Shallow:", shallow)
    print("Deep:", deep)


# ============================================================
# 02. WEAK REFERENCES DO NOT KEEP OBJECTS ALIVE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Weak references do not keep objects alive')
    class Node:
        pass

    node = Node()
    reference = weakref.ref(node)
    print(reference() is node)
    del node
    gc.collect()
    print("Collected:", reference() is None)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
