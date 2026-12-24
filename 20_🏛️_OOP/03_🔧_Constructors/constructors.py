"""
🐍 Python Constructors — Runnable Learning Lab

Run: python -X utf8 constructors.py
Python: 3.11+

Topics:
01. Initialization and default arguments
02. Allocation before initialization

`__new__` instance create karta hai; `__init__` initialize karta hai aur None return karta hai.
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
# 01. INITIALIZATION AND DEFAULT ARGUMENTS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Initialization and default arguments')
    class Account:
        def __init__(self, owner: str, balance: int = 0):
            if balance < 0:
                raise ValueError("balance cannot be negative")
            self.owner = owner
            self.balance = balance

    print(vars(Account("Kaushik", 100)))
    try:
        Account("Demo", -1)
    except ValueError as error:
        print("Validation:", error)


# ============================================================
# 02. ALLOCATION BEFORE INITIALIZATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Allocation before initialization')
    class Traced:
        def __new__(cls):
            print("__new__: allocate instance")
            return super().__new__(cls)

        def __init__(self):
            print("__init__: initialize instance")

    print(type(Traced()).__name__)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
