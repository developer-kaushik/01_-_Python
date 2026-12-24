# 🐍 Advanced Language Problems

> 🎯 **Goal:** Advanced Language Problems ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Least recently used cache |
| 02 | Breadth first shortest path |
| 03 | Dynamic programming coin change |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 advanced_language_problems.py
```

## 🧠 Key Points

LRU OrderedDict operations average O(1) hain; BFS unweighted graphs par shortest path find karta hai. Coin change time O(amount × coin count), space O(amount).

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

BFS mein parent map use karke repeated path copying remove karo; LRU missing-key policy design karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/reference/index.html)
