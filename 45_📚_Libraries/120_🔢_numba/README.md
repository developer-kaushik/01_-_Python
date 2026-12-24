# 🐍 Numba

> 🎯 **Goal:** Numba ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | JIT compile a numeric loop |
| 02 | Compare against NumPy |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "numba" "numpy"
```

## ▶️ Run

```powershell
python -X utf8 numba_example.py
```

## 🧠 Key Points

First call compile overhead include karta hai. Warm-up ke baad benchmark karo; Numba supported numeric types/subset par strongest hai. cache disabled hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Different dtypes use karke compiled signatures compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://numba.readthedocs.io/en/stable/user/5minguide.html)
