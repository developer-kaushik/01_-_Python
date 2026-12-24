"""
🔤 Python Keywords — Complete Practice
======================================

Major Python keywords covered with practical examples.

🔀 Control Flow:
if, elif, else, for, while, break, continue, match, case

⚙️ Definitions:
def, class, lambda, async, await, yield

🚨 Exceptions:
try, except, finally, raise, assert

📦 Imports:
import, from, as

🧠 Logic / Identity:
and, or, not, in, is

🧭 Scope:
global, nonlocal

🛠️ Utility:
pass, del, return, with

📌 Constants:
True, False, None

Run:
    python keywords.py
"""

import math as m
from typing import Any


# ============================================================
# 🌍 global — Module-level name
# ============================================================

GLOBAL_COUNT = 0


def increment_global() -> None:
    """🌍 Rebind a module-level variable using global."""
    global GLOBAL_COUNT
    GLOBAL_COUNT += 1


# ============================================================
# ⚙️ def + 📤 return
# ============================================================

def add(a: int, b: int) -> int:
    """➕ Function definition with a return value."""
    return a + b


# ============================================================
# ⚡ lambda
# ============================================================

double = lambda value: value * 2


# ============================================================
# 🔄 yield — Generator
# ============================================================

def generate_numbers():
    """🌱 Generate values lazily."""
    yield 1
    yield 2
    yield 3


# ============================================================
# 🧭 nonlocal — Enclosing function scope
# ============================================================

def make_counter():
    """🔗 Demonstrate nonlocal."""
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


# ============================================================
# 🏛️ class
# ============================================================

class User:
    """👤 Simple class demonstrating class syntax."""

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def greet(self) -> str:
        return f"👋 Hello, {self.name}!"

    async def async_greet(self) -> str:
        return f"⏳ Async hello, {self.name}!"


# ============================================================
# ⏳ async + await
# ============================================================

async def fetch_message() -> str:
    """⏳ Coroutine example."""
    return "🌐 Data fetched"


async def async_demo() -> None:
    """⏳ await an async result."""
    message = await fetch_message()
    print(message)


# ============================================================
# 🚨 try / except / finally / raise / assert
# ============================================================

def exception_demo() -> None:
    """🚨 Demonstrate exception-related keywords."""

    try:
        number = int("100")
        print(f"🔢 Parsed number: {number}")

        # 🚨 Explicitly raise an exception.
        if number < 0:
            raise ValueError("Number cannot be negative")

    except ValueError as error:
        print(f"❌ ValueError: {error}")

    finally:
        print("🧹 finally block executed")


def assert_demo() -> None:
    """🧪 Validate an assumption."""
    age = 25

    assert age >= 0, "Age cannot be negative"

    print("✅ Assertion passed")


# ============================================================
# 📦 import / from / as
# ============================================================

def import_demo() -> None:
    """📦 Demonstrate module imports."""
    number = 25

    print(f"📐 math.sqrt(25): {m.sqrt(number)}")

    from math import pi

    print(f"🥧 pi: {pi}")


# ============================================================
# 🔀 if / elif / else + 🧠 and / or / not
# ============================================================

def condition_demo(age: int, has_id: bool, is_admin: bool) -> None:
    """🔀 Conditional and logical keyword examples."""

    if age >= 18 and has_id:
        print("✅ Adult with ID")

    elif age >= 18 and not has_id:
        print("🪪 Adult but ID is missing")

    elif is_admin or age >= 18:
        print("🔐 Access granted")

    else:
        print("❌ Access denied")


# ============================================================
# 🔄 for / while / break / continue
# ============================================================

def loop_demo() -> None:
    """🔄 Demonstrate loop-control keywords."""

    print("\n🔄 FOR LOOP")

    for number in range(6):
        if number == 2:
            print("⏭️ continue → skipping 2")
            continue

        if number == 5:
            print("🛑 break → stopping loop")
            break

        print(f"   🔢 {number}")

    print("\n🔁 WHILE LOOP")

    count = 0

    while count < 3:
        print(f"   🔢 count = {count}")
        count += 1


# ============================================================
# 🔎 in + 🧠 is + None
# ============================================================

def membership_identity_demo() -> None:
    """🔎 Membership, identity and None examples."""

    skills = ["Python", "JavaScript", "SQL"]

    if "Python" in skills:
        print("🐍 Python is in the skills list")

    a = [1, 2, 3]
    b = [1, 2, 3]

    print(f"🧮 a == b → {a == b}")
    print(f"🧠 a is b → {a is b}")

    result = None

    if result is None:
        print("🚫 result is None")


