"""
🐍 Python Click — Runnable Learning Lab

Run: python -X utf8 click_example.py
Python: 3.11+

Topics:
01. Options and command invocation
02. Validation errors

Click decorators parsing aur validation define karte hain. CliRunner output aur exit code behavior inspect karta hai.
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
# 01. OPTIONS AND COMMAND INVOCATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Options and command invocation')
    import click
    from click.testing import CliRunner
    @click.command()
    @click.option("--name", default="Python")
    @click.option("--count", type=click.IntRange(min=1), default=1)
    def hello(name: str, count: int):
        for _ in range(count):
            click.echo(f"Hello {name}")

    result = CliRunner().invoke(hello, ["--name", "Kaushik", "--count", "2"])
    print(result.output)
    assert result.exit_code == 0


# ============================================================
# 02. VALIDATION ERRORS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Validation errors')
    import click
    from click.testing import CliRunner
    @click.command()
    @click.argument("score", type=click.IntRange(0, 100))
    def score(score: int):
        click.echo(score)

    result = CliRunner().invoke(score, ["101"])
    print("Exit:", result.exit_code, result.output)
    assert result.exit_code == 2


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
        print("Install: python -m pip install click")
        raise SystemExit(1) from error
