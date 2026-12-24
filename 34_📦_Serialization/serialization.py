"""
🐍 Python Serialization — Runnable Learning Lab

Run: python -X utf8 serialization.py
Python: 3.11+

Topics:
01. JSON round trip
02. CSV with quoting
03. Dataclasses to portable dictionaries
04. Binary encoding and trusted pickle

JSON portable data format hai; tuples JSON arrays ban jaate hain. Base64 encoding encryption nahi. Untrusted pickle load karna code execute kar sakta hai.
"""

from __future__ import annotations

import base64
import csv
import io
import json
import pickle
from dataclasses import asdict, dataclass


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. JSON ROUND TRIP
# ============================================================

def demo_01() -> None:
    section('01 🧪 JSON round trip')
    record = {"name": "Kaushik", "skills": ["Python"], "active": True}
    encoded = json.dumps(record, ensure_ascii=False, indent=2)
    print(encoded)
    print("Round trip:", json.loads(encoded) == record)


# ============================================================
# 02. CSV WITH QUOTING
# ============================================================

def demo_02() -> None:
    section('02 🧪 CSV with quoting')
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=["name", "city"])
    writer.writeheader()
    writer.writerow({"name": "Asha", "city": "Delhi, India"})
    print(buffer.getvalue())
    buffer.seek(0)
    print(list(csv.DictReader(buffer)))


# ============================================================
# 03. DATACLASSES TO PORTABLE DICTIONARIES
# ============================================================

def demo_03() -> None:
    section('03 🧪 Dataclasses to portable dictionaries')
    @dataclass
    class Student:
        name: str
        score: int

    student = Student("Asha", 92)
    payload = json.dumps(asdict(student))
    restored = Student(**json.loads(payload))
    print(restored)


# ============================================================
# 04. BINARY ENCODING AND TRUSTED PICKLE
# ============================================================

def demo_04() -> None:
    section('04 🧪 Binary encoding and trusted pickle')
    data = b"Python bytes"
    print(base64.b64decode(base64.b64encode(data)) == data)
    # Only deserialize the pickle created locally in this demonstration.
    payload = pickle.dumps({"points": (1, 2)}, protocol=pickle.HIGHEST_PROTOCOL)
    print(pickle.loads(payload))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()
    demo_03()
    demo_04()


if __name__ == "__main__":
    main()
