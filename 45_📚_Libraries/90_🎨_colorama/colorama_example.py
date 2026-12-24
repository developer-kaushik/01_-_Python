"""
🐍 Python Colorama — Runnable Learning Lab

Run: python -X utf8 colorama_example.py
Python: 3.11+

Topics:
01. Portable terminal color setup
02. Inspect escape sequences

Colorama Windows console ANSI compatibility improve karta hai. Styles reset karo taaki subsequent terminal output affected na ho.
"""

from __future__ import annotations


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. PORTABLE TERMINAL COLOR SETUP
# ============================================================

def demo_01() -> None:
    section('01 🧪 Portable terminal color setup')
    from colorama import just_fix_windows_console, Fore, Style
    just_fix_windows_console()
    print(Fore.GREEN + "Success: Python example" + Style.RESET_ALL)
    print(Fore.YELLOW + "Practice the next topic" + Style.RESET_ALL)


# ============================================================
# 02. INSPECT ESCAPE SEQUENCES
# ============================================================

def demo_02() -> None:
    section('02 🧪 Inspect escape sequences')
    from colorama import Fore, Back, Style
    print("Green prefix:", repr(Fore.GREEN))
    print("Blue background:", repr(Back.BLUE))
    print("Reset:", repr(Style.RESET_ALL))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        # Report the actual missing module, including optional dependencies.
        print(f"Missing module: {error.name}")
        print("Install: python -m pip install colorama")
        raise SystemExit(1) from error
