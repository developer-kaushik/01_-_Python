"""
🐍 Python Self — Runnable Learning Lab

Run: python -X utf8 self.py
Python: 3.11+

Topics:
01. Explicit instance parameter
02. Method returns same instance

self keyword nahi, conventional parameter name hai. Instance state ke liye self.attribute use hota hai.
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
# 01. EXPLICIT INSTANCE PARAMETER
# ============================================================

def demo_01() -> None:
    section('01 🧪 Explicit instance parameter')
    class Box:
        def __init__(self, value: int):
            self.value = value

        def reveal(self) -> int:
            return self.value

    box = Box(42)
    print(box.reveal())
    print(Box.reveal(box))


# ============================================================
# 02. METHOD RETURNS SAME INSTANCE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Method returns same instance')
    class Builder:
        def __init__(self):
            self.parts: list[str] = []

        def add(self, part: str):
            self.parts.append(part)
            return self

    builder = Builder()
    result = builder.add("A").add("B")
    print(result is builder, builder.parts)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
