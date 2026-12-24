# 🐍 Cython

> 🎯 **Goal:** Cython ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Pure Python mode with typed values |
| 02 | Annotation does not mean compilation |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "cython"
```

## ▶️ Run

```powershell
python -X utf8 cython_example.py
```

## 🧠 Key Points

Cython pure-Python syntax interpreted mode mein run hoti hai; speedups ke liye extension compile karna zaroori hai. C integer overflow semantics Python ints se differ kar sakti hain.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Local copy ka compiled extension build karke timing compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://cython.readthedocs.io/en/latest/src/tutorial/pure.html)
