"""
🐍 Python Playwright — Runnable Learning Lab

Run: python -X utf8 playwright_example.py
Python: 3.11+

Topics:
01. Inspect browser types without launching
02. Construct API request context without sending

Driver starts but browser launch/network request nahi hoti. Real browser run ke liye python -m playwright install chromium separately required ho sakta hai.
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
# 01. INSPECT BROWSER TYPES WITHOUT LAUNCHING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Inspect browser types without launching')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as playwright:
        print("Browser types:", playwright.chromium.name, playwright.firefox.name, playwright.webkit.name)
        print("Chromium executable path:", playwright.chromium.executable_path)


# ============================================================
# 02. CONSTRUCT API REQUEST CONTEXT WITHOUT SENDING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Construct API request context without sending')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as playwright:
        context = playwright.request.new_context(base_url="https://example.com", extra_http_headers={"Accept": "application/json"})
        try:
            print("Context created:", type(context).__name__)
        finally:
            context.dispose()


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
        print("Install: python -m pip install playwright")
        raise SystemExit(1) from error
