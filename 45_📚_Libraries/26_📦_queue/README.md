# 🐍 Queue

> 🎯 **Goal:** Queue ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | FIFO task tracking |
| 02 | Priority ordering |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 queue_example.py
```

## 🧠 Key Points

Queue thread-safe coordination deta hai. Har successful get ke liye task_done call karo. empty() concurrent synchronization guarantee nahi hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Worker thread aur sentinel ke saath producer/consumer example banao.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
