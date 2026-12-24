"""
🐍 Python Boto3 — Runnable Learning Lab

Run: python -X utf8 boto3_example.py
Python: 3.11+

Topics:
01. Stub an S3 response without AWS access
02. Inspect service operations

Dummy credentials metadata lookup avoid karte hain; Stubber AWS request intercept karta hai. Demo real bucket create ya access nahi karta.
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
# 01. STUB AN S3 RESPONSE WITHOUT AWS ACCESS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Stub an S3 response without AWS access')
    import boto3
    from botocore.stub import Stubber
    session = boto3.Session(aws_access_key_id="local-demo", aws_secret_access_key="local-demo", region_name="us-east-1")
    client = session.client("s3")
    try:
        with Stubber(client) as stubber:
            stubber.add_response("list_buckets", {"Buckets": [{"Name": "learning-bucket"}]}, {})
            print(client.list_buckets()["Buckets"])
            stubber.assert_no_pending_responses()
    finally:
        client.close()


# ============================================================
# 02. INSPECT SERVICE OPERATIONS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Inspect service operations')
    import boto3
    session = boto3.Session(aws_access_key_id="local-demo", aws_secret_access_key="local-demo", region_name="us-east-1")
    client = session.client("s3")
    try:
        print("Service:", client.meta.service_model.service_name)
        print("Supports ListObjectsV2:", "ListObjectsV2" in client.meta.service_model.operation_names)
    finally:
        client.close()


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
        print("Install: python -m pip install boto3")
        raise SystemExit(1) from error
