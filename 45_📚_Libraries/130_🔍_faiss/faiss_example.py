"""
🐍 Python Faiss — Runnable Learning Lab

Run: python -X utf8 faiss_example.py
Python: 3.11+

Topics:
01. Exact nearest neighbor search
02. Cosine similarity through normalized inner products

FAISS float32 vectors expect karta hai. L2 search squared distances return karta hai; normalized inner product cosine similarity represent karta hai.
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
# 01. EXACT NEAREST NEIGHBOR SEARCH
# ============================================================

def demo_01() -> None:
    section('01 🧪 Exact nearest neighbor search')
    import numpy as np
    import faiss
    vectors = np.array([[0, 0], [1, 1], [2, 2]], dtype="float32")
    index = faiss.IndexFlatL2(2)
    index.add(vectors)
    distances, indices = index.search(np.array([[1.1, 1.1]], dtype="float32"), k=2)
    print("Indices:", indices, "Squared L2 distances:", distances)


# ============================================================
# 02. COSINE SIMILARITY THROUGH NORMALIZED INNER PRODUCTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Cosine similarity through normalized inner products')
    import numpy as np
    import faiss
    vectors = np.array([[1, 0], [1, 1], [0, 1]], dtype="float32")
    faiss.normalize_L2(vectors)
    index = faiss.IndexFlatIP(2)
    index.add(vectors)
    query = np.array([[1, 0]], dtype="float32")
    faiss.normalize_L2(query)
    scores, indices = index.search(query, 3)
    print(scores, indices)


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
        print("Install: python -m pip install faiss-cpu numpy")
        raise SystemExit(1) from error
