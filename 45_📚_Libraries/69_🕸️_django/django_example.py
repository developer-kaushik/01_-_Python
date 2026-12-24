"""
🐍 Python Django — Runnable Learning Lab

Run: python -X utf8 django_example.py
Python: 3.11+

Topics:
01. Configure a standalone Django environment
02. Render templates and call a view locally

Standalone lab minimal settings configure karta hai. Template autoescaping visible hai. Demo database ya server start nahi karta; production SECRET_KEY environment se lo.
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
# 01. CONFIGURE A STANDALONE DJANGO ENVIRONMENT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Configure a standalone Django environment')
    from django.conf import settings
    import django
    if not settings.configured:
        settings.configure(SECRET_KEY="local-learning-only", DEFAULT_CHARSET="utf-8", INSTALLED_APPS=[])
    django.setup()
    print("Django:", django.get_version())


# ============================================================
# 02. RENDER TEMPLATES AND CALL A VIEW LOCALLY
# ============================================================

def demo_02() -> None:
    section('02 🧪 Render templates and call a view locally')
    from django.template import Engine, Context
    from django.http import JsonResponse
    from django.test import RequestFactory
    template = Engine().from_string("Hello {{ name }}")
    print(template.render(Context({"name": "<Python>"})))
    def view(request):
        return JsonResponse({"method": request.method, "ok": True})

    response = view(RequestFactory().get("/health"))
    print(response.status_code, response.content.decode())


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
        print("Install: python -m pip install django")
        raise SystemExit(1) from error
