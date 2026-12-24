# 🐍 Selenium

> 🎯 **Goal:** Selenium ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Configure browser options without launching |
| 02 | Locators and explicit-wait conditions |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "selenium"
```

## ▶️ Run

```powershell
python -X utf8 selenium_example.py
```

## 🧠 Key Points

Demo browser/driver launch nahi karta. Real Selenium session mein driver.quit() finally mein call karo aur sleeps ki jagah explicit waits use karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Local HTML fixture ke liye stable ID-based locators design karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://www.selenium.dev/documentation/webdriver/waits/)
