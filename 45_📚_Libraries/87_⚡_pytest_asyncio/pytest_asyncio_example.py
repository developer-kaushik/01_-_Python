"""
🐍 Python Pytest Asyncio — Runnable Learning Lab

Run: python -X utf8 pytest_asyncio_example.py
Python: 3.11+

Topics:
01. Async test case using the plugin
02. Plugin identity

pytest.mark.asyncio async test ko event loop mein run karta hai. Plugin auto-loading enabled hona chahiye; tests temporary directory mein hain.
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
# 01. ASYNC TEST CASE USING THE PLUGIN
# ============================================================

def demo_01() -> None:
    section('01 🧪 Async test case using the plugin')
    import tempfile
    from pathlib import Path
    import pytest
    with tempfile.TemporaryDirectory() as directory:
        file = Path(directory) / "test_async_lab.py"
        file.write_text("import asyncio\nimport pytest\n@pytest.mark.asyncio\nasync def test_task():\n    result = await asyncio.sleep(0, result=42)\n    assert result == 42\n", encoding="utf-8")
        result = pytest.main([str(file), "-q", "-p", "no:cacheprovider", "--confcutdir", directory])
        assert result == 0


# ============================================================
# 02. PLUGIN IDENTITY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Plugin identity')
    import pytest_asyncio
    print("Plugin:", pytest_asyncio.__name__)
    print("Version:", pytest_asyncio.__version__)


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
        print("Install: python -m pip install pytest-asyncio pytest")
        raise SystemExit(1) from error
