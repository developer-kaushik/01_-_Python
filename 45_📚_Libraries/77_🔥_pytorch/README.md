# 🐍 Pytorch

> 🎯 **Goal:** Pytorch ko runnable examples ke saath samajhna, output predict karna aur khud experiment karna.

---

## 🗺️ Learning Map

| # | Concept |
|---:|---|
| 01 | Tensors and matrix multiplication |
| 02 | Automatic differentiation |

## ⚙️ Setup

Python **3.11+** use karo. Is folder mein terminal open karo.

```powershell
python -m pip install "torch"
```

## ▶️ Run

```powershell
python -X utf8 pytorch_example.py
```

## 🧠 Key Points

Autograd differentiable operations ka graph track karta hai. Gradients accumulate hote hain; training loop mein reset karna zaroori hai. CPU-only data use hota hai.

Har numbered section independent demonstration hai. Input values change karke output compare karo; `main()` saare demos run karta hai.

## 🏋️ Practice

Linear layer par one optimization step run karo.

Pehle output predict karo, phir run karo aur apni explanation likho.

## 📚 Reference

[Official documentation](https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)
