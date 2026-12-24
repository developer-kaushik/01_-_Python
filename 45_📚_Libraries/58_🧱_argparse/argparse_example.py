"""
🐍 Python Argparse — Runnable Learning Lab

Run: python -X utf8 argparse_example.py
Python: 3.11+

Topics:
01. Parse typed command arguments
02. Flags choices and help

Demo explicit argument lists parse karta hai. Real CLI mein parse_args() sys.argv use karega.
"""

from __future__ import annotations

import argparse


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. PARSE TYPED COMMAND ARGUMENTS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse typed command arguments')
    parser = argparse.ArgumentParser(description="Python greeting lab")
    parser.add_argument("name")
    parser.add_argument("--times", type=int, default=1)
    arguments = parser.parse_args(["Kaushik", "--times", "2"])
    print(" ".join([f"Hello {arguments.name}"] * arguments.times))


# ============================================================
# 02. FLAGS CHOICES AND HELP
# ============================================================

def demo_02() -> None:
    section('02 🧪 Flags choices and help')
    parser = argparse.ArgumentParser(prog="learning-lab")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--mode", choices=["learn", "practice"], default="learn")
    print(parser.parse_args(["--verbose", "--mode", "practice"]))
    print(parser.format_help())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
