"""
🐍 Python Flask — Runnable Learning Lab

Run: python -X utf8 flask_example.py
Python: 3.11+

Topics:
01. Routes with the local test client
02. Query arguments and missing routes

Flask test client application ko locally invoke karta hai. Production server deployment development app.run se alag concern hai.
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
# 01. ROUTES WITH THE LOCAL TEST CLIENT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Routes with the local test client')
    from flask import Flask
    app = Flask(__name__)
    @app.get("/hello/<name>")
    def hello(name: str):
        return {"message": f"Hello {name}"}

    with app.test_client() as client:
        response = client.get("/hello/Kaushik")
        print(response.status_code, response.get_json())


# ============================================================
# 02. QUERY ARGUMENTS AND MISSING ROUTES
# ============================================================

def demo_02() -> None:
    section('02 🧪 Query arguments and missing routes')
    from flask import Flask, request
    app = Flask(__name__)
    @app.get("/search")
    def search():
        return {"query": request.args.get("q", "")}

    with app.test_client() as client:
        print(client.get("/search?q=python").get_json())
        print("Missing route:", client.get("/unknown").status_code)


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
        print("Install: python -m pip install flask")
        raise SystemExit(1) from error
