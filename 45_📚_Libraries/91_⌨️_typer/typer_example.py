"""
🐍 Python Typer — Runnable Learning Lab

Run: python -X utf8 typer_example.py
Python: 3.11+

Topics:
01. Typed command and local invocation
02. Inspect generated help

Typer annotations se CLI generate karta hai. CliRunner tests command parsing without subprocess terminal interaction.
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
# 01. TYPED COMMAND AND LOCAL INVOCATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Typed command and local invocation')
    import typer
    from typer.testing import CliRunner
    app = typer.Typer()
    @app.command()
    def hello(name: str, count: int = 1):
        for _ in range(count):
            typer.echo(f"Hello {name}")

    result = CliRunner().invoke(app, ["Kaushik", "--count", "2"])
    print(result.stdout)
    assert result.exit_code == 0


# ============================================================
# 02. INSPECT GENERATED HELP
# ============================================================

def demo_02() -> None:
    section('02 🧪 Inspect generated help')
    import typer
    from typer.testing import CliRunner
    app = typer.Typer()
    @app.command()
    def greet(name: str):
        """Greet a learner."""
        typer.echo(name)

    result = CliRunner().invoke(app, ["--help"])
    print(result.stdout)
    assert result.exit_code == 0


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
        print("Install: python -m pip install typer")
        raise SystemExit(1) from error
