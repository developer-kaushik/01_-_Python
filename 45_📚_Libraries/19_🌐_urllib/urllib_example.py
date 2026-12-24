"""
🐍 Python Urllib — Runnable Learning Lab

Run: python -X utf8 urllib_example.py
Python: 3.11+

Topics:
01. Build and parse URLs
02. Prepare a request without sending

urllib standard library URL utilities provide karta hai. Demo request prepare karta hai; network call nahi karta. Real urlopen call mein timeout set karo.
"""

from __future__ import annotations

from urllib.parse import urlencode, urlparse, parse_qs, quote
from urllib.request import Request


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. BUILD AND PARSE URLS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Build and parse URLs')
    query = urlencode({"q": "Python basics", "page": 2})
    url = "https://example.com/search?" + query
    print(url)
    parsed = urlparse(url)
    print(parsed.scheme, parsed.netloc, parse_qs(parsed.query))


# ============================================================
# 02. PREPARE A REQUEST WITHOUT SENDING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Prepare a request without sending')
    request = Request(url="https://example.com/api", headers={"Accept": "application/json"})
    print(request.get_method(), request.full_url)
    print("Escaped path:", quote("Python / notes", safe=""))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
