# 🐍 Sqlite3

> 🎯 **Goal:** Sqlite3 ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Schema and parameterized inserts |
| 02 | Parameter binding for untrusted text |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 sqlite3_example.py
```

## 🧠 Key Points

SQL values ko parameters se bind karo, string formatting se nahi. Connection context transactions manage karta hai; close separately required hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Transaction rollback example aur aggregate AVG query add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
