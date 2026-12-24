"""
🐍 Python Sys — Runnable Learning Lab

Run: python -X utf8 sys_example.py
Python: 3.11+

Topics:
01. Interpreter and arguments
02. Runtime streams and limits

sys interpreter state expose karta hai. getsizeof shallow allocation measure karta hai; nested objects include nahi hote.
"""

from __future__ import annotations

import sys


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. INTERPRETER AND ARGUMENTS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Interpreter and arguments')
    print("Executable:", sys.executable)
    print("Version:", sys.version_info[:3])
    print("Arguments:", sys.argv)
    print("Virtual environment:", sys.prefix != sys.base_prefix)


# ============================================================
# 02. RUNTIME STREAMS AND LIMITS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Runtime streams and limits')
    print("stdout encoding:", sys.stdout.encoding)
    print("Recursion limit:", sys.getrecursionlimit())
    print("List shallow bytes:", sys.getsizeof([1, 2, 3]))
    print("Import search entries:", len(sys.path))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
