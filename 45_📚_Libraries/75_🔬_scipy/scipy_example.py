"""
🐍 Python Scipy — Runnable Learning Lab

Run: python -X utf8 scipy_example.py
Python: 3.11+

Topics:
01. Optimization and numerical integration
02. Statistical distributions

Numerical methods approximate answers dete hain; convergence status aur error estimate inspect karo.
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
# 01. OPTIMIZATION AND NUMERICAL INTEGRATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Optimization and numerical integration')
    from scipy.optimize import minimize_scalar
    from scipy.integrate import quad
    result = minimize_scalar(lambda value: (value - 3) ** 2)
    print("Minimum:", round(result.x, 5), "Success:", result.success)
    integral, error = quad(lambda value: value ** 2, 0, 1)
    print("Integral:", integral, "Error estimate:", error)


# ============================================================
# 02. STATISTICAL DISTRIBUTIONS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Statistical distributions')
    from scipy import stats
    print("Standard normal CDF at zero:", stats.norm.cdf(0))
    print("95% normal quantile:", stats.norm.ppf(0.975))
    print("Description:", stats.describe([1, 2, 3, 4, 5]))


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
        print("Install: python -m pip install scipy")
        raise SystemExit(1) from error
