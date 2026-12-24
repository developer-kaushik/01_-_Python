# 🐍 Bcrypt

> 🎯 **Goal:** Bcrypt ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Hash and verify a password |
| 02 | Salt makes repeated hashes different |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "bcrypt"
```

## ▶️ Run

```powershell
python -X utf8 bcrypt_example.py
```

## 🧠 Key Points

rounds=4 sirf fast learning demo ke liye hai; production cost separately calibrate karo. bcrypt input byte length restrictions ko account karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

UTF-8 password byte length validate karo aur production cost benchmark karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://github.com/pyca/bcrypt)
