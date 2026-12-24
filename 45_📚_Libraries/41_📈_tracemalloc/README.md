# 🐍 Tracemalloc

> 🎯 **Goal:** Tracemalloc ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Track current and peak allocations |
| 02 | Compare allocation snapshots |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 tracemalloc_example.py
```

## 🧠 Key Points

tracemalloc traced Python allocations measure karta hai, total process RSS ya har native allocation nahi.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Allocation release ke pehle aur baad snapshots compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
