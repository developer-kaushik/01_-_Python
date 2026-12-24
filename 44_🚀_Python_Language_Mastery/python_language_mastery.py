"""
🐍 Python Python Language Mastery — Runnable Learning Lab

Run: python -X utf8 python_language_mastery.py
Python: 3.11+

Topics:
01. Typed domain model and validation
02. Dependency injection through a protocol
03. Portable serialization and failure cases

Mini-project mein dataclasses, Decimal, protocols, validation, dependency injection aur JSON combine hote hain. Decimal strings precision preserve karti hain; rounding policy domain ke according decide karo.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Protocol
import json


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. TYPED DOMAIN MODEL AND VALIDATION
# ============================================================

@dataclass(frozen=True)
class Item:
    name: str
    price: Decimal
    quantity: int

    def __post_init__(self):
        if not self.name.strip() or not self.price.is_finite() or self.price < 0 or self.quantity < 1:
            raise ValueError("invalid item")

    @property
    def total(self) -> Decimal:
        return self.price * self.quantity


def demo_01() -> None:
    section('01 🧪 Typed domain model and validation')
    item = Item("Python book", Decimal("499.50"), 2)
    print(item, item.total)


# ============================================================
# 02. DEPENDENCY INJECTION THROUGH A PROTOCOL
# ============================================================

class Discount(Protocol):
    def apply(self, total: Decimal) -> Decimal: ...

class PercentageDiscount:
    def __init__(self, rate: Decimal):
        if not rate.is_finite() or not Decimal(0) <= rate <= Decimal(1):
            raise ValueError("rate must be between zero and one")
        self.rate = rate

    def apply(self, total: Decimal) -> Decimal:
        return (total * (1 - self.rate)).quantize(Decimal("0.01"))

def checkout(items: list[Item], discount: Discount) -> Decimal:
    subtotal = sum((item.total for item in items), Decimal(0))
    return discount.apply(subtotal)


def demo_02() -> None:
    section('02 🧪 Dependency injection through a protocol')
    items = [Item("Book", Decimal("100.00"), 2)]
    total = checkout(items, PercentageDiscount(Decimal("0.10")))
    print(total)
    assert total == Decimal("180.00")


# ============================================================
# 03. PORTABLE SERIALIZATION AND FAILURE CASES
# ============================================================

def demo_03() -> None:
    section('03 🧪 Portable serialization and failure cases')
    item = Item("Notebook", Decimal("45.00"), 3)
    payload = json.dumps({"name": item.name, "price": str(item.price), "quantity": item.quantity})
    data = json.loads(payload)
    restored = Item(data["name"], Decimal(data["price"]), data["quantity"])
    assert restored == item
    print(payload)
    try:
        Item("", Decimal("5"), 1)
    except ValueError as error:
        print("Validation:", error)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()
    demo_03()


if __name__ == "__main__":
    main()
