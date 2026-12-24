"""
🐍 Python Queue — Runnable Learning Lab

Run: python -X utf8 queue_example.py
Python: 3.11+

Topics:
01. FIFO task tracking
02. Priority ordering

Queue thread-safe coordination deta hai. Har successful get ke liye task_done call karo. empty() concurrent synchronization guarantee nahi hai.
"""

from __future__ import annotations

from queue import Queue, PriorityQueue, Empty


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. FIFO TASK TRACKING
# ============================================================

def demo_01() -> None:
    section('01 🧪 FIFO task tracking')
    queue = Queue()
    for value in ["learn", "practice"]:
        queue.put(value)
    while True:
        try:
            value = queue.get_nowait()
        except Empty:
            break
        try:
            print(value)
        finally:
            queue.task_done()
    queue.join()


# ============================================================
# 02. PRIORITY ORDERING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Priority ordering')
    queue = PriorityQueue()
    queue.put((2, "later"))
    queue.put((1, "first"))
    print(queue.get_nowait())
    print(queue.get_nowait())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
