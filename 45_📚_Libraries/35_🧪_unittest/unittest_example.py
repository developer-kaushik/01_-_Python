"""
🐍 Python Unittest — Runnable Learning Lab

Run: python -X utf8 unittest_example.py
Python: 3.11+

Topics:
01. A meaningful unit test case
02. Subtests for multiple inputs

Tests public behavior aur edge cases validate karte hain. assertRaises expected exceptions check karta hai.
"""

from __future__ import annotations

import unittest
import io


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. A MEANINGFUL UNIT TEST CASE
# ============================================================

def average(values: list[float]) -> float:
    if not values:
        raise ValueError("empty data")
    return sum(values) / len(values)

class AverageTests(unittest.TestCase):
    def test_result(self):
        self.assertEqual(average([2, 4]), 3)

    def test_empty_data(self):
        with self.assertRaises(ValueError):
            average([])


def demo_01() -> None:
    section('01 🧪 A meaningful unit test case')
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(AverageTests)
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
    print(stream.getvalue())
    assert result.wasSuccessful()


# ============================================================
# 02. SUBTESTS FOR MULTIPLE INPUTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Subtests for multiple inputs')
    case = unittest.TestCase()
    for values, expected in [([1], 1), ([-2, 2], 0)]:
        with case.subTest(values=values):
            case.assertEqual(average(values), expected)
    print("Subtest cases passed")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
