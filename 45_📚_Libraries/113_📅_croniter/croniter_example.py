"""
🐍 Python Croniter — Runnable Learning Lab

Run: python -X utf8 croniter_example.py
Python: 3.11+

Topics:
01. Generate future cron times
02. Validate cron expressions

Cron expression time pattern hai, running scheduler nahi. Timezone-aware base use karo; Windows par IANA timezone data missing ho to tzdata install karo.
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
# 01. GENERATE FUTURE CRON TIMES
# ============================================================

def demo_01() -> None:
    section('01 🧪 Generate future cron times')
    from datetime import datetime
    from zoneinfo import ZoneInfo
    from croniter import croniter
    base = datetime(2026, 1, 1, 8, 0, tzinfo=ZoneInfo("Asia/Kolkata"))
    iterator = croniter("0 9 * * 1-5", base)
    for _ in range(3):
        print(iterator.get_next(datetime))


# ============================================================
# 02. VALIDATE CRON EXPRESSIONS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Validate cron expressions')
    from croniter import croniter
    for expression in ["*/15 * * * *", "0 9 * * 1-5", "invalid"]:
        print(expression, croniter.is_valid(expression))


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
        print("Install: python -m pip install croniter tzdata")
        raise SystemExit(1) from error
