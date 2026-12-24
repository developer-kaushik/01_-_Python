# 🐍 Kombu

> 🎯 **Goal:** Kombu ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | In-memory message publishing and consumption |
| 02 | Declare routing objects locally |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "kombu"
```

## ▶️ Run

```powershell
python -X utf8 kombu_example.py
```

## 🧠 Key Points

Memory transport sirf current process ke liye hai; durable distributed broker nahi. Successful processing ke baad message ack karo.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Two routing keys aur queues se message routing compare karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.celeryq.dev/projects/kombu/en/stable/introduction.html)
