# 🐍 Faiss

> 🎯 **Goal:** Faiss ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Exact nearest neighbor search |
| 02 | Cosine similarity through normalized inner products |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "faiss-cpu" "numpy"
```

## ▶️ Run

```powershell
python -X utf8 faiss_example.py
```

## 🧠 Key Points

FAISS float32 vectors expect karta hai. L2 search squared distances return karta hai; normalized inner product cosine similarity represent karta hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Index dimension mismatch handle karo aur duplicate vectors ke ties inspect karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://github.com/facebookresearch/faiss/wiki/Getting-started)
