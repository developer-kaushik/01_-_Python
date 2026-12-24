"""
🐍 Python Hypothesis — Runnable Learning Lab

Run: python -X utf8 hypothesis_example.py
Python: 3.11+

Topics:
01. Property based testing
02. Test arithmetic invariants

Hypothesis generated inputs se invariants exercise karta hai aur failures shrink karta hai. Example database disabled hai taaki files create na hon.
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
# 01. PROPERTY BASED TESTING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Property based testing')
    from hypothesis import given, settings, strategies as st
    @settings(max_examples=30, database=None, derandomize=True)
    @given(st.lists(st.integers()))
    def check_reverse(values):
        assert list(reversed(list(reversed(values)))) == values

    check_reverse()
    print("Reverse property passed")


# ============================================================
# 02. TEST ARITHMETIC INVARIANTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Test arithmetic invariants')
    from hypothesis import given, settings, strategies as st
    @settings(max_examples=30, database=None, derandomize=True)
    @given(st.integers(), st.integers())
    def check_addition(left, right):
        assert left + right == right + left

    check_addition()
    print("Commutativity property passed")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        # Report the actual missing module, including optional dependencies.
        print(f"Missing module: {error.name}")
        print("Install: python -m pip install hypothesis")
        raise SystemExit(1) from error
