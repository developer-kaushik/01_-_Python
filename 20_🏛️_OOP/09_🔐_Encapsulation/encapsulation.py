"""
🐍 Python Encapsulation — Runnable Learning Lab

Run: python -X utf8 encapsulation.py
Python: 3.11+

Topics:
01. Controlled balance updates
02. Read-only public property

Encapsulation public methods ke through invariants maintain karta hai. Underscore convention security boundary nahi hai.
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
# 01. CONTROLLED BALANCE UPDATES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Controlled balance updates')
    class Wallet:
        def __init__(self):
            self._balance = 0

        @property
        def balance(self) -> int:
            return self._balance

        def deposit(self, amount: int) -> None:
            if amount <= 0:
                raise ValueError("amount must be positive")
            self._balance += amount

    wallet = Wallet()
    wallet.deposit(100)
    print("Balance:", wallet.balance)


# ============================================================
# 02. READ-ONLY PUBLIC PROPERTY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Read-only public property')
    class Label:
        @property
        def text(self) -> str:
            return "Python"

    label = Label()
    try:
        label.text = "Changed"
    except AttributeError as error:
        print("Read-only:", error)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
