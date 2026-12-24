"""
🐍 Python Pytest — Runnable Learning Lab

Run: python -X utf8 pytest_example.py
Python: 3.11+

Topics:
01. Assertion helpers and expected exceptions
02. Write and run a temporary test module

Temporary tests behavior aur edge cases demonstrate karte hain. pytest cache provider disabled hai taaki lesson folders clean rahein.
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
# 01. ASSERTION HELPERS AND EXPECTED EXCEPTIONS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Assertion helpers and expected exceptions')
    import pytest
    assert 0.1 + 0.2 == pytest.approx(0.3)
    with pytest.raises(ZeroDivisionError):
        1 / 0
    print("Approximate comparison and expected exception passed")


# ============================================================
# 02. WRITE AND RUN A TEMPORARY TEST MODULE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Write and run a temporary test module')
    import tempfile
    from pathlib import Path
    import pytest
    with tempfile.TemporaryDirectory() as directory:
        file = Path(directory) / "test_square.py"
        file.write_text("import pytest\n@pytest.mark.parametrize('value, expected', [(2, 4), (-3, 9), (0, 0)])\ndef test_square(value, expected):\n    assert value ** 2 == expected\n", encoding="utf-8")
        result = pytest.main([str(file), "-q", "-p", "no:cacheprovider", "--confcutdir", directory])
        assert result == 0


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
        print("Install: python -m pip install pytest")
        raise SystemExit(1) from error
