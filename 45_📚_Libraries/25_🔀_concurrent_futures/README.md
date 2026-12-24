# 🐍 Concurrent Futures

> 🎯 **Goal:** Concurrent Futures ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Ordered executor map |
| 02 | Futures and error propagation |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 concurrent_futures_example.py
```

## 🧠 Key Points

map input order preserve karta hai; as_completed completion order deta hai. Worker errors future.result() par re-raise hote hain.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Future ko input label se map karke failed input report karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
