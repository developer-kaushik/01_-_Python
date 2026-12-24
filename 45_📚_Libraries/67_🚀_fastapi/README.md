# 🐍 Fastapi

> 🎯 **Goal:** Fastapi ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Define typed routes and validation |
| 02 | Inspect generated OpenAPI schema |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "fastapi" "httpx"
```

## ▶️ Run

```powershell
python -X utf8 fastapi_example.py
```

## 🧠 Key Points

TestClient in-process app exercise karta hai; server port open nahi hota. FastAPI annotations se validation aur OpenAPI generate karta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

POST endpoint mein Pydantic request model aur invalid-body case add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://fastapi.tiangolo.com/tutorial/testing/)
