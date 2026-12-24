"""
🐍 Python Python Dotenv — Runnable Learning Lab

Run: python -X utf8 python_dotenv_example.py
Python: 3.11+

Topics:
01. Parse environment configuration from a stream
02. Interpolation and explicit type conversion

dotenv_values environment mutate nahi karta aur values strings hoti hain. Actual secret values print ya commit mat karo; demo mein secrets nahi hain.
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
# 01. PARSE ENVIRONMENT CONFIGURATION FROM A STREAM
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse environment configuration from a stream')
    import io
    from dotenv import dotenv_values
    configuration = dotenv_values(stream=io.StringIO("APP_NAME=PythonLab\nDEBUG=false\nPORT=8000\n"))
    print(configuration)
    print("Port:", int(configuration["PORT"]))


# ============================================================
# 02. INTERPOLATION AND EXPLICIT TYPE CONVERSION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Interpolation and explicit type conversion')
    import io
    from dotenv import dotenv_values
    configuration = dotenv_values(stream=io.StringIO("DOMAIN=example.com\nURL=https://${DOMAIN}/learn\nENABLED=true\n"))
    print(configuration["URL"])
    print(configuration["ENABLED"].lower() == "true")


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
        print("Install: python -m pip install python-dotenv")
        raise SystemExit(1) from error
