# 🐍 Aiohttp

> 🎯 **Goal:** Aiohttp ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Parse headers and configure timeouts |
| 02 | Create and close a session without sending |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "aiohttp"
```

## ▶️ Run

```powershell
python -X utf8 aiohttp_example.py
```

## 🧠 Key Points

ClientSession ko reuse aur async context manager se close karo. Network I/O ke liye async with session.get(url) aur response.raise_for_status() use karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Session headers mein custom User-Agent configure karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.aiohttp.org/en/stable/client_quickstart.html)
