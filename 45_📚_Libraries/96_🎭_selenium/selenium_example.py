"""
🐍 Python Selenium — Runnable Learning Lab

Run: python -X utf8 selenium_example.py
Python: 3.11+

Topics:
01. Configure browser options without launching
02. Locators and explicit-wait conditions

Demo browser/driver launch nahi karta. Real Selenium session mein driver.quit() finally mein call karo aur sleeps ki jagah explicit waits use karo.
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
# 01. CONFIGURE BROWSER OPTIONS WITHOUT LAUNCHING
# ============================================================

def demo_01() -> None:
    section('01 🧪 Configure browser options without launching')
    from selenium.webdriver.chrome.options import Options
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")
    print(options.to_capabilities())


# ============================================================
# 02. LOCATORS AND EXPLICIT-WAIT CONDITIONS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Locators and explicit-wait conditions')
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as conditions
    locator = (By.CSS_SELECTOR, "button[type='submit']")
    condition = conditions.element_to_be_clickable(locator)
    print("Locator:", locator)
    print("Condition callable:", callable(condition))
    print("Real session: WebDriverWait(driver, 10).until(condition)")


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
        print("Install: python -m pip install selenium")
        raise SystemExit(1) from error
