"""
🐍 Python Collections — Runnable Learning Lab

Run: python -X utf8 collections_example.py
Python: 3.11+

Topics:
01. Counting and grouping
02. Queue and named records

deque dono ends par efficient operations deta hai. defaultdict missing key access par default create karta hai.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque, namedtuple


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. COUNTING AND GROUPING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Counting and grouping')
    print(Counter("banana").most_common(2))
    groups = defaultdict(list)
    for name in ["Asha", "Arun", "Dev"]:
        groups[name[0]].append(name)
    print(dict(groups))


# ============================================================
# 02. QUEUE AND NAMED RECORDS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Queue and named records')
    queue = deque([1, 2], maxlen=3)
    queue.appendleft(0)
    print(queue.pop(), list(queue))
    Point = namedtuple("Point", "x y")
    point = Point(2, 3)
    print(point.x, point._asdict())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