# ============================================================
# 🛠️ pass
# ============================================================

def future_feature() -> None:
    """⏭️ Placeholder function."""
    pass


class EmptyClass:
    """⏭️ Placeholder class."""
    pass


# ============================================================
# 🗑️ del
# ============================================================

def del_demo() -> None:
    """🗑️ Demonstrate deleting a collection item."""

    numbers = [10, 20, 30]

    print(f"📦 Before del: {numbers}")

    del numbers[1]

    print(f"🗑️ After del:  {numbers}")


# ============================================================
# 🔗 with
# ============================================================

def with_demo() -> None:
    """🔗 Context manager example."""

    filename = "keyword_demo.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("🐍 Python Keywords")

    print(f"📁 File written using with: {filename}")


# ============================================================
# 🎯 match / case
# ============================================================

def match_demo(command: str) -> None:
    """🎯 Structural pattern matching."""

    match command:
        case "start":
            print("🚀 Starting")
        case "stop":
            print("🛑 Stopping")
        case "pause":
            print("⏸️ Pausing")
        case _:
            print("❓ Unknown command")


# ============================================================
# 📌 True / False / None
# ============================================================

def constants_demo() -> None:
    """✅❌🚫 Demonstrate Python's special constant values."""

    is_active = True
    is_deleted = False
    value = None

    print(f"✅ True  → {is_active}")
    print(f"❌ False → {is_deleted}")
    print(f"🚫 None  → {value}")


# ============================================================
# 🧠 Combined Keyword Demo
# ============================================================

def create_user(name: str, age: int) -> dict[str, Any]:
    """
    🧠 Combines:
    def, if, raise, return, dict, None-related thinking.
    """

    if age < 0:
        raise ValueError("❌ Age cannot be negative")

    return {
        "name": name,
        "age": age,
    }


def combined_demo() -> None:
    """🔥 Use many keyword concepts together."""

    try:
        user = create_user("Kaushik", 25)

        assert user["age"] >= 0

        if user["age"] >= 18 and "name" in user:
            print(
                f"✅ Valid user: "
                f"{user["name"]} ({user['age']})"
            )

        match user["age"]:
            case 25:
                print("🎯 Exact age match: 25")
            case _:
                print("🔎 Different age")

    except ValueError as error:
        print(f"🚨 Error: {error}")

    finally:
        print("🧹 Combined demo finished")


# ============================================================
# 🚀 Main
# ============================================================

def main() -> None:
    print("=" * 60)
    print("🔤 PYTHON KEYWORDS — PRACTICE")
    print("=" * 60)

    # 🌍 global
    increment_global()
    increment_global()
    print(f"🌍 GLOBAL_COUNT = {GLOBAL_COUNT}")

    # ⚙️ def + return
    print(f"➕ add(10, 20) = {add(10, 20)}")

    # ⚡ lambda
    print(f"⚡ double(5) = {double(5)}")

    # 🌱 yield
    print("\n🌱 GENERATOR")
    for number in generate_numbers():
        print(f"   → {number}")

    # 🧭 nonlocal
    counter = make_counter()
    print(f"\n🧭 Counter: {counter()}")
    print(f"🧭 Counter: {counter()}")

    # 🏛️ class
    user = User("Kaushik", 25)
    print(f"\n🏛️ {user.greet()}")

    # 🔀 conditions + logic
    print("\n🔀 CONDITIONS")
    condition_demo(
        age=25,
        has_id=True,
        is_admin=False,
    )

    # 🔄 loops
    loop_demo()

    # 🔎 membership + identity
    print("\n🔎 MEMBERSHIP + IDENTITY")
    membership_identity_demo()

    # 🚨 exception keywords
    print("\n🚨 EXCEPTIONS")
    exception_demo()
    assert_demo()

    # 📦 import / from / as
    print("\n📦 IMPORTS")
    import_demo()

    # 🗑️ del
    print("\n🗑️ DEL")
    del_demo()

    # 🔗 with
    print("\n🔗 WITH")
    with_demo()

    # 🎯 match / case
    print("\n🎯 MATCH / CASE")
    match_demo("start")
    match_demo("unknown")

    # ✅❌🚫 constants
    print("\n📌 CONSTANT VALUES")
    constants_demo()

    # ⏭️ pass
    future_feature()

    # 🔥 combined example
    print("\n🔥 COMBINED DEMO")
    combined_demo()

    print("\n" + "=" * 60)
    print("✅ Python keyword practice completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
