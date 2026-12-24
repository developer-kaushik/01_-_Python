"""
🐍 Python Html — Runnable Learning Lab

Run: python -X utf8 html_example.py
Python: 3.11+

Topics:
01. Escape and unescape
02. Parse tags and text locally

HTML escaping output context par depend karta hai. html.escape general HTML text/quoted attributes ke liye hai, arbitrary JavaScript sanitization nahi.
"""

from __future__ import annotations

import html
from html.parser import HTMLParser


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. ESCAPE AND UNESCAPE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Escape and unescape')
    text = '<script>alert("demo")</script>'
    escaped = html.escape(text, quote=True)
    print(escaped)
    print(html.unescape(escaped) == text)


# ============================================================
# 02. PARSE TAGS AND TEXT LOCALLY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Parse tags and text locally')
    class TextCollector(HTMLParser):
        def __init__(self):
            super().__init__()
            self.parts: list[str] = []

        def handle_data(self, data: str) -> None:
            self.parts.append(data)

    parser = TextCollector()
    parser.feed("<h1>Python</h1><p>Learn &amp; practice</p>")
    parser.close()
    print(" ".join(parser.parts))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    main()
