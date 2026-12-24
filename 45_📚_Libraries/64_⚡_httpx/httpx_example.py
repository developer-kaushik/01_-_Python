"""
🐍 Python Httpx — Runnable Learning Lab

Run: python -X utf8 httpx_example.py
Python: 3.11+

Topics:
01. Mock transport and synchronous client
02. Async client with the same offline transport

MockTransport local handler invoke karta hai; network request nahi hoti. Client context connection resources close karta hai.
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
# 01. MOCK TRANSPORT AND SYNCHRONOUS CLIENT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Mock transport and synchronous client')
    import httpx
    def handle(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"path": request.url.path, "ok": True})

    with httpx.Client(transport=httpx.MockTransport(handle), base_url="https://example.com", timeout=5) as client:
        response = client.get("/learn")
        response.raise_for_status()
        print(response.json())


# ============================================================
# 02. ASYNC CLIENT WITH THE SAME OFFLINE TRANSPORT
# ============================================================

def demo_02() -> None:
    section('02 🧪 Async client with the same offline transport')
    import asyncio
    import httpx
    async def run() -> None:
        transport = httpx.MockTransport(lambda request: httpx.Response(200, json={"async": True}))
        async with httpx.AsyncClient(transport=transport) as client:
            response = await client.get("https://example.com")
            print(response.json())

    asyncio.run(run())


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
        print("Install: python -m pip install httpx")
        raise SystemExit(1) from error
