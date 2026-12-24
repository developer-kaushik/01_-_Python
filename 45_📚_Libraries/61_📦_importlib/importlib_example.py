"""
🐍 Python Importlib — Runnable Learning Lab

Run: python -X utf8 importlib_example.py
Python: 3.11+

Topics:
01. Import a module by name
02. Discover optional modules

Dynamic imports module top-level code execute karte hain. find_spec availability probe hai; arbitrary untrusted names import mat karo.
"""

from __future__ import annotations

import importlib
import importlib.util


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. IMPORT A MODULE BY NAME
# ============================================================

def demo_01() -> None:
    section('01 🧪 Import a module by name')
    module = importlib.import_module("math")
    print(module.sqrt(81))
    print(module.__name__)


# ============================================================
# 02. DISCOVER OPTIONAL MODULES
# ============================================================

def demo_02() -> None:
    section('02 🧪 Discover optional modules')
    for name in ["json", "decimal", "definitely_missing_python_lab_module"]:
        spec = importlib.util.find_spec(name)
        print(name, "available" if spec is not None else "missing")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
