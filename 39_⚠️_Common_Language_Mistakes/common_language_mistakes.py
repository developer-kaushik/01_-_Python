"""
🐍 Python Common Language Mistakes — Runnable Learning Lab

Run: python -X utf8 common_language_mistakes.py
Python: 3.11+

Topics:
01. Mutable defaults and None sentinel
02. Late-binding closures
03. Nested aliasing
04. Floating point and iteration mutation

Default arguments definition time par evaluate hote hain. Closures names capture karte hain. Container multiplication nested objects copy nahi karta.
"""

from __future__ import annotations

import copy
import math


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. MUTABLE DEFAULTS AND NONE SENTINEL
# ============================================================

def demo_01() -> None:
    section('01 🧪 Mutable defaults and None sentinel')
    def append_value(value: int, items: list[int] | None = None) -> list[int]:
        result = [] if items is None else items
        result.append(value)
        return result

    print(append_value(1), append_value(2))


# ============================================================
# 02. LATE-BINDING CLOSURES
# ============================================================

def demo_02() -> None:
    section('02 🧪 Late-binding closures')
    late = [lambda: index for index in range(3)]
    fixed = [lambda index=index: index for index in range(3)]
    print("Late binding:", [function() for function in late])
    print("Captured defaults:", [function() for function in fixed])


# ============================================================
# 03. NESTED ALIASING
# ============================================================

def demo_03() -> None:
    section('03 🧪 Nested aliasing')
    shared = [[0] * 2] * 3
    independent = [[0] * 2 for _ in range(3)]
    shared[0][0] = 1
    independent[0][0] = 1
    print("Shared:", shared)
    print("Independent:", independent)
    print("Deep copy:", copy.deepcopy(independent))


# ============================================================
# 04. FLOATING POINT AND ITERATION MUTATION
# ============================================================

def demo_04() -> None:
    section('04 🧪 Floating point and iteration mutation')
    print("Exact:", 0.1 + 0.2 == 0.3)
    print("Close:", math.isclose(0.1 + 0.2, 0.3))
    values = [1, 2, 3, 4]
    values = [value for value in values if value % 2]
    print("Filtered without in-place iteration mutation:", values)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()
    demo_03()
    demo_04()


if __name__ == "__main__":
    main()
