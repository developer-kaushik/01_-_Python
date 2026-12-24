"""
🐍 Python Scikit Learn — Runnable Learning Lab

Run: python -X utf8 scikit_learn_example.py
Python: 3.11+

Topics:
01. Fit a small regression model
02. Pipeline with train test separation

Pipeline preprocessing ko training split par fit karke leakage avoid karta hai. Iris dataset locally bundled hai.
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
# 01. FIT A SMALL REGRESSION MODEL
# ============================================================

def demo_01() -> None:
    section('01 🧪 Fit a small regression model')
    import numpy as np
    from sklearn.linear_model import LinearRegression
    features = np.array([[1], [2], [3], [4]])
    targets = np.array([3, 5, 7, 9])
    model = LinearRegression().fit(features, targets)
    print("Prediction:", model.predict([[5]]))
    print("Coefficient:", model.coef_, "Intercept:", model.intercept_)


# ============================================================
# 02. PIPELINE WITH TRAIN TEST SEPARATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Pipeline with train test separation')
    from sklearn.datasets import load_iris
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LogisticRegression
    features, targets = load_iris(return_X_y=True)
    train_x, test_x, train_y, test_y = train_test_split(features, targets, random_state=42, stratify=targets)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=300))
    model.fit(train_x, train_y)
    print("Held-out accuracy:", model.score(test_x, test_y))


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
        print("Install: python -m pip install scikit-learn")
        raise SystemExit(1) from error
