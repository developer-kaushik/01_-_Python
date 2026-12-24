"""
🐍 Python Object Finalization — Runnable Learning Lab

Run: python -X utf8 object_finalization.py
Python: 3.11+

Topics:
01. Explicit resource lifetime
02. Finalizer can be invoked deterministically

__del__ timing par resource cleanup depend mat karo. with ya explicit close deterministic lifetime deta hai; finalizer fallback hai.
"""

from __future__ import annotations

import weakref


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. EXPLICIT RESOURCE LIFETIME
# ============================================================

def demo_01() -> None:
    section('01 🧪 Explicit resource lifetime')
    class Resource:
        def __init__(self):
            self.closed = False

        def close(self) -> None:
            self.closed = True

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            self.close()
            return False

    with Resource() as resource:
        print("Inside:", resource.closed)
    print("Outside:", resource.closed)


# ============================================================
# 02. FINALIZER CAN BE INVOKED DETERMINISTICALLY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Finalizer can be invoked deterministically')
    class Marker:
        pass

    marker = Marker()
    finalizer = weakref.finalize(marker, print, "cleanup callback")
    print("Alive before:", finalizer.alive)
    finalizer()
    print("Alive after:", finalizer.alive)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
