"""
🐍 Python Asyncio — Runnable Learning Lab

Run: python -X utf8 asyncio_example.py
Python: 3.11+

Topics:
01. Concurrent coroutines
02. Timeout and structured tasks

asyncio cooperative concurrency hai. Blocking CPU ya synchronous I/O event loop block kar sakta hai. TaskGroup Python 3.11+ hai.
"""

from __future__ import annotations

import asyncio


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. CONCURRENT COROUTINES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Concurrent coroutines')
    async def work(number: int) -> int:
        await asyncio.sleep(0.01)
        return number ** 2

    async def run() -> list[int]:
        return await asyncio.gather(*(work(number) for number in range(4)))

    print(asyncio.run(run()))


# ============================================================
# 02. TIMEOUT AND STRUCTURED TASKS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Timeout and structured tasks')
    async def run() -> None:
        async with asyncio.TaskGroup() as group:
            task = group.create_task(asyncio.sleep(0.01, result="done"))
        print(task.result())
        try:
            async with asyncio.timeout(0.01):
                await asyncio.sleep(1)
        except TimeoutError:
            print("Timed out and cancelled")

    asyncio.run(run())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
