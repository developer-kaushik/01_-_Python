# 🐍 Starlette

> 🎯 **Goal:** Starlette ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | ASGI endpoint and local client |
| 02 | Response headers and status |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "starlette" "httpx"
```

## ▶️ Run

```powershell
python -X utf8 starlette_example.py
```

## 🧠 Key Points

Starlette lightweight ASGI toolkit hai. TestClient in-process execution karta hai; async endpoints blocking I/O se bachao.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Path parameter aur 404 case add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://www.starlette.io/testclient/)
