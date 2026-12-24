# 🐍 Kubernetes

> 🎯 **Goal:** Kubernetes ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Build a Kubernetes Pod model |
| 02 | Serialize API models without a cluster |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "kubernetes"
```

## ▶️ Run

```powershell
python -X utf8 kubernetes_example.py
```

## 🧠 Key Points

Typed API objects local hain. Kubeconfig load ya cluster mutation nahi hoti; real create calls credentials aur target context require karte hain.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Container resource requests/limits aur environment variables add karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://github.com/kubernetes-client/python)
