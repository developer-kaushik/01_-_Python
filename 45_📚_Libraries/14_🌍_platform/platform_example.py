"""
🐍 Python Platform — Runnable Learning Lab

Run: python -X utf8 platform_example.py
Python: 3.11+

Topics:
01. Operating system information
02. Python implementation information

platform output environment-dependent hai. Capability checks often hard-coded platform name comparisons se better hote hain.
"""

from __future__ import annotations

import platform


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. OPERATING SYSTEM INFORMATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Operating system information')
    print("System:", platform.system())
    print("Release:", platform.release())
    print("Machine:", platform.machine())


# ============================================================
# 02. PYTHON IMPLEMENTATION INFORMATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Python implementation information')
    print("Implementation:", platform.python_implementation())
    print("Version:", platform.python_version())
    print("Compiler:", platform.python_compiler())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
