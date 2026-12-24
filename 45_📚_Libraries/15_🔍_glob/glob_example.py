"""
🐍 Python Glob — Runnable Learning Lab

Run: python -X utf8 glob_example.py
Python: 3.11+

Topics:
01. Match filename patterns
02. Recursive matching

glob shell-style filename patterns match karta hai, regex nahi. Results ka filesystem order guaranteed nahi; reproducibility ke liye sort karo.
"""

from __future__ import annotations

import glob
from pathlib import Path
from tempfile import TemporaryDirectory


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. MATCH FILENAME PATTERNS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Match filename patterns')
    with TemporaryDirectory() as directory:
        root = Path(directory)
        for name in ["a.py", "b.py", "notes.txt"]:
            (root / name).write_text("demo", encoding="utf-8")
        print(sorted(glob.glob("*.py", root_dir=root)))


# ============================================================
# 02. RECURSIVE MATCHING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Recursive matching')
    with TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "nested").mkdir()
        (root / "nested" / "demo.txt").write_text("hello", encoding="utf-8")
        print(list(glob.iglob("**/*.txt", root_dir=root, recursive=True)))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
