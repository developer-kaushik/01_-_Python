"""
🐍 Python Pkgutil — Runnable Learning Lab

Run: python -X utf8 pkgutil_example.py
Python: 3.11+

Topics:
01. Discover package children
02. Load a packaged resource

iter_modules direct child modules discover karta hai. Resource loader support package/backend par depend karta hai.
"""

from __future__ import annotations

import pkgutil
import importlib


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. DISCOVER PACKAGE CHILDREN
# ============================================================

def demo_01() -> None:
    section('01 🧪 Discover package children')
    package = importlib.import_module("email")
    modules = sorted(info.name for info in pkgutil.iter_modules(package.__path__))
    print(modules[:10])
    print("Submodule count:", len(modules))


# ============================================================
# 02. LOAD A PACKAGED RESOURCE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Load a packaged resource')
    data = pkgutil.get_data("email", "__init__.py")
    print("Resource bytes:", len(data) if data is not None else "unavailable")
    print("For new resource code, also explore importlib.resources.")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
