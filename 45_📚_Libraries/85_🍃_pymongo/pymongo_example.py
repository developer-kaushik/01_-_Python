"""
🐍 Python Pymongo — Runnable Learning Lab

Run: python -X utf8 pymongo_example.py
Python: 3.11+

Topics:
01. BSON round trip and object identifiers
02. Build local query and update documents

BSON MongoDB binary document format hai. Demo client/server connect nahi karta. ObjectId creation order strict global event ordering guarantee nahi deta.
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
# 01. BSON ROUND TRIP AND OBJECT IDENTIFIERS
# ============================================================

def demo_01() -> None:
    section('01 🧪 BSON round trip and object identifiers')
    from bson import BSON, ObjectId
    record = {"_id": ObjectId(), "name": "Asha", "score": 95}
    payload = BSON.encode(record)
    restored = BSON(payload).decode()
    print(restored)
    print(restored == record)


# ============================================================
# 02. BUILD LOCAL QUERY AND UPDATE DOCUMENTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Build local query and update documents')
    from pymongo import ASCENDING, IndexModel, UpdateOne
    query = {"score": {"$gte": 80}}
    update = {"$set": {"passed": True}}
    operation = UpdateOne(query, update)
    index = IndexModel([("name", ASCENDING)], unique=True)
    print("Query:", query, "Update:", update)
    print("Index:", index.document, "Operation:", type(operation).__name__)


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
        print("Install: python -m pip install pymongo")
        raise SystemExit(1) from error
