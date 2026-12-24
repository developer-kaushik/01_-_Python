"""
🐍 Python Urllib3 — Runnable Learning Lab

Run: python -X utf8 urllib3_example.py
Python: 3.11+

Topics:
01. Parse URLs and encode request bodies
02. Timeout and retry policy

Demo policy aur body prepare karta hai; requests send nahi hoti. Retries idempotency aur server semantics ke according configure karo.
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
# 01. PARSE URLS AND ENCODE REQUEST BODIES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse URLs and encode request bodies')
    from urllib3.util import parse_url
    from urllib3.filepost import encode_multipart_formdata
    print(parse_url("https://example.com:443/search?q=python"))
    body, content_type = encode_multipart_formdata({"name": "Kaushik"}, boundary="learning-lab")
    print(content_type)
    print(body.decode("utf-8"))


# ============================================================
# 02. TIMEOUT AND RETRY POLICY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Timeout and retry policy')
    from urllib3.util import Timeout, Retry
    timeout = Timeout(connect=2, read=5)
    retry = Retry(total=2, backoff_factor=0.2, status_forcelist=[429, 503], allowed_methods={"GET"})
    print(timeout)
    print("Retries:", retry.total, "Methods:", retry.allowed_methods)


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
        print("Install: python -m pip install urllib3")
        raise SystemExit(1) from error
