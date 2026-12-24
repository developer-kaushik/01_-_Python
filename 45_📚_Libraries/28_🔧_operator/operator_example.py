"""
🐍 Python Operator — Runnable Learning Lab

Run: python -X utf8 operator_example.py
Python: 3.11+

Topics:
01. Sort structured records
02. Attribute and method accessors

operator helpers common lambda patterns ko reusable callables mein express karte hain.
"""

from __future__ import annotations

from operator import itemgetter, attrgetter, methodcaller
from types import SimpleNamespace


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. SORT STRUCTURED RECORDS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Sort structured records')
    rows = [{"name": "Asha", "score": 90}, {"name": "Dev", "score": 80}]
    print(sorted(rows, key=itemgetter("score"), reverse=True))
    print(list(map(itemgetter("name"), rows)))


# ============================================================
# 02. ATTRIBUTE AND METHOD ACCESSORS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Attribute and method accessors')
    people = [SimpleNamespace(name="Dev"), SimpleNamespace(name="Asha")]
    print([person.name for person in sorted(people, key=attrgetter("name"))])
    print(methodcaller("replace", " ", "_")("Python notes"))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
