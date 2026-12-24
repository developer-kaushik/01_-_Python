"""
🐍 Python Ast — Runnable Learning Lab

Run: python -X utf8 ast_example.py
Python: 3.11+

Topics:
01. Parse and inspect syntax
02. Literal-only data parsing

literal_eval arbitrary code calls evaluate nahi karta; phir bhi huge/deep hostile inputs resource exhaustion create kar sakte hain.
"""

from __future__ import annotations

import ast


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. PARSE AND INSPECT SYNTAX
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse and inspect syntax')
    tree = ast.parse("result = 2 + 3 * 4")
    print(ast.dump(tree, indent=2))
    print([type(node).__name__ for node in ast.walk(tree)])


# ============================================================
# 02. LITERAL-ONLY DATA PARSING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Literal-only data parsing')
    print(ast.literal_eval("{'values': [1, 2], 'active': True}"))
    try:
        ast.literal_eval("sum([1, 2])")
    except ValueError as error:
        print("Function calls rejected:", type(error).__name__)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
