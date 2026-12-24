# 🐍 Doctest

> 🎯 **Goal:** Doctest ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Executable documentation |
| 02 | Direct docstring inspection |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 doctest_example.py
```

## 🧠 Key Points

Doctest examples expected textual output compare karte hain. Nondeterministic repr, timing aur unordered output ko avoid karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Invalid input raise karne wala doctest example add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/library/index.html)
