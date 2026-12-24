"""
🐍 Python Python Runtime — Runnable Learning Lab

Run: python -X utf8 python_runtime.py
Python: 3.11+

Topics:
01. Runtime identity
02. Environment and module discovery
03. Capabilities and runtime limits
04. Portable behavior versus implementation detail

Runtime implementation, version aur environment alag concepts hain. CPython-specific sizes ko language guarantee mat samjho.
"""

from __future__ import annotations

import platform
import sys
import sysconfig
import importlib.util


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. RUNTIME IDENTITY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Runtime identity')
    print("Implementation:", platform.python_implementation())
    print("Version:", sys.version)
    print("Executable:", sys.executable)
    print("Platform:", sys.platform)


# ============================================================
# 02. ENVIRONMENT AND MODULE DISCOVERY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Environment and module discovery')
    print("Virtual environment:", sys.prefix != sys.base_prefix)
    print("Standard library:", sysconfig.get_path("stdlib"))
    spec = importlib.util.find_spec("json")
    print("json origin:", spec.origin if spec else "not found")


# ============================================================
# 03. CAPABILITIES AND RUNTIME LIMITS
# ============================================================

def demo_03() -> None:
    section('03 🧪 Capabilities and runtime limits')
    print("Recursion limit:", sys.getrecursionlimit())
    print("Integer digit bits:", sys.int_info.bits_per_digit)
    print("Float precision:", sys.float_info.dig)
    print("Byte order:", sys.byteorder)


# ============================================================
# 04. PORTABLE BEHAVIOR VERSUS IMPLEMENTATION DETAIL
# ============================================================

def demo_04() -> None:
    section('04 🧪 Portable behavior versus implementation detail')
    values = [1, 2, 3]
    print("Object type:", type(values).__name__)
    print("Shallow size:", sys.getsizeof(values))
    print("Sizes and bytecode can differ across Python implementations.")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()
    demo_03()
    demo_04()


if __name__ == "__main__":
    main()
