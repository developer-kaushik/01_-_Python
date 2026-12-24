"""
🐍 Python Fastapi — Runnable Learning Lab

Run: python -X utf8 fastapi_example.py
Python: 3.11+

Topics:
01. Define typed routes and validation
02. Inspect generated OpenAPI schema

TestClient in-process app exercise karta hai; server port open nahi hota. FastAPI annotations se validation aur OpenAPI generate karta hai.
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
# 01. DEFINE TYPED ROUTES AND VALIDATION
# ============================================================

def demo_01() -> None:
    section('01 🧪 Define typed routes and validation')
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    app = FastAPI()
    @app.get("/square/{value}")
    def square(value: int):
        return {"value": value, "square": value ** 2}

    with TestClient(app) as client:
        print(client.get("/square/5").json())
        print("Invalid input:", client.get("/square/not-an-int").status_code)


# ============================================================
# 02. INSPECT GENERATED OPENAPI SCHEMA
# ============================================================

def demo_02() -> None:
    section('02 🧪 Inspect generated OpenAPI schema')
    from fastapi import FastAPI
    app = FastAPI(title="Python Learning API")
    @app.get("/health")
    def health():
        return {"ok": True}

    schema = app.openapi()
    print(schema["info"])
    print(list(schema["paths"]))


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
        print("Install: python -m pip install fastapi httpx")
        raise SystemExit(1) from error
