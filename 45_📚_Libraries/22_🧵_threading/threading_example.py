"""
🐍 Python Threading — Runnable Learning Lab

Run: python -X utf8 threading_example.py
Python: 3.11+

Topics:
01. Join worker threads
02. Protect shared state

Shared state ke compound updates locks se protect karo. join completion wait karta hai; thread scheduling order fixed nahi.
"""

from __future__ import annotations

from threading import Thread, Lock


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. JOIN WORKER THREADS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Join worker threads')
    results: list[int] = []
    lock = Lock()
    def work(number: int) -> None:
        with lock:
            results.append(number ** 2)

    threads = [Thread(target=work, args=(number,)) for number in range(4)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(sorted(results))


# ============================================================
# 02. PROTECT SHARED STATE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Protect shared state')
    counter = 0
    lock = Lock()
    def increment() -> None:
        nonlocal counter
        for _ in range(1000):
            with lock:
                counter += 1

    threads = [Thread(target=increment) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("Count:", counter)
    assert counter == 2000


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
