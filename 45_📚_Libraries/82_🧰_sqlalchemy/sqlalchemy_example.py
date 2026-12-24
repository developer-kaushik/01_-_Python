"""
🐍 Python Sqlalchemy — Runnable Learning Lab

Run: python -X utf8 sqlalchemy_example.py
Python: 3.11+

Topics:
01. Create a table and insert transactionally
02. Parameterized SQL expression

SQLAlchemy 2.x context-based transactions use hote hain. In-memory SQLite external server require nahi karta; values parameterize karo.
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
# 01. CREATE A TABLE AND INSERT TRANSACTIONALLY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Create a table and insert transactionally')
    from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, insert, select
    engine = create_engine("sqlite+pysqlite:///:memory:")
    metadata = MetaData()
    students = Table("students", metadata, Column("id", Integer, primary_key=True), Column("name", String))
    metadata.create_all(engine)
    with engine.begin() as connection:
        connection.execute(insert(students), [{"name": "Asha"}, {"name": "Dev"}])
        print(connection.execute(select(students)).all())
    engine.dispose()


# ============================================================
# 02. PARAMETERIZED SQL EXPRESSION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Parameterized SQL expression')
    from sqlalchemy import text
    statement = text("SELECT :value AS answer")
    print(statement)
    print(statement.bindparams(value=42).compile().params)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        # Report the actual missing module, including optional dependencies.
        print(f"Missing module: {error.name}")
        print("Install: python -m pip install sqlalchemy")
        raise SystemExit(1) from error
