"""
🐍 Python Language Experiments — Runnable Learning Lab

Run: python -X utf8 language_experiments.py
Python: 3.11+

Topics:
01. Evaluation order experiment
02. Short circuit experiment
03. Generator consumption experiment
04. Augmented assignment experiment

Experiments mein one variable at a time change karo. Runtime output observations ko universal implementation guarantees se separate rakho.
"""

from __future__ import annotations

from copy import copy


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. EVALUATION ORDER EXPERIMENT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Evaluation order experiment')
    events: list[str] = []
    def mark(label: str, value: int) -> int:
        events.append(label)
        return value

    result = mark("left", 2) + mark("right", 3)
    print(result, events)


# ============================================================
# 02. SHORT CIRCUIT EXPERIMENT
# ============================================================

def demo_02() -> None:
    section('02 🧪 Short circuit experiment')
    def traced() -> bool:
        print("traced() called")
        return True

    print(False and traced())
    print(True or traced())
    print(True and traced())


# ============================================================
# 03. GENERATOR CONSUMPTION EXPERIMENT
# ============================================================

def demo_03() -> None:
    section('03 🧪 Generator consumption experiment')
    values = (number * 2 for number in range(3))
    print("First:", list(values))
    print("Second:", list(values))


# ============================================================
# 04. AUGMENTED ASSIGNMENT EXPERIMENT
# ============================================================

def demo_04() -> None:
    section('04 🧪 Augmented assignment experiment')
    original = [1]
    alias = original
    original += [2]
    print("After +=:", original is alias, alias)
    original = original + [3]
    print("After +:", original is alias, original, alias)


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
