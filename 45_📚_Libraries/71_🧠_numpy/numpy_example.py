"""
🐍 Python Numpy — Runnable Learning Lab

Run: python -X utf8 numpy_example.py
Python: 3.11+

Topics:
01. Arrays vectorization and broadcasting
02. Aggregation indexing and reproducible randomness

NumPy operations element-wise vectorized hote hain. Slices often views hain; independent data ke liye copy() use karo.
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
# 01. ARRAYS VECTORIZATION AND BROADCASTING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Arrays vectorization and broadcasting')
    import numpy as np
    values = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.float64)
    print("Shape:", values.shape, "Dtype:", values.dtype)
    print(values * 2)
    print(values + np.array([10, 20, 30]))


# ============================================================
# 02. AGGREGATION INDEXING AND REPRODUCIBLE RANDOMNESS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Aggregation indexing and reproducible randomness')
    import numpy as np
    values = np.arange(1, 7).reshape(2, 3)
    print("Column means:", values.mean(axis=0))
    print("Even values:", values[values % 2 == 0])
    rng = np.random.default_rng(42)
    print(rng.integers(0, 10, size=5))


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
        print("Install: python -m pip install numpy")
        raise SystemExit(1) from error
