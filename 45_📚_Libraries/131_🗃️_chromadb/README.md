# 🐍 Chromadb

> 🎯 **Goal:** Chromadb ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | In-memory vector collection with explicit embeddings |
| 02 | Metadata filters |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "chromadb"
```

## ▶️ Run

```powershell
python -X utf8 chromadb_example.py
```

## 🧠 Key Points

Explicit embeddings default model downloads avoid karte hain. EphemeralClient local in-memory storage use karta hai; library telemetry explicitly disabled hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Same metadata filter ke saath nearest neighbor query combine karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.trychroma.com/docs/collections/add-data)
