# 🐍 Object Finalization

> 🎯 **Goal:** Object Finalization ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Explicit resource lifetime |
| 02 | Finalizer can be invoked deterministically |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 object_finalization.py
```

## 🧠 Key Points

__del__ timing par resource cleanup depend mat karo. with ya explicit close deterministic lifetime deta hai; finalizer fallback hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Resource.close() idempotent banao aur exception ke baad closed state check karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3/tutorial/classes.html)
