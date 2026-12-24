"""
🐍 Python Tarfile — Runnable Learning Lab

Run: python -X utf8 tarfile_example.py
Python: 3.11+

Topics:
01. Build an in-memory tar archive
02. Inspect without extracting to disk

TAR symlinks aur paths preserve kar sakta hai. Demo disk extraction avoid karta hai; untrusted archives ke extraction policies explicit rakho.
"""

from __future__ import annotations

import io
import tarfile


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. BUILD AN IN-MEMORY TAR ARCHIVE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Build an in-memory tar archive')
    buffer = io.BytesIO()
    payload = b"Python TAR example"
    with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
        info = tarfile.TarInfo("notes.txt")
        info.size = len(payload)
        archive.addfile(info, io.BytesIO(payload))
    print("Compressed bytes:", len(buffer.getvalue()))


# ============================================================
# 02. INSPECT WITHOUT EXTRACTING TO DISK
# ============================================================

def demo_02() -> None:
    section('02 🧪 Inspect without extracting to disk')
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as archive:
        info = tarfile.TarInfo("demo.txt")
        info.size = 5
        archive.addfile(info, io.BytesIO(b"hello"))
    buffer.seek(0)
    with tarfile.open(fileobj=buffer, mode="r") as archive:
        for member in archive.getmembers():
            print(member.name, member.size)
            file = archive.extractfile(member)
            if file is not None:
                with file:
                    print(file.read().decode("utf-8"))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
