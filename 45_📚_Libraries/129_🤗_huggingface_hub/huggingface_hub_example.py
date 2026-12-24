"""
🐍 Python Huggingface Hub — Runnable Learning Lab

Run: python -X utf8 huggingface_hub_example.py
Python: 3.11+

Topics:
01. Validate identifiers locally
02. Parse a Hub repository URL without requesting it

Repo validation aur URL building offline hain. Example organization/model illustrative hai; download/upload nahi hota. CLI workflows ke liye hf use karo.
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
# 01. VALIDATE IDENTIFIERS LOCALLY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Validate identifiers locally')
    from huggingface_hub.utils import validate_repo_id, HFValidationError
    for identifier in ["organization/model", "invalid//model"]:
        try:
            validate_repo_id(identifier)
            print("Valid:", identifier)
        except HFValidationError as error:
            print("Invalid:", str(error))


# ============================================================
# 02. PARSE A HUB REPOSITORY URL WITHOUT REQUESTING IT
# ============================================================

def demo_02() -> None:
    section('02 🧪 Parse a Hub repository URL without requesting it')
    from huggingface_hub import HfApi, hf_hub_url
    api = HfApi()
    print("Endpoint:", api.endpoint)
    print(hf_hub_url(repo_id="organization/model", filename="config.json", revision="main"))
    print("CLI inspection: hf --help")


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
        print("Install: python -m pip install huggingface-hub")
        raise SystemExit(1) from error
