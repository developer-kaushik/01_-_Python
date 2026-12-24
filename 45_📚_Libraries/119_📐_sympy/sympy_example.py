"""
🐍 Python Sympy — Runnable Learning Lab

Run: python -X utf8 sympy_example.py
Python: 3.11+

Topics:
01. Symbolic expansion and solving
02. Exact calculus

SymPy symbolic exact expressions manipulate karta hai. Python 1/3 float banata hai; exact rational ke liye Rational use karo.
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
# 01. SYMBOLIC EXPANSION AND SOLVING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Symbolic expansion and solving')
    import sympy as sp
    x = sp.symbols("x")
    print(sp.expand((x + 1) ** 3))
    print(sp.factor(x ** 2 - 1))
    print(sp.solve(sp.Eq(x ** 2, 4), x))


# ============================================================
# 02. EXACT CALCULUS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Exact calculus')
    import sympy as sp
    x = sp.symbols("x")
    print("Derivative:", sp.diff(sp.sin(x) * x, x))
    print("Integral:", sp.integrate(x ** 2, (x, 0, 1)))
    print("Exact fraction:", sp.Rational(1, 3))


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
        print("Install: python -m pip install sympy")
        raise SystemExit(1) from error
