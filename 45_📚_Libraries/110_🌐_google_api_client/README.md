# 🐍 Google Api Client

> 🎯 **Goal:** Google Api Client ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Construct a request with a local discovery document |
| 02 | Media payload without upload |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "google-api-python-client"
```

## ▶️ Run

```powershell
python -X utf8 google_api_client_example.py
```

## 🧠 Key Points

Discovery schema local hai; build_from_document discovery download avoid karta hai. request.execute() aur media upload call nahi hote.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Local discovery schema mein optional query parameter add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://googleapis.github.io/google-api-python-client/docs/epy/googleapiclient.discovery-module.html)
