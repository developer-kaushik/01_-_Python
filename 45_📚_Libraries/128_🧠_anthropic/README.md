# 🐍 Anthropic

> 🎯 **Goal:** Anthropic ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Offline Messages API response |
| 02 | Prepare a portable conversation |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "anthropic" "httpx"
```

## ▶️ Run

```powershell
python -X utf8 anthropic_example.py
```

## 🧠 Key Points

Dummy model aur key local mock ke liye hain. Real API ke liye account-supported model aur environment credentials configure karo; demo paid requests nahi karta.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Mock rate-limit response add karke retry policy test karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.anthropic.com/en/api/client-sdks)
