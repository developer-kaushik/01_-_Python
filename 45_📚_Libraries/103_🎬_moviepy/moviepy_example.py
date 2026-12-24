"""
🐍 Python Moviepy — Runnable Learning Lab

Run: python -X utf8 moviepy_example.py
Python: 3.11+

Topics:
01. Construct an in-memory video clip
02. Transform duration and frame size

MoviePy v2 imports aur methods use hote hain. Video encode/export nahi hota; actual file operations FFmpeg setup require kar sakte hain.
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
# 01. CONSTRUCT AN IN-MEMORY VIDEO CLIP
# ============================================================

def demo_01() -> None:
    section('01 🧪 Construct an in-memory video clip')
    from moviepy import ColorClip
    clip = ColorClip(size=(64, 48), color=(20, 100, 200), duration=1)
    try:
        print("Duration:", clip.duration, "Frame shape:", clip.get_frame(0).shape)
    finally:
        clip.close()


# ============================================================
# 02. TRANSFORM DURATION AND FRAME SIZE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Transform duration and frame size')
    from moviepy import ColorClip
    clip = ColorClip(size=(64, 48), color=(255, 0, 0), duration=1)
    changed = clip.with_duration(2).resized(0.5)
    try:
        print(changed.duration, changed.size)
    finally:
        changed.close()
        clip.close()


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
        print("Install: python -m pip install moviepy")
        raise SystemExit(1) from error
