"""
🐍 Python Requests — Runnable Learning Lab

Run: python -X utf8 requests_example.py
Python: 3.11+

Topics:
01. Prepare a GET request without sending
02. Parse a local response

Request prepare aur local response parsing offline hain. Real requests mein timeout set karo aur raise_for_status() se HTTP failures handle karo.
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
# 01. PREPARE A GET REQUEST WITHOUT SENDING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Prepare a GET request without sending')
    import requests
    request = requests.Request("GET", "https://example.com/search", params={"q": "Python basics"})
    prepared = request.prepare()
    print(prepared.method, prepared.url)
    print("Headers:", dict(prepared.headers))


# ============================================================
# 02. PARSE A LOCAL RESPONSE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Parse a local response')
    from requests import Response
    response = Response()
    response.status_code = 200
    response._content = b'{"language":"Python","score":95}'
    response.headers["Content-Type"] = "application/json"
    response.raise_for_status()
    print(response.json())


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
        print("Install: python -m pip install requests")
        raise SystemExit(1) from error
