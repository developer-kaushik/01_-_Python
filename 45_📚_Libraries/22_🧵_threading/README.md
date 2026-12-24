# 🐍 Threading

> 🎯 **Goal:** Threading ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Join worker threads |
| 02 | Protect shared state |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 threading_example.py
```

## 🧠 Key Points

Shared state ke compound updates locks se protect karo. join completion wait karta hai; thread scheduling order fixed nahi.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Queue se worker results collect karo aur list lock ki need remove karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
