"""
🐍 Python Abstraction — Runnable Learning Lab

Run: python -X utf8 abstraction.py
Python: 3.11+

Topics:
01. Interface hides implementation
02. Small public interface

Abstraction caller ko required behavior dikhata hai aur implementation detail hide karta hai. Example koi email send nahi karta.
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
# 01. INTERFACE HIDES IMPLEMENTATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Interface hides implementation')
    class EmailNotifier:
        def send(self, message: str) -> str:
            return f"Email prepared: {message}"

    class ConsoleNotifier:
        def send(self, message: str) -> str:
            return f"Console: {message}"

    def announce(notifier, message: str) -> None:
        print(notifier.send(message))

    announce(EmailNotifier(), "Lesson complete")
    announce(ConsoleNotifier(), "Lesson complete")


# ============================================================
# 02. SMALL PUBLIC INTERFACE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Small public interface')
    class Report:
        def _format(self, rows: list[str]) -> str:
            return " | ".join(rows)

        def render(self, rows: list[str]) -> str:
            return f"Report: {self._format(rows)}"

    print(Report().render(["Python", "OOP"]))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
