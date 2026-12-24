"""
🐍 Python Scrapy — Runnable Learning Lab

Run: python -X utf8 scrapy_example.py
Python: 3.11+

Topics:
01. Selectors over a local response
02. Build request and item locally

Demo response/request objects use karta hai; crawler start nahi hota. Real crawls site permissions, rate limits aur robots policy follow karein.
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
# 01. SELECTORS OVER A LOCAL RESPONSE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Selectors over a local response')
    from scrapy.http import HtmlResponse
    response = HtmlResponse(url="https://example.com", body=b'<h1>Python</h1><a href="/learn">Learn</a>', encoding="utf-8")
    print(response.css("h1::text").get())
    print(response.urljoin(response.css("a::attr(href)").get()))


# ============================================================
# 02. BUILD REQUEST AND ITEM LOCALLY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Build request and item locally')
    import scrapy
    request = scrapy.Request("https://example.com/learn", meta={"topic": "Python"})
    class Lesson(scrapy.Item):
        title = scrapy.Field()
        url = scrapy.Field()

    item = Lesson(title="Python", url=request.url)
    print(dict(item), request.meta)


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
        print("Install: python -m pip install scrapy")
        raise SystemExit(1) from error
