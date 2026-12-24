# 🐍 Pytest Asyncio

> 🎯 **Goal:** Pytest Asyncio ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Async test case using the plugin |
| 02 | Plugin identity |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "pytest-asyncio" "pytest"
```

## ▶️ Run

```powershell
python -X utf8 pytest_asyncio_example.py
```

## 🧠 Key Points

pytest.mark.asyncio async test ko event loop mein run karta hai. Plugin auto-loading enabled hona chahiye; tests temporary directory mein hain.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Concurrent tasks aur cancellation behavior ke async tests add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://pytest-asyncio.readthedocs.io/en/stable/)
