# 🐍 Socket

> 🎯 **Goal:** Socket ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Address parsing without network access |
| 02 | Socket configuration and cleanup |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 socket_example.py
```

## 🧠 Key Points

TCP stream sockets message boundaries preserve nahi karte. Demo connection open nahi karta; socket context manager close handle karta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Explain karo recv() ka empty bytes return connection closure kaise indicate karta hai.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
