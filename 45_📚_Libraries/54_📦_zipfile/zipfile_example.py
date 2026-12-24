"""
🐍 Python Zipfile — Runnable Learning Lab

Run: python -X utf8 zipfile_example.py
Python: 3.11+

Topics:
01. Create an in-memory archive
02. Inspect and read members

Demo memory mein archive banata hai. Untrusted archives extract karne se pehle paths, member counts aur expanded sizes validate karo.
"""

from __future__ import annotations

import io
import zipfile


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. CREATE AN IN-MEMORY ARCHIVE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Create an in-memory archive')
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("notes.txt", "Python ZIP example")
    print("Archive bytes:", len(buffer.getvalue()))


# ============================================================
# 02. INSPECT AND READ MEMBERS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Inspect and read members')
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("data.txt", "hello")
    buffer.seek(0)
    with zipfile.ZipFile(buffer) as archive:
        print(archive.namelist())
        print(archive.read("data.txt").decode("utf-8"))
        print("Corrupt member:", archive.testzip())


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
