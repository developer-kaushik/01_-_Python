# 🐍 Hypothesis

> 🎯 **Goal:** Hypothesis ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Property based testing |
| 02 | Test arithmetic invariants |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "hypothesis"
```

## ▶️ Run

```powershell
python -X utf8 hypothesis_example.py
```

## 🧠 Key Points

Hypothesis generated inputs se invariants exercise karta hai aur failures shrink karta hai. Example database disabled hai taaki files create na hon.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Sorting idempotence aur length preservation ki properties add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://hypothesis.readthedocs.io/en/latest/quickstart.html)
