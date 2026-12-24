"""
🐍 Python Logging — Runnable Learning Lab

Run: python -X utf8 logging_example.py
Python: 3.11+

Topics:
01. Logger handler and formatting
02. Level comparison

Lazy %s formatting log level disabled hone par unnecessary interpolation avoid karta hai. Library code root logging configuration overwrite na kare.
"""

from __future__ import annotations

import logging
import io


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. LOGGER HANDLER AND FORMATTING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Logger handler and formatting')
    stream = io.StringIO()
    logger = logging.getLogger("python_learning_lab")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
    logger.addHandler(handler)
    try:
        logger.debug("hidden debug message")
        logger.info("Processed %s records", 3)
        logger.warning("Example warning")
    finally:
        logger.removeHandler(handler)
        handler.close()
    print(stream.getvalue())


# ============================================================
# 02. LEVEL COMPARISON
# ============================================================

def demo_02() -> None:
    section('02 🧪 Level comparison')
    for name in ["DEBUG", "INFO", "WARNING", "ERROR"]:
        print(name, logging.getLevelName(name))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
