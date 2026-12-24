# 🐍 Pymongo

> 🎯 **Goal:** Pymongo ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | BSON round trip and object identifiers |
| 02 | Build local query and update documents |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "pymongo"
```

## ▶️ Run

```powershell
python -X utf8 pymongo_example.py
```

## 🧠 Key Points

BSON MongoDB binary document format hai. Demo client/server connect nahi karta. ObjectId creation order strict global event ordering guarantee nahi deta.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Datetime aur nested values ka BSON round trip compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://www.mongodb.com/docs/languages/python/pymongo-driver/current/)
