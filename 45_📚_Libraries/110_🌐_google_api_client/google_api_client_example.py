"""
🐍 Python Google Api Client — Runnable Learning Lab

Run: python -X utf8 google_api_client_example.py
Python: 3.11+

Topics:
01. Construct a request with a local discovery document
02. Media payload without upload

Discovery schema local hai; build_from_document discovery download avoid karta hai. request.execute() aur media upload call nahi hote.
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
# 01. CONSTRUCT A REQUEST WITH A LOCAL DISCOVERY DOCUMENT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Construct a request with a local discovery document')
    from googleapiclient.discovery import build_from_document
    import json
    document = {"kind": "discovery#restDescription", "name": "learning", "version": "v1", "rootUrl": "https://example.com/", "servicePath": "", "batchPath": "batch", "schemas": {}, "resources": {"lessons": {"methods": {"list": {"id": "learning.lessons.list", "path": "lessons", "httpMethod": "GET", "parameters": {}}}}}}
    service = build_from_document(json.dumps(document))
    request = service.lessons().list()
    print(request.method, request.uri)


# ============================================================
# 02. MEDIA PAYLOAD WITHOUT UPLOAD
# ============================================================

def demo_02() -> None:
    section('02 🧪 Media payload without upload')
    from googleapiclient.http import MediaIoBaseUpload
    import io
    media = MediaIoBaseUpload(io.BytesIO(b"Python notes"), mimetype="text/plain", resumable=True)
    print(media.mimetype(), media.size(), media.resumable())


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
        print("Install: python -m pip install google-api-python-client")
        raise SystemExit(1) from error
