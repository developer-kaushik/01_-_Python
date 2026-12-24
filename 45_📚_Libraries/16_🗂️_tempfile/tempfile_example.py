"""
🐍 Python Tempfile — Runnable Learning Lab

Run: python -X utf8 tempfile_example.py
Python: 3.11+

Topics:
01. Temporary directory lifecycle
02. Temporary file in a context manager

Context managers cleanup handle karte hain. Windows par open named temporary file ko doosri process se reopen karne ke restrictions ho sakte hain.
"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory, TemporaryFile


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. TEMPORARY DIRECTORY LIFECYCLE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Temporary directory lifecycle')
    with TemporaryDirectory() as directory:
        file = Path(directory) / "notes.txt"
        file.write_text("temporary", encoding="utf-8")
        print(file.read_text(encoding="utf-8"))
    print("Cleaned:", not Path(directory).exists())


# ============================================================
# 02. TEMPORARY FILE IN A CONTEXT MANAGER
# ============================================================

def demo_02() -> None:
    section('02 🧪 Temporary file in a context manager')
    with TemporaryFile(mode="w+t", encoding="utf-8") as file:
        file.write("Python temporary stream")
        file.seek(0)
        print(file.read())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
