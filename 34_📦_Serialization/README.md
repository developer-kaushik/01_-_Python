# 🐍 Serialization

> 🎯 **Goal:** Serialization ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | JSON round trip |
| 02 | CSV with quoting |
| 03 | Dataclasses to portable dictionaries |
| 04 | Binary encoding and trusted pickle |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 serialization.py
```

## 🧠 Key Points

JSON portable data format hai; tuples JSON arrays ban jaate hain. Base64 encoding encryption nahi. Untrusted pickle load karna code execute kar sakta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Missing fields aur invalid JSON ke errors handle karke Student import function likho.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/reference/index.html)
