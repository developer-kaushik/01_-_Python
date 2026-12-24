"""
🐍 Python Sqlite3 — Runnable Learning Lab

Run: python -X utf8 sqlite3_example.py
Python: 3.11+

Topics:
01. Schema and parameterized inserts
02. Parameter binding for untrusted text

SQL values ko parameters se bind karo, string formatting se nahi. Connection context transactions manage karta hai; close separately required hai.
"""

from __future__ import annotations

import sqlite3


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. SCHEMA AND PARAMETERIZED INSERTS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Schema and parameterized inserts')
    with sqlite3.connect(":memory:") as connection:
        connection.execute("CREATE TABLE students(name TEXT, score INTEGER)")
        connection.executemany("INSERT INTO students VALUES (?, ?)", [("Asha", 95), ("Dev", 80)])
        print(connection.execute("SELECT name, score FROM students ORDER BY score DESC").fetchall())
    connection.close()


# ============================================================
# 02. PARAMETER BINDING FOR UNTRUSTED TEXT
# ============================================================

def demo_02() -> None:
    section('02 🧪 Parameter binding for untrusted text')
    connection = sqlite3.connect(":memory:")
    try:
        value = "name' OR 1=1 --"
        print(connection.execute("SELECT ? AS literal", (value,)).fetchone())
    finally:
        connection.close()


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
