"""
🐍 Python Dis — Runnable Learning Lab

Run: python -X utf8 dis_example.py
Python: 3.11+

Topics:
01. Disassemble a function
02. Structured instruction inspection

Bytecode CPython implementation detail hai; opcodes aur offsets versions ke beech change ho sakte hain.
"""

from __future__ import annotations

import dis


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. DISASSEMBLE A FUNCTION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Disassemble a function')
    def calculate(value: int) -> int:
        return value * 2 + 1

    dis.dis(calculate)


# ============================================================
# 02. STRUCTURED INSTRUCTION INSPECTION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Structured instruction inspection')
    def add(left: int, right: int) -> int:
        return left + right

    for instruction in dis.get_instructions(add):
        print(instruction.opname, instruction.argrepr)
    print(dis.code_info(add))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
