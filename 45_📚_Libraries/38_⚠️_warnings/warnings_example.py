"""
🐍 Python Warnings — Runnable Learning Lab

Run: python -X utf8 warnings_example.py
Python: 3.11+

Topics:
01. Capture emitted warnings
02. Turn a warning into an exception

Warnings recoverable concerns signal karte hain. catch_warnings local filters restore karta hai.
"""

from __future__ import annotations

import warnings


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. CAPTURE EMITTED WARNINGS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Capture emitted warnings')
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        warnings.warn("Old API is deprecated", DeprecationWarning, stacklevel=1)
        print(str(captured[0].message), captured[0].category.__name__)


# ============================================================
# 02. TURN A WARNING INTO AN EXCEPTION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Turn a warning into an exception')
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", UserWarning)
            warnings.warn("Check input", UserWarning)
    except UserWarning as error:
        print("Raised:", error)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
