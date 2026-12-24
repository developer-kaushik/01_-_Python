# 🐍 Orjson

> 🎯 **Goal:** Orjson ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Fast bytes-oriented JSON serialization |
| 02 | Datetime and sorted pretty output |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "orjson"
```

## ▶️ Run

```powershell
python -X utf8 orjson_example.py
```

## 🧠 Key Points

orjson.dumps bytes return karta hai, stdlib json.dumps str. JSON round trip datetime ko string bana deta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Unsupported custom type ke liye default serializer implement karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://github.com/ijl/orjson)
