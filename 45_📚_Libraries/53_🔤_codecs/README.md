# 🐍 Codecs

> 🎯 **Goal:** Codecs ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Encoding and decoding |
| 02 | Incremental decoding across byte boundaries |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 codecs_example.py
```

## 🧠 Key Points

Incremental decoder multi-byte sequences ko chunk boundaries ke across handle karta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Har possible split point par same UTF-8 payload decode karke equality verify karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
