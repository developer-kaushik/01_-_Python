# 🐍 Pickle

> 🎯 **Goal:** Pickle ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Trusted object round trip |
| 02 | Shared references survive serialization |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 pickle_example.py
```

## 🧠 Key Points

Only trusted locally created bytes deserialize karo. Pickle arbitrary code execute kar sakta hai; portable external data ke liye JSON prefer karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Cyclic list pickle round trip karke identity preservation inspect karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
