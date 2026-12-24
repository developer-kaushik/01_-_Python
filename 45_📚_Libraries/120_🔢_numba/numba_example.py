"""
🐍 Python Numba — Runnable Learning Lab

Run: python -X utf8 numba_example.py
Python: 3.11+

Topics:
01. JIT compile a numeric loop
02. Compare against NumPy

First call compile overhead include karta hai. Warm-up ke baad benchmark karo; Numba supported numeric types/subset par strongest hai. cache disabled hai.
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
# 01. JIT COMPILE A NUMERIC LOOP
# ============================================================

def demo_01() -> None:
    section('01 🧪 JIT compile a numeric loop')
    import numpy as np
    from numba import njit
    @njit
    def sum_squares(values):
        total = 0.0
        for value in values:
            total += value * value
        return total

    values = np.arange(5, dtype=np.float64)
    print(sum_squares(values))
    print("Compiled signatures:", sum_squares.signatures)


# ============================================================
# 02. COMPARE AGAINST NUMPY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Compare against NumPy')
    import numpy as np
    from numba import njit
    @njit
    def total(values):
        return values.sum()

    values = np.arange(10, dtype=np.int64)
    assert total(values) == np.sum(values)
    print("Equivalent result:", total(values))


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
        print("Install: python -m pip install numba numpy")
        raise SystemExit(1) from error
