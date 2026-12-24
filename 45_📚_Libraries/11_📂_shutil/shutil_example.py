"""
🐍 Python Shutil — Runnable Learning Lab

Run: python -X utf8 shutil_example.py
Python: 3.11+

Topics:
01. Copy and inspect files
02. Disk usage and executable discovery

copy2 metadata preserve karne ki koshish karta hai. Demo sirf temporary directory mein files banata hai.
"""

from __future__ import annotations

import shutil
from pathlib import Path
from tempfile import TemporaryDirectory


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. COPY AND INSPECT FILES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Copy and inspect files')
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source.txt"
        source.write_text("Python file copy", encoding="utf-8")
        target = root / "copy.txt"
        shutil.copy2(source, target)
        print(target.read_text(encoding="utf-8"))
        print("Equal bytes:", source.read_bytes() == target.read_bytes())


# ============================================================
# 02. DISK USAGE AND EXECUTABLE DISCOVERY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Disk usage and executable discovery')
    usage = shutil.disk_usage(Path.cwd())
    print("Free GiB:", round(usage.free / 1024 ** 3, 2))
    print("Python command:", shutil.which("python"))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
