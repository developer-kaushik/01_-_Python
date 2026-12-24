"""
🐍 Python Opencv — Runnable Learning Lab

Run: python -X utf8 opencv_example.py
Python: 3.11+

Topics:
01. Array image and color conversion
02. Draw resize and encode

OpenCV default channels BGR hain. Demo webcam/GUI use nahi karta aur image bytes memory mein encode karta hai.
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
# 01. ARRAY IMAGE AND COLOR CONVERSION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Array image and color conversion')
    import cv2
    import numpy as np
    image = np.zeros((64, 64, 3), dtype=np.uint8)
    image[:, :] = (255, 0, 0)  # OpenCV BGR: blue.
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    print(image.shape, gray.shape, int(gray[0, 0]))


# ============================================================
# 02. DRAW RESIZE AND ENCODE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Draw resize and encode')
    import cv2
    import numpy as np
    image = np.zeros((64, 64, 3), dtype=np.uint8)
    cv2.rectangle(image, (10, 10), (40, 40), (0, 255, 0), 2)
    resized = cv2.resize(image, (32, 32))
    success, encoded = cv2.imencode(".png", resized)
    print("Encoded:", success, "Bytes:", encoded.size)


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
        print("Install: python -m pip install opencv-python numpy")
        raise SystemExit(1) from error
