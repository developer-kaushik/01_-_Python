"""
🐍 Python Inspect — Runnable Learning Lab

Run: python -X utf8 inspect_example.py
Python: 3.11+

Topics:
01. Signature and argument binding
02. Inspect generator state

inspect introspection deta hai. Source availability execution environment par depend karti hai; signatures runtime types enforce nahi karti.
"""

from __future__ import annotations

import inspect


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. SIGNATURE AND ARGUMENT BINDING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Signature and argument binding')
    def greet(name: str, times: int = 1) -> str:
        """Return repeated greetings."""
        return " ".join([f"Hello {name}"] * times)

    signature = inspect.signature(greet)
    arguments = signature.bind("Python")
    arguments.apply_defaults()
    print(signature, arguments.arguments)
    print(inspect.getdoc(greet))


# ============================================================
# 02. INSPECT GENERATOR STATE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Inspect generator state')
    def values():
        yield 1
        yield 2

    generator = values()
    print(inspect.getgeneratorstate(generator))
    print(next(generator))
    print(inspect.getgeneratorstate(generator))
    generator.close()
    print(inspect.getgeneratorstate(generator))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
