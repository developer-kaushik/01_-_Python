"""
🐍 Python Pytorch — Runnable Learning Lab

Run: python -X utf8 pytorch_example.py
Python: 3.11+

Topics:
01. Tensors and matrix multiplication
02. Automatic differentiation

Autograd differentiable operations ka graph track karta hai. Gradients accumulate hote hain; training loop mein reset karna zaroori hai. CPU-only data use hota hai.
"""

from __future__ import annotations


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. TENSORS AND MATRIX MULTIPLICATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Tensors and matrix multiplication')
    import torch
    tensor = torch.tensor([[1., 2.], [3., 4.]])
    print(tensor.shape)
    print(tensor @ tensor)


# ============================================================
# 02. AUTOMATIC DIFFERENTIATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Automatic differentiation')
    import torch
    value = torch.tensor(3., requires_grad=True)
    loss = value ** 2 + 2 * value
    loss.backward()
    print("Loss:", loss.item(), "Gradient:", value.grad.item())
    assert value.grad.item() == 8


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        # Report the actual missing module, including optional dependencies.
        print(f"Missing module: {error.name}")
        print("Install: python -m pip install torch")
        raise SystemExit(1) from error
