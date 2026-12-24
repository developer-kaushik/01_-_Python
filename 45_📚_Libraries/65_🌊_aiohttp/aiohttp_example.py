"""
🐍 Python Aiohttp — Runnable Learning Lab

Run: python -X utf8 aiohttp_example.py
Python: 3.11+

Topics:
01. Parse headers and configure timeouts
02. Create and close a session without sending

ClientSession ko reuse aur async context manager se close karo. Network I/O ke liye async with session.get(url) aur response.raise_for_status() use karo.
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
# 01. PARSE HEADERS AND CONFIGURE TIMEOUTS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse headers and configure timeouts')
    from aiohttp import ClientTimeout
    from multidict import CIMultiDict
    headers = CIMultiDict({"Content-Type": "application/json"})
    print(headers["content-type"])
    timeout = ClientTimeout(total=5, connect=2)
    print("Timeouts:", timeout.total, timeout.connect)


# ============================================================
# 02. CREATE AND CLOSE A SESSION WITHOUT SENDING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Create and close a session without sending')
    import asyncio
    from aiohttp import ClientSession, ClientTimeout
    async def run() -> None:
        async with ClientSession(timeout=ClientTimeout(total=5)) as session:
            print("Inside closed:", session.closed)
        print("Outside closed:", session.closed)

    asyncio.run(run())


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
        print("Install: python -m pip install aiohttp")
        raise SystemExit(1) from error
