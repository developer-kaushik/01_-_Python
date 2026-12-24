"""
🐍 Python Subprocess — Runnable Learning Lab

Run: python -X utf8 subprocess_example.py
Python: 3.11+

Topics:
01. Run the current interpreter
02. Handle failed child commands

Argument list shell quoting issues avoid karta hai. check=True failed commands raise karta hai; timeout child waiting bound karta hai.
"""

from __future__ import annotations

import subprocess
import sys


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. RUN THE CURRENT INTERPRETER
# ============================================================

def demo_01() -> None:
    section('01 🧪 Run the current interpreter')
    result = subprocess.run([sys.executable, "-c", "print(6 * 7)"], capture_output=True, text=True, check=True, timeout=5)
    print("stdout:", result.stdout.strip())
    print("Return code:", result.returncode)


# ============================================================
# 02. HANDLE FAILED CHILD COMMANDS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Handle failed child commands')
    try:
        subprocess.run([sys.executable, "-c", "raise SystemExit(2)"], check=True, capture_output=True, timeout=5)
    except subprocess.CalledProcessError as error:
        print("Child failed:", error.returncode)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
