# 🐍 Croniter

> 🎯 **Goal:** Croniter ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Generate future cron times |
| 02 | Validate cron expressions |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "croniter" "tzdata"
```

## ▶️ Run

```powershell
python -X utf8 croniter_example.py
```

## 🧠 Key Points

Cron expression time pattern hai, running scheduler nahi. Timezone-aware base use karo; Windows par IANA timezone data missing ho to tzdata install karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Every-15-minute schedule ke next five occurrences calculate karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://github.com/pallets-eco/croniter)
