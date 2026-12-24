# 🐍 Langgraph

> 🎯 **Goal:** Langgraph ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Build a typed state graph |
| 02 | Conditional routing without any LLM |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "langgraph"
```

## ▶️ Run

```powershell
python -X utf8 langgraph_example.py
```

## 🧠 Key Points

StateGraph state updates nodes se merge karta hai. Routing pure local functions se hoti hai; model request ya external service nahi.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

State mein attempts counter aur bounded retry loop add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.langchain.com/oss/python/langgraph/graph-api)
