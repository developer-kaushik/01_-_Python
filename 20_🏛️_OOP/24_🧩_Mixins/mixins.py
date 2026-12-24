"""
🐍 Python Mixins — Runnable Learning Lab

Run: python -X utf8 mixins.py
Python: 3.11+

Topics:
01. Reusable focused behavior
02. Combine independent mixins

Mixin narrow reusable behavior provide karta hai. Required attributes document karo aur complex initializer dependencies avoid karo.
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
# 01. REUSABLE FOCUSED BEHAVIOR
# ============================================================

def demo_01() -> None:
    section('01 🧪 Reusable focused behavior')
    class DictMixin:
        def to_dict(self) -> dict[str, object]:
            return dict(vars(self))

    class User(DictMixin):
        def __init__(self, name: str):
            self.name = name

    print(User("Kaushik").to_dict())


# ============================================================
# 02. COMBINE INDEPENDENT MIXINS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Combine independent mixins')
    class LabelMixin:
        def label(self) -> str:
            return type(self).__name__

    class ReprMixin:
        def __repr__(self) -> str:
            return f"{type(self).__name__}({vars(self)!r})"

    class Record(LabelMixin, ReprMixin):
        def __init__(self):
            self.id = 1

    record = Record()
    print(record.label(), repr(record))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
