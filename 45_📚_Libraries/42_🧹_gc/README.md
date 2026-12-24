# 🐍 Gc

> 🎯 **Goal:** Gc ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Collector state |
| 02 | Collect an unreachable cycle |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 gc_example.py
```

## 🧠 Key Points

gc cyclic garbage handle karta hai. Collection timing implementation-dependent hai; resources ke liye explicit close/with use karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Do nodes ka cycle banao aur weak references se collection observe karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
