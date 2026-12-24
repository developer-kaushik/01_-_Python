# 🐍 Psycopg

> 🎯 **Goal:** Psycopg ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Compose identifiers separately from values |
| 02 | Parse a connection string locally |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "psycopg[binary]"
```

## ▶️ Run

```powershell
python -X utf8 psycopg_example.py
```

## 🧠 Key Points

Demo PostgreSQL connect nahi karta. Identifiers sql.Identifier se quote karo; runtime values %s placeholders se bind karo. Real credentials source mein mat rakho.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

INSERT query compose karo aur placeholders ko values se separate rakho.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://www.psycopg.org/psycopg3/docs/basic/params.html)
