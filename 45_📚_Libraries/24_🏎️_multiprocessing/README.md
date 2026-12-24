# 🐍 Multiprocessing

> 🎯 **Goal:** Multiprocessing ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Spawn-safe process pool |
| 02 | Process metadata |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 multiprocessing_example.py
```

## 🧠 Key Points

Windows spawn ke liye worker module scope aur main guard zaroori hain. Process arguments/results pickle-compatible hone chahiye.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Pool map se cubes calculate karo; thread pool ke saath startup overhead compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
