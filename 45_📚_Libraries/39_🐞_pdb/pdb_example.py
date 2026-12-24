"""
🐍 Python Pdb — Runnable Learning Lab

Run: python -X utf8 pdb_example.py
Python: 3.11+

Topics:
01. Noninteractive debugger commands
02. Interactive command cheat sheet

pdb interactive debugger hai. Default demonstration scripted continue use karta hai taaki terminal prompt par hang na ho.
"""

from __future__ import annotations

import pdb
import io


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. NONINTERACTIVE DEBUGGER COMMANDS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Noninteractive debugger commands')
    def add(left: int, right: int) -> int:
        return left + right

    output = io.StringIO()
    debugger = pdb.Pdb(stdin=io.StringIO("continue\n"), stdout=output, readrc=False)
    debugger.cmdqueue = ["continue"]
    result = debugger.runcall(add, 20, 22)
    print("Result:", result)
    print("Debugger entered:", bool(output.getvalue()))


# ============================================================
# 02. INTERACTIVE COMMAND CHEAT SHEET
# ============================================================

def demo_02() -> None:
    section('02 🧪 Interactive command cheat sheet')
    commands = {"n": "next line", "s": "step into", "c": "continue", "p expression": "inspect", "where": "stack", "q": "quit"}
    for command, meaning in commands.items():
        print(command, "->", meaning)
    print("For an interactive session: python -m pdb <script.py>")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
