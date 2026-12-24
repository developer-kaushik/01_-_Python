"""
🐍 Python Pillow — Runnable Learning Lab

Run: python -X utf8 pillow_example.py
Python: 3.11+

Topics:
01. Create and transform an image
02. Encode and reopen PNG bytes

Pillow image processing library hai. RGB aur RGBA modes distinguish karo; resize resampling policy quality affect karti hai.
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
# 01. CREATE AND TRANSFORM AN IMAGE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Create and transform an image')
    from PIL import Image, ImageDraw
    image = Image.new("RGB", (120, 80), "white")
    ImageDraw.Draw(image).rectangle((10, 10, 60, 60), fill="navy")
    print(image.size, image.mode, image.getpixel((20, 20)))
    print("Resized:", image.resize((60, 40)).size)


# ============================================================
# 02. ENCODE AND REOPEN PNG BYTES
# ============================================================

def demo_02() -> None:
    section('02 🧪 Encode and reopen PNG bytes')
    import io
    from PIL import Image
    buffer = io.BytesIO()
    image = Image.new("RGBA", (32, 32), (0, 128, 255, 128))
    image.save(buffer, format="PNG")
    buffer.seek(0)
    with Image.open(buffer) as restored:
        print(restored.format, restored.mode, restored.size)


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
        print("Install: python -m pip install pillow")
        raise SystemExit(1) from error
