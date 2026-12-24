"""
🐍 Python Rich — Runnable Learning Lab

Run: python -X utf8 rich_example.py
Python: 3.11+

Topics:
01. Styled output captured locally
02. Render a table

Rich terminal formatting, tables aur structured output deta hai. Untrusted strings ko markup=False ke saath print kar sakte ho.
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
# 01. STYLED OUTPUT CAPTURED LOCALLY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Styled output captured locally')
    import io
    from rich.console import Console
    stream = io.StringIO()
    console = Console(file=stream, force_terminal=False, width=60)
    console.print("[bold green]Python learning lab[/bold green]")
    print(stream.getvalue())


# ============================================================
# 02. RENDER A TABLE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Render a table')
    from rich.console import Console
    from rich.table import Table
    table = Table(title="Learning Progress")
    table.add_column("Topic")
    table.add_column("Status")
    table.add_row("Python", "Practicing")
    table.add_row("OOP", "Learning")
    Console(width=60).print(table)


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
        print("Install: python -m pip install rich")
        raise SystemExit(1) from error
