"""
🐍 Python Pyyaml — Runnable Learning Lab

Run: python -X utf8 pyyaml_example.py
Python: 3.11+

Topics:
01. Parse YAML safely
02. Serialize portable configuration

Untrusted configuration ke liye safe_load use karo. Loaded types validate karo; YAML implicit conversions expected values change kar sakti hain.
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
# 01. PARSE YAML SAFELY
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse YAML safely')
    import yaml
    source = "name: PythonLab\nfeatures:\n  - examples\n  - practice\nactive: true\n"
    data = yaml.safe_load(source)
    print(data)
    print(type(data["active"]).__name__)


# ============================================================
# 02. SERIALIZE PORTABLE CONFIGURATION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Serialize portable configuration')
    import yaml
    configuration = {"language": "Python", "levels": ["basic", "advanced"]}
    payload = yaml.safe_dump(configuration, sort_keys=False, allow_unicode=True)
    print(payload)
    assert yaml.safe_load(payload) == configuration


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
        print("Install: python -m pip install pyyaml")
        raise SystemExit(1) from error
