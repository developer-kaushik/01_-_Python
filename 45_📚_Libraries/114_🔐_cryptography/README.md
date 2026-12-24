# 🐍 Cryptography

> 🎯 **Goal:** Cryptography ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Authenticated symmetric encryption |
| 02 | Reject a token with a different key |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "cryptography"
```

## ▶️ Run

```powershell
python -X utf8 cryptography_example.py
```

## 🧠 Key Points

Fernet confidentiality aur integrity provide karta hai. Keys memory mein generate hoti hain aur print nahi hoti; real key storage separate design concern hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

TTL expiration aur invalid token behavior ke negative cases add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://cryptography.io/en/latest/fernet/)
