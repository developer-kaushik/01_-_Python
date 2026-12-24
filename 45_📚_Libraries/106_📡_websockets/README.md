# 🐍 Websockets

> 🎯 **Goal:** Websockets ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Parse WebSocket addresses locally |
| 02 | Sans I/O frame serialization |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "websockets"
```

## ▶️ Run

```powershell
python -X utf8 websockets_example.py
```

## 🧠 Key Points

Sans I/O frame demo socket connect nahi karta. Client-to-server frames protocol ke according masked hone chahiye; mask=False server frame example hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Binary frame aur Unicode text frame byte lengths compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://websockets.readthedocs.io/en/stable/reference/sansio/common.html)
