"""
🐍 Python Tensorflow — Runnable Learning Lab

Run: python -X utf8 tensorflow_example.py
Python: 3.11+

Topics:
01. Tensor operations
02. Gradient tape

GradientTape recorded tensor operations differentiate karta hai. TensorFlow platform/Python compatibility setup ke time check karo; models download nahi hote.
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
# 01. TENSOR OPERATIONS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Tensor operations')
    import tensorflow as tf
    values = tf.constant([[1., 2.], [3., 4.]])
    print(values.shape)
    print(tf.matmul(values, values).numpy())


# ============================================================
# 02. GRADIENT TAPE
# ============================================================

def demo_02() -> None:
    section('02 🧪 Gradient tape')
    import tensorflow as tf
    value = tf.Variable(3.)
    with tf.GradientTape() as tape:
        loss = value ** 2 + 2 * value
    gradient = tape.gradient(loss, value)
    print("Loss:", loss.numpy(), "Gradient:", gradient.numpy())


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
        print("Install: python -m pip install tensorflow")
        raise SystemExit(1) from error
