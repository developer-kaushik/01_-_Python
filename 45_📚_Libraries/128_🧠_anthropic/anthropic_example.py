"""
🐍 Python Anthropic — Runnable Learning Lab

Run: python -X utf8 anthropic_example.py
Python: 3.11+

Topics:
01. Offline Messages API response
02. Prepare a portable conversation

Dummy model aur key local mock ke liye hain. Real API ke liye account-supported model aur environment credentials configure karo; demo paid requests nahi karta.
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
# 01. OFFLINE MESSAGES API RESPONSE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Offline Messages API response')
    import httpx
    from anthropic import Anthropic
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"id": "msg_local", "type": "message", "role": "assistant", "model": "local-demo", "content": [{"type": "text", "text": "Hello from local mock"}], "stop_reason": "end_turn", "stop_sequence": None, "usage": {"input_tokens": 3, "output_tokens": 4}})

    with Anthropic(api_key="local-demo-only", http_client=httpx.Client(transport=httpx.MockTransport(handler)), max_retries=0) as client:
        response = client.messages.create(model="local-demo", max_tokens=32, messages=[{"role": "user", "content": "Hello"}])
        print(response.content[0].text)
        print(response.usage)


# ============================================================
# 02. PREPARE A PORTABLE CONVERSATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Prepare a portable conversation')
    messages = [{"role": "user", "content": "Explain Python generators briefly"}]
    configuration = {"key_variable": "ANTHROPIC_API_KEY", "model_variable": "ANTHROPIC_MODEL", "max_tokens": 128}
    print(messages, configuration)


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
        print("Install: python -m pip install anthropic httpx")
        raise SystemExit(1) from error
