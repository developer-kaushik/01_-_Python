# 🐍 Celery

> 🎯 **Goal:** Celery ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Execute a task eagerly in process |
| 02 | Task signatures without dispatch |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "celery"
```

## ▶️ Run

```powershell
python -X utf8 celery_example.py
```

## 🧠 Key Points

Eager mode local process mein execute karta hai; worker ya broker service required nahi. Distributed task behavior retries/idempotency separately design karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Immutable signatures aur chain ka local eager example add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.celeryq.dev/en/stable/userguide/testing.html)
