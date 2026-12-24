"""
🐍 Python Beautifulsoup4 — Runnable Learning Lab

Run: python -X utf8 beautifulsoup4_example.py
Python: 3.11+

Topics:
01. Parse local HTML
02. Select and transform elements

HTML local string se parse hota hai, scraping network request nahi. Parser choice malformed markup result affect kar sakti hai.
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
# 01. PARSE LOCAL HTML
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse local HTML')
    from bs4 import BeautifulSoup
    document = '<h1>Python</h1><a href="/learn">Learn</a><a href="/practice">Practice</a>'
    soup = BeautifulSoup(document, "html.parser")
    print(soup.h1.get_text())
    print([(link.get_text(), link["href"]) for link in soup.select("a[href]")])


# ============================================================
# 02. SELECT AND TRANSFORM ELEMENTS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Select and transform elements')
    from bs4 import BeautifulSoup
    soup = BeautifulSoup('<ul><li class="done">Syntax</li><li>OOP</li></ul>', "html.parser")
    print(soup.select_one("li.done").get_text())
    soup.select_one("li.done").decompose()
    print(soup.get_text(" | ", strip=True))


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
        print("Install: python -m pip install beautifulsoup4")
        raise SystemExit(1) from error
