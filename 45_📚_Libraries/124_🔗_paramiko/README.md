# 🐍 Paramiko

> 🎯 **Goal:** Paramiko ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Generate a temporary public key |
| 02 | Configure strict host-key checking without connecting |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "paramiko"
```

## ▶️ Run

```powershell
python -X utf8 paramiko_example.py
```

## 🧠 Key Points

No SSH connection is opened. RejectPolicy unknown hosts reject karta hai; real trusted host keys provision karo. Private key print/save nahi hoti.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Known-host verification aur authentication ko separate security steps ke roop mein explain karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://docs.paramiko.org/en/stable/api/client.html)
