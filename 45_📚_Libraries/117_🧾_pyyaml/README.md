# 🐍 Pyyaml

> 🎯 **Goal:** Pyyaml ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Parse YAML safely |
| 02 | Serialize portable configuration |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "pyyaml"
```

## ▶️ Run

```powershell
python -X utf8 pyyaml_example.py
```

## 🧠 Key Points

Untrusted configuration ke liye safe_load use karo. Loaded types validate karo; YAML implicit conversions expected values change kar sakti hain.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Missing fields aur wrong data types reject karne wala config validator likho.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://pyyaml.org/wiki/PyYAMLDocumentation)
