"""
🐍 Python Cython — Runnable Learning Lab

Run: python -X utf8 cython_example.py
Python: 3.11+

Topics:
01. Pure Python mode with typed values
02. Annotation does not mean compilation

Cython pure-Python syntax interpreted mode mein run hoti hai; speedups ke liye extension compile karna zaroori hai. C integer overflow semantics Python ints se differ kar sakti hain.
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
# 01. PURE PYTHON MODE WITH TYPED VALUES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Pure Python mode with typed values')
    import cython
    @cython.ccall
    def triangular(number: cython.int) -> cython.int:
        total: cython.int = 0
        index: cython.int
        for index in range(number + 1):
            total += index
        return total

    print(triangular(10))
    print("Compiled extension:", cython.compiled)


# ============================================================
# 02. ANNOTATION DOES NOT MEAN COMPILATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Annotation does not mean compilation')
    import cython
    value: cython.double = 3.5
    print(value * 2)
    print("Running as normal Python:", not cython.compiled)
    print("Compilation is a separate build step and needs a C toolchain.")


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
        print("Install: python -m pip install cython")
        raise SystemExit(1) from error
