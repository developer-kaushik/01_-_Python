# 🐍 Redis

> 🎯 **Goal:** Redis ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Encode Redis protocol locally |
| 02 | Build a transaction without executing |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "redis"
```

## ▶️ Run

```powershell
python -X utf8 redis_example.py
```

## 🧠 Key Points

Commands queue/serialize hote hain; execute nahi hota aur server required nahi. Redis API internals vary kar sakte hain; production code public client methods use kare.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Pipeline mein increment aur expiry add karke queued command count inspect karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://redis.readthedocs.io/en/stable/examples/pipeline_examples.html)
