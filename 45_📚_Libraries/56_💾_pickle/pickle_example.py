"""
🐍 Python Pickle — Runnable Learning Lab

Run: python -X utf8 pickle_example.py
Python: 3.11+

Topics:
01. Trusted object round trip
02. Shared references survive serialization

Only trusted locally created bytes deserialize karo. Pickle arbitrary code execute kar sakta hai; portable external data ke liye JSON prefer karo.
"""

from __future__ import annotations

import pickle


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. TRUSTED OBJECT ROUND TRIP
# ============================================================

def demo_01() -> None:
    section('01 🧪 Trusted object round trip')
    original = {"coordinates": (1, 2), "values": {3, 4}}
    payload = pickle.dumps(original, protocol=pickle.HIGHEST_PROTOCOL)
    restored = pickle.loads(payload)
    print(restored)
    print(restored == original)


# ============================================================
# 02. SHARED REFERENCES SURVIVE SERIALIZATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Shared references survive serialization')
    shared = [1, 2]
    original = [shared, shared]
    restored = pickle.loads(pickle.dumps(original))
    print(restored[0] is restored[1])


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
