"""
🐍 Python Magic Methods — Runnable Learning Lab

Run: python -X utf8 magic_methods.py
Python: 3.11+

Topics:
01. Readable representation and length
02. Operator protocol

Dunder methods built-in operations ka protocol implement karte hain. Unsupported binary operands ke liye NotImplemented return karo.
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
# 01. READABLE REPRESENTATION AND LENGTH
# ============================================================

def demo_01() -> None:
    section('01 🧪 Readable representation and length')
    class Playlist:
        def __init__(self, tracks: list[str]):
            self.tracks = list(tracks)

        def __repr__(self) -> str:
            return f"Playlist({self.tracks!r})"

        def __len__(self) -> int:
            return len(self.tracks)

    playlist = Playlist(["Intro", "Python"])
    print(repr(playlist), len(playlist))


# ============================================================
# 02. OPERATOR PROTOCOL
# ============================================================

def demo_02() -> None:
    section('02 🧪 Operator protocol')
    class Vector:
        def __init__(self, x: int):
            self.x = x

        def __add__(self, other):
            if not isinstance(other, Vector):
                return NotImplemented
            return Vector(self.x + other.x)

    print((Vector(2) + Vector(3)).x)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
