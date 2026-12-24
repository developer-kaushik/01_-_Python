"""
🐍 Python Celery — Runnable Learning Lab

Run: python -X utf8 celery_example.py
Python: 3.11+

Topics:
01. Execute a task eagerly in process
02. Task signatures without dispatch

Eager mode local process mein execute karta hai; worker ya broker service required nahi. Distributed task behavior retries/idempotency separately design karo.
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
# 01. EXECUTE A TASK EAGERLY IN PROCESS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Execute a task eagerly in process')
    from celery import Celery
    app = Celery("learning", broker="memory://", backend="cache+memory://")
    app.conf.task_always_eager = True
    @app.task
    def add(left: int, right: int) -> int:
        return left + right

    try:
        result = add.delay(20, 22)
        print(result.get(), result.successful())
    finally:
        app.close()


# ============================================================
# 02. TASK SIGNATURES WITHOUT DISPATCH
# ============================================================

def demo_02() -> None:
    section('02 🧪 Task signatures without dispatch')
    from celery import Celery
    app = Celery("signatures", broker="memory://")
    @app.task
    def multiply(left: int, right: int) -> int:
        return left * right

    try:
        signature = multiply.s(3, 4)
        print(signature.task, signature.args)
    finally:
        app.close()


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
        print("Install: python -m pip install celery")
        raise SystemExit(1) from error
