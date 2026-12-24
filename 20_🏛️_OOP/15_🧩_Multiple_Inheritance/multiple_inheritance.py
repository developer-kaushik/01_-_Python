"""
🐍 Python Multiple Inheritance — Runnable Learning Lab

Run: python -X utf8 multiple_inheritance.py
Python: 3.11+

Topics:
01. Combine focused parent classes
02. Conflicting names follow MRO

Multiple inheritance mein method lookup MRO follow karta hai. Parent order behavior affect kar sakta hai.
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
# 01. COMBINE FOCUSED PARENT CLASSES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Combine focused parent classes')
    class Reader:
        def read(self) -> str:
            return "reading"

    class Writer:
        def write(self) -> str:
            return "writing"

    class Editor(Reader, Writer):
        pass

    editor = Editor()
    print(editor.read(), editor.write())


# ============================================================
# 02. CONFLICTING NAMES FOLLOW MRO
# ============================================================

def demo_02() -> None:
    section('02 🧪 Conflicting names follow MRO')
    class Left:
        def label(self) -> str:
            return "left"

    class Right:
        def label(self) -> str:
            return "right"

    class Combined(Left, Right):
        pass

    print(Combined().label())
    print([cls.__name__ for cls in Combined.__mro__])


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
