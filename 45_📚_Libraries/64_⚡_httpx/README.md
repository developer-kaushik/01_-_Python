# 🐍 Httpx

> 🎯 **Goal:** Httpx ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Mock transport and synchronous client |
| 02 | Async client with the same offline transport |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "httpx"
```

## ▶️ Run

```powershell
python -X utf8 httpx_example.py
```

## 🧠 Key Points

MockTransport local handler invoke karta hai; network request nahi hoti. Client context connection resources close karta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Mock 404 response return karke HTTPStatusError catch karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://www.python-httpx.org/advanced/transports/)
