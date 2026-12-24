"""
🐍 Python Openai — Runnable Learning Lab

Run: python -X utf8 openai_example.py
Python: 3.11+

Topics:
01. Build a request and use an offline SDK transport
02. Production configuration checklist as data

Official Responses SDK shape use hoti hai; local-demo server model nahi, mocked identifier hai. Real API mein environment se key aur supported model lo. MockTransport request local handle karta hai.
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
# 01. BUILD A REQUEST AND USE AN OFFLINE SDK TRANSPORT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Build a request and use an offline SDK transport')
    import httpx
    from openai import OpenAI
    seen: list[str] = []
    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request.url.path)
        return httpx.Response(200, json={"id": "resp_local", "object": "response", "created_at": 0, "status": "completed", "error": None, "incomplete_details": None, "instructions": None, "max_output_tokens": None, "model": "local-demo", "output": [{"id": "msg_local", "type": "message", "role": "assistant", "status": "completed", "content": [{"type": "output_text", "text": "Hello from a local mock", "annotations": []}]}], "parallel_tool_calls": True, "previous_response_id": None, "reasoning": {"effort": None, "summary": None}, "store": False, "temperature": 1, "text": {"format": {"type": "text"}}, "tool_choice": "auto", "tools": [], "top_p": 1, "truncation": "disabled", "usage": None, "user": None, "metadata": {}})

    with OpenAI(api_key="local-demo-only", http_client=httpx.Client(transport=httpx.MockTransport(handler)), max_retries=0) as client:
        response = client.responses.create(model="local-demo", input="Say hello")
        print(response.output_text)
    print("Intercepted paths:", seen)


# ============================================================
# 02. PRODUCTION CONFIGURATION CHECKLIST AS DATA
# ============================================================

def demo_02() -> None:
    section('02 🧪 Production configuration checklist as data')
    import os
    configuration = {"api_key_variable": "OPENAI_API_KEY", "model_variable": "OPENAI_MODEL", "timeout_seconds": 20}
    print(configuration)
    print("Set an account-supported model explicitly for a real request.")
    print("This lab uses MockTransport, so no paid call is sent.")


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
        print("Install: python -m pip install openai httpx")
        raise SystemExit(1) from error
