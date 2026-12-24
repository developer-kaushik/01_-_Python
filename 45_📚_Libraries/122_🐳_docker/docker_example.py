"""
🐍 Python Docker — Runnable Learning Lab

Run: python -X utf8 docker_example.py
Python: 3.11+

Topics:
01. Parse a container reference
02. Prepare resource and mount configuration

Docker SDK local configuration prepare karta hai; daemon connect, image pull ya container start nahi hota.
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
# 01. PARSE A CONTAINER REFERENCE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse a container reference')
    from docker.utils import parse_repository_tag
    repository, tag = parse_repository_tag("python:3.13-slim")
    print(repository, tag)


# ============================================================
# 02. PREPARE RESOURCE AND MOUNT CONFIGURATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Prepare resource and mount configuration')
    from docker.types import Mount, LogConfig
    mount = Mount(target="/data", source="learning-data", type="volume", read_only=True)
    logging = LogConfig(type="json-file", config={"max-size": "1m", "max-file": "2"})
    print(dict(mount))
    print(dict(logging))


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
        print("Install: python -m pip install docker")
        raise SystemExit(1) from error
