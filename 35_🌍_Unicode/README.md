# 🐍 Unicode

> 🎯 **Goal:** Unicode ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Code points bytes and text |
| 02 | Normalization |
| 03 | Character properties |
| 04 | Case folding and decoding errors |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 unicode.py
```

## 🧠 Key Points

str Unicode code points store karta hai; bytes encoded representation hain. len() user-perceived grapheme count guarantee nahi karta. File encoding explicit rakho.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

NFC-normalized case-insensitive username comparison function likho.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/reference/index.html)
