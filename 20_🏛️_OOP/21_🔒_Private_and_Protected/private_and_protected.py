"""
🐍 Python Private And Protected — Runnable Learning Lab

Run: python -X utf8 private_and_protected.py
Python: 3.11+

Topics:
01. Conventions and name mangling
02. Avoid subclass name collisions

_name internal-use convention hai. __name name mangling trigger karta hai; encryption ya access security nahi.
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
# 01. CONVENTIONS AND NAME MANGLING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Conventions and name mangling')
    class Vault:
        def __init__(self):
            self.public = "visible"
            self._protected = "internal convention"
            self.__private = "mangled name"

        def reveal(self) -> str:
            return self.__private

    vault = Vault()
    print(vault.public, vault._protected)
    print(vault.reveal())
    print(vars(vault))


# ============================================================
# 02. AVOID SUBCLASS NAME COLLISIONS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Avoid subclass name collisions')
    class Parent:
        def __init__(self):
            self.__value = "parent"

    class Child(Parent):
        def __init__(self):
            super().__init__()
            self.__value = "child"

    print(vars(Child()))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
