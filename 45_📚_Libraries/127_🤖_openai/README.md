# 🐍 Openai

> 🎯 **Goal:** Openai ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Build a request and use an offline SDK transport |
| 02 | Production configuration checklist as data |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "openai" "httpx"
```

## ▶️ Run

```powershell
python -X utf8 openai_example.py
```

## 🧠 Key Points

Official Responses SDK shape use hoti hai; local-demo server model nahi, mocked identifier hai. Real API mein environment se key aur supported model lo. MockTransport request local handle karta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Mock error response add karke APIStatusError handle karo aur request payload inspect karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://developers.openai.com/api/docs/libraries)
