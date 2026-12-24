"""
🐍 Python Protocols — Runnable Learning Lab

Run: python -X utf8 protocols.py
Python: 3.11+

Topics:
01. Structural typing
02. Runtime checks are shallow

Protocol structural typing deta hai; explicit inheritance required nahi. runtime_checkable full signature validation nahi karta.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. STRUCTURAL TYPING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Structural typing')
    @runtime_checkable
    class Renderable(Protocol):
        def render(self) -> str: ...

    class Card:
        def render(self) -> str:
            return "Python Card"

    def display(value: Renderable) -> str:
        return value.render()

    print(display(Card()))
    print(isinstance(Card(), Renderable))


# ============================================================
# 02. RUNTIME CHECKS ARE SHALLOW
# ============================================================

def demo_02() -> None:
    section('02 🧪 Runtime checks are shallow')
    @runtime_checkable
    class Renderable(Protocol):
        def render(self) -> str: ...

    class WrongSignature:
        def render(self, required_argument: str) -> str:
            return required_argument

    # Runtime protocols check attribute presence, not full call signatures.
    print(isinstance(WrongSignature(), Renderable))
    print("Use a static type checker to validate parameter and return types.")


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
