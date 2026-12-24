"""
🐍 Python Tokenizers — Runnable Learning Lab

Run: python -X utf8 tokenizers_example.py
Python: 3.11+

Topics:
01. Train a tokenizer on local strings
02. Serialize and restore tokenizer configuration

Tokenizer vocabulary local corpus se learn hoti hai. Token ids specific vocabulary ke meaningful hain; different models ke token ids interchangeable nahi.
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
# 01. TRAIN A TOKENIZER ON LOCAL STRINGS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Train a tokenizer on local strings')
    from tokenizers import Tokenizer
    from tokenizers.models import WordLevel
    from tokenizers.pre_tokenizers import Whitespace
    from tokenizers.trainers import WordLevelTrainer
    tokenizer = Tokenizer(WordLevel(unk_token="[UNK]"))
    tokenizer.pre_tokenizer = Whitespace()
    tokenizer.train_from_iterator(["Python is fun", "Python is readable"], WordLevelTrainer(special_tokens=["[UNK]"]))
    encoded = tokenizer.encode("Python is fun")
    print(encoded.tokens, encoded.ids)


# ============================================================
# 02. SERIALIZE AND RESTORE TOKENIZER CONFIGURATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Serialize and restore tokenizer configuration')
    from tokenizers import Tokenizer
    from tokenizers.models import WordLevel
    tokenizer = Tokenizer(WordLevel({"[UNK]": 0, "Python": 1}, unk_token="[UNK]"))
    restored = Tokenizer.from_str(tokenizer.to_str())
    print(restored.encode("Python").ids)
    print(restored.encode("unknown").tokens)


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
        print("Install: python -m pip install tokenizers")
        raise SystemExit(1) from error
