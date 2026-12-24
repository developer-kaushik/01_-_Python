"""
🐍 Python Pydub — Runnable Learning Lab

Run: python -X utf8 pydub_example.py
Python: 3.11+

Topics:
01. Generate and inspect audio in memory
02. Transform and concatenate

Audio generated locally hai aur play/export nahi hota. MP3 jaise formats ke liye FFmpeg required ho sakta hai.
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
# 01. GENERATE AND INSPECT AUDIO IN MEMORY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Generate and inspect audio in memory')
    from pydub.generators import Sine
    tone = Sine(440).to_audio_segment(duration=200)
    print("Milliseconds:", len(tone), "Channels:", tone.channels, "Sample rate:", tone.frame_rate)


# ============================================================
# 02. TRANSFORM AND CONCATENATE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Transform and concatenate')
    from pydub import AudioSegment
    from pydub.generators import Sine
    tone = Sine(440).to_audio_segment(duration=100)
    combined = tone.fade_in(20).fade_out(20) + AudioSegment.silent(duration=50) + (tone - 6)
    print("Combined milliseconds:", len(combined))
    print("Stereo channels:", combined.set_channels(2).channels)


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
        print("Install: python -m pip install pydub")
        raise SystemExit(1) from error
