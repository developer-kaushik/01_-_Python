"""
🐍 Python Psycopg — Runnable Learning Lab

Run: python -X utf8 psycopg_example.py
Python: 3.11+

Topics:
01. Compose identifiers separately from values
02. Parse a connection string locally

Demo PostgreSQL connect nahi karta. Identifiers sql.Identifier se quote karo; runtime values %s placeholders se bind karo. Real credentials source mein mat rakho.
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
# 01. COMPOSE IDENTIFIERS SEPARATELY FROM VALUES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Compose identifiers separately from values')
    from psycopg import sql
    query = sql.SQL("SELECT {} FROM {} WHERE score > %s").format(sql.Identifier("name"), sql.Identifier("students"))
    print(query.as_string())
    print("Bound values:", (80,))


# ============================================================
# 02. PARSE A CONNECTION STRING LOCALLY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Parse a connection string locally')
    from psycopg.conninfo import conninfo_to_dict, make_conninfo
    configuration = conninfo_to_dict("host=localhost dbname=learning user=student connect_timeout=3")
    print(configuration)
    print(make_conninfo(**configuration))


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
        print("Install: python -m pip install psycopg[binary]")
        raise SystemExit(1) from error
