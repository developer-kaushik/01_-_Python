"""
🐍 Python Starlette — Runnable Learning Lab

Run: python -X utf8 starlette_example.py
Python: 3.11+

Topics:
01. ASGI endpoint and local client
02. Response headers and status

Starlette lightweight ASGI toolkit hai. TestClient in-process execution karta hai; async endpoints blocking I/O se bachao.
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
# 01. ASGI ENDPOINT AND LOCAL CLIENT
# ============================================================

def demo_01() -> None:
    section('01 🧪 ASGI endpoint and local client')
    from starlette.applications import Starlette
    from starlette.responses import JSONResponse
    from starlette.routing import Route
    from starlette.testclient import TestClient
    async def homepage(request):
        return JSONResponse({"language": "Python"})

    app = Starlette(routes=[Route("/", homepage)])
    with TestClient(app) as client:
        print(client.get("/").json())


# ============================================================
# 02. RESPONSE HEADERS AND STATUS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Response headers and status')
    from starlette.responses import JSONResponse
    response = JSONResponse({"accepted": True}, status_code=202, headers={"X-Lab": "Python"})
    print(response.status_code, dict(response.headers))
    print(response.body.decode())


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
        print("Install: python -m pip install starlette httpx")
        raise SystemExit(1) from error
