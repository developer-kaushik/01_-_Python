"""
🐍 Python Http — Runnable Learning Lab

Run: python -X utf8 http_example.py
Python: 3.11+

Topics:
01. HTTP status codes
02. Cookie construction and parsing

http status enums readable constants hain. Cookie flags transport/browser behavior influence karte hain; demo local parsing karta hai.
"""

from __future__ import annotations

from http import HTTPStatus
from http.cookies import SimpleCookie


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. HTTP STATUS CODES
# ============================================================

def demo_01() -> None:
    section('01 🧪 HTTP status codes')
    for status in [HTTPStatus.OK, HTTPStatus.NOT_FOUND, HTTPStatus.TOO_MANY_REQUESTS]:
        print(status.value, status.phrase, status.description)


# ============================================================
# 02. COOKIE CONSTRUCTION AND PARSING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Cookie construction and parsing')
    cookie = SimpleCookie()
    cookie["session"] = "demo-value"
    cookie["session"]["httponly"] = True
    cookie["session"]["secure"] = True
    cookie["session"]["samesite"] = "Lax"
    print(cookie.output())
    parsed = SimpleCookie("theme=dark; language=python")
    print({name: morsel.value for name, morsel in parsed.items()})


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
