"""
🐍 Python Output Prediction — Runnable Learning Lab

Run: python -X utf8 output_prediction.py
Python: 3.11+

Topics:
01. Predict shared references
02. Predict boolean operands
03. Predict closure output
04. Predict finally behavior

Run karne se pehle section body padho aur prediction likho. Assertions expected behavior verify karte hain; finally pending return ke pehle execute hota hai.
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
# 01. PREDICT SHARED REFERENCES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Predict shared references')
    left = [1, 2]
    right = left
    right.append(3)
    predicted = [1, 2, 3]
    print("Prediction:", predicted, "Actual:", left)
    assert left == predicted


# ============================================================
# 02. PREDICT BOOLEAN OPERANDS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Predict boolean operands')
    result = "" or "Python" and "done"
    print("Prediction: done | Actual:", result)
    assert result == "done"


# ============================================================
# 03. PREDICT CLOSURE OUTPUT
# ============================================================

def demo_03() -> None:
    section('03 🧪 Predict closure output')
    functions = [lambda value=value: value ** 2 for value in range(3)]
    result = [function() for function in functions]
    print("Prediction: [0, 1, 4] | Actual:", result)
    assert result == [0, 1, 4]


# ============================================================
# 04. PREDICT FINALLY BEHAVIOR
# ============================================================

def demo_04() -> None:
    section('04 🧪 Predict finally behavior')
    events: list[str] = []
    def work() -> int:
        try:
            events.append("try")
            return 42
        finally:
            events.append("finally")

    answer = work()
    print("Prediction: 42, ['try', 'finally'] | Actual:", answer, events)
    assert (answer, events) == (42, ["try", "finally"])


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
