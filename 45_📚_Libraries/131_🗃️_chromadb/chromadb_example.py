"""
🐍 Python Chromadb — Runnable Learning Lab

Run: python -X utf8 chromadb_example.py
Python: 3.11+

Topics:
01. In-memory vector collection with explicit embeddings
02. Metadata filters

Explicit embeddings default model downloads avoid karte hain. EphemeralClient local in-memory storage use karta hai; library telemetry explicitly disabled hai.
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
# 01. IN-MEMORY VECTOR COLLECTION WITH EXPLICIT EMBEDDINGS
# ============================================================

def demo_01() -> None:
    section('01 🧪 In-memory vector collection with explicit embeddings')
    import chromadb
    from chromadb.config import Settings
    client = chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))
    collection = client.create_collection("python_learning", embedding_function=None)
    try:
        collection.add(ids=["a", "b"], embeddings=[[1., 0.], [0., 1.]], documents=["Python syntax", "Python OOP"])
        result = collection.query(query_embeddings=[[0.9, 0.1]], n_results=1)
        print(result["ids"], result["documents"])
    finally:
        client.delete_collection("python_learning")


# ============================================================
# 02. METADATA FILTERS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Metadata filters')
    import chromadb
    from chromadb.config import Settings
    client = chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))
    collection = client.create_collection("python_metadata", embedding_function=None)
    try:
        collection.add(ids=["a", "b"], embeddings=[[1., 0.], [0., 1.]], metadatas=[{"level": "basic"}, {"level": "advanced"}])
        print(collection.get(where={"level": "basic"})["ids"])
    finally:
        client.delete_collection("python_metadata")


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
        print("Install: python -m pip install chromadb")
        raise SystemExit(1) from error
