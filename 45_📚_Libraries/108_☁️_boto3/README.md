# 🐍 Boto3

> 🎯 **Goal:** Boto3 ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Stub an S3 response without AWS access |
| 02 | Inspect service operations |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "boto3"
```

## ▶️ Run

```powershell
python -X utf8 boto3_example.py
```

## 🧠 Key Points

Dummy credentials metadata lookup avoid karte hain; Stubber AWS request intercept karta hai. Demo real bucket create ya access nahi karta.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

NoSuchBucket stubbed error add karke ClientError handle karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://botocore.amazonaws.com/v1/documentation/api/latest/reference/stubber.html)
