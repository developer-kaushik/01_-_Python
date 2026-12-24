# 🐍 Language Internals

> 🎯 **Goal:** Language Internals ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Source AST and code object |
| 02 | Bytecode inspection |
| 03 | Closures retain bindings |
| 04 | Function signature and binding |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

Standard library only — pip install ki zaroorat nahi hai.

## ▶️ Run

```powershell
python -X utf8 language_internals.py
```

## 🧠 Key Points

AST syntax structure hai; code object executable representation hai. Bytecode CPython/version-specific hai. Fixed demonstration source ke alawa exec input trust mat karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Ek comprehension ka AST aur disassembly inspect karke normal loop se compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.python.org/3.13/reference/index.html)
