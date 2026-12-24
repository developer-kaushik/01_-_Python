"""
🐍 Python Kubernetes — Runnable Learning Lab

Run: python -X utf8 kubernetes_example.py
Python: 3.11+

Topics:
01. Build a Kubernetes Pod model
02. Serialize API models without a cluster

Typed API objects local hain. Kubeconfig load ya cluster mutation nahi hoti; real create calls credentials aur target context require karte hain.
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
# 01. BUILD A KUBERNETES POD MODEL
# ============================================================

def demo_01() -> None:
    section('01 🧪 Build a Kubernetes Pod model')
    from kubernetes import client
    container = client.V1Container(name="python", image="python:3.13-slim", command=["python", "-c", "print('hello')"])
    pod = client.V1Pod(api_version="v1", kind="Pod", metadata=client.V1ObjectMeta(name="python-learning"), spec=client.V1PodSpec(containers=[container], restart_policy="Never"))
    print(pod.metadata.name, pod.spec.containers[0].image)


# ============================================================
# 02. SERIALIZE API MODELS WITHOUT A CLUSTER
# ============================================================

def demo_02() -> None:
    section('02 🧪 Serialize API models without a cluster')
    from kubernetes import client
    metadata = client.V1ObjectMeta(name="learning", labels={"app": "python"})
    with client.ApiClient() as api:
        print(api.sanitize_for_serialization(metadata))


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
        print("Install: python -m pip install kubernetes")
        raise SystemExit(1) from error
