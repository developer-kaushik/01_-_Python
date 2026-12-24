# 🐍 Method Resolution

> 🎯 **Goal:** Method Resolution ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Find the defining class |
| 02 | Instance shadowing of ordinary methods |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 method_resolution.py
```

## 🧠 Key Points

Ordinary method lookup MRO ke first definition ko use karta hai, lekin instance attribute non-data descriptors ko shadow kar sakta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Leaf.action override karo aur super() se previous result extend karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3/tutorial/classes.html)
