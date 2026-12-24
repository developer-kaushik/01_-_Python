"""
🐍 Python Apscheduler — Runnable Learning Lab

Run: python -X utf8 apscheduler_example.py
Python: 3.11+

Topics:
01. Cron trigger without starting a scheduler
02. Register a pending job

Example APScheduler 3.x API target karta hai. Install command version range pin karta hai. Scheduler start nahi hota; persistent jobs create nahi hote.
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
# 01. CRON TRIGGER WITHOUT STARTING A SCHEDULER
# ============================================================

def demo_01() -> None:
    section('01 🧪 Cron trigger without starting a scheduler')
    from datetime import datetime, timezone
    from apscheduler.triggers.cron import CronTrigger
    trigger = CronTrigger(hour=9, minute=0, timezone="Asia/Kolkata")
    next_run = trigger.get_next_fire_time(None, datetime(2026, 1, 1, tzinfo=timezone.utc))
    print("Next scheduled time:", next_run)


# ============================================================
# 02. REGISTER A PENDING JOB
# ============================================================

def demo_02() -> None:
    section('02 🧪 Register a pending job')
    from apscheduler.schedulers.background import BackgroundScheduler
    scheduler = BackgroundScheduler(timezone="Asia/Kolkata")
    job = scheduler.add_job(print, "interval", seconds=60, args=["Practice Python"], id="practice")
    print(job.id, str(job.trigger), "Scheduler running:", scheduler.running)
    # Scheduler isn't started, so this lab leaves no background job running.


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
        print('Install: python -m pip install "apscheduler>=3.10,<4"')
        raise SystemExit(1) from error
