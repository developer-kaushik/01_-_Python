# 🐍 Tokenizers

> 🎯 **Goal:** Tokenizers ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Train a tokenizer on local strings |
| 02 | Serialize and restore tokenizer configuration |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "tokenizers"
```

## ▶️ Run

```powershell
python -X utf8 tokenizers_example.py
```

## 🧠 Key Points

Tokenizer vocabulary local corpus se learn hoti hai. Token ids specific vocabulary ke meaningful hain; different models ke token ids interchangeable nahi.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Whitespace pre-tokenizer ke saath punctuation aur unknown words compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://huggingface.co/docs/tokenizers/quicktour)
