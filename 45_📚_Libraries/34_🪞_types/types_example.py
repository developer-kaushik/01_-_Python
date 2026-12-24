"""
🐍 Python Types — Runnable Learning Lab

Run: python -X utf8 types_example.py
Python: 3.11+

Topics:
01. Namespace and read-only mapping view
02. Dynamic class creation

MappingProxyType source mapping ka live read-only view hai, immutable snapshot nahi. SimpleNamespace lightweight attribute container hai.
"""

from __future__ import annotations

from types import SimpleNamespace, MappingProxyType, new_class


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. NAMESPACE AND READ-ONLY MAPPING VIEW
# ============================================================

def demo_01() -> None:
    section('01 🧪 Namespace and read-only mapping view')
    settings = SimpleNamespace(theme="dark", size=12)
    print(settings.theme, vars(settings))
    source = {"language": "Python"}
    view = MappingProxyType(source)
    source["version"] = 3
    print(dict(view))


# ============================================================
# 02. DYNAMIC CLASS CREATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Dynamic class creation')
    def populate(namespace):
        namespace["language"] = "Python"

    Course = new_class("Course", (), {}, populate)
    print(Course.__name__, Course().language)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
