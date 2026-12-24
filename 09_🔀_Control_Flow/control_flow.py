"""
🔀 Python Control Flow — Complete Practice
=========================================

Covers:
📐 Sequential flow
🔀 if / elif / else
🎯 Truthiness
🔗 and / or / not
⚡ Short-circuiting
🔄 for
🔢 range()
📦 Iterables
🌀 Iterators
🛑 break
⏭️ continue
📦 Loop else
🔁 Nested loops
🔄 while
🛑 Infinite-loop awareness
🎯 match / case
_
🧩 Guards
⏭️ pass
🔙 return
🚨 Exceptions
🧱 try / except / finally
🧠 Guard clauses
🧪 Flow tracing
"""

# ============================================================
# 📐 01 — Sequential Flow
# ============================================================

print("🔀 Python Control Flow")
print("=" * 70)

print("1️⃣ Statement A")
print("2️⃣ Statement B")
print("3️⃣ Statement C")


# ============================================================
# 🔀 02 — if
# ============================================================

age = 25

print("\n🔀 IF")

if age >= 18:
    print("✅ Adult")


# ============================================================
# 🔀 03 — if / elif / else
# ============================================================

score = 75

print("\n🔀 IF / ELIF / ELSE")

if score >= 90:
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"

print(f"📊 Score: {score}")
print(f"🏷️ Grade: {grade}")


# ============================================================
# 🎯 04 — Truthiness
# ============================================================

items = []

print("\n🎯 TRUTHINESS")

if items:
    print("📦 Items exist")
else:
    print("📭 Empty collection")

for value in [False, None, 0, "", [], [1]]:
    print(f"{value!r:10} → bool = {bool(value)}")


# ============================================================
# 🔗 05 — Logical Conditions
# ============================================================

has_id = True
is_admin = False

print("\n🔗 LOGICAL CONDITIONS")

if age >= 18 and has_id:
    print("✅ Adult with valid ID")

if is_admin or has_id:
    print("🔐 Access condition passed")

if not is_admin:
    print("👤 User is not admin")


# ============================================================
# ⚡ 06 — Short-Circuiting
# ============================================================

def expensive_check():
    print("💥 expensive_check() executed")
    return True


print("\n⚡ SHORT-CIRCUITING")

print("Case 1:")
result = False and expensive_check()
print(f"📤 result = {result}")

print("\nCase 2:")
result = True or expensive_check()
print(f"📤 result = {result}")

print("🧠 Right-hand function is skipped in both cases.")


# ============================================================
# 🔄 07 — for Loop
# ============================================================

skills = ["Python", "React", "SQL"]

print("\n🔄 FOR LOOP")

for skill in skills:
    print(f"🛠️ {skill}")


# ============================================================
# 🔢 08 — range()
# ============================================================

print("\n🔢 RANGE")

print("range(5):")

for number in range(5):
    print(f"   🔢 {number}")

print("range(2, 10, 2):")

for number in range(2, 10, 2):
    print(f"   🔢 {number}")


# ============================================================
# 📦 09 — Iterable
# ============================================================

print("\n📦 ITERABLES")

iterables = [
    "Python",
    [1, 2, 3],
    (10, 20),
    {"a": 1},
    {1, 2, 3},
    range(3),
]

for iterable in iterables:
    print(
        f"📦 {type(iterable).__name__:10} → "
        f"{list(iterable) if not isinstance(iterable, dict) else list(iterable.keys())}"
    )


# ============================================================
# 🌀 10 — Iterator
# ============================================================

print("\n🌀 ITERATOR")

numbers = [10, 20, 30]
iterator = iter(numbers)

print(f"1️⃣ next → {next(iterator)}")
print(f"2️⃣ next → {next(iterator)}")
print(f"3️⃣ next → {next(iterator)}")

print("🧠 Iterator remembers the current position.")


# ============================================================
# 🛑 11 — break
# ============================================================

print("\n🛑 BREAK")

for number in range(10):
    if number == 5:
        print("🛑 Found 5 → breaking")
        break

    print(f"   {number}")


# ============================================================
# ⏭️ 12 — continue
# ============================================================

print("\n⏭️ CONTINUE")

for number in range(5):
    if number == 2:
        print("⏭️ Skipping 2")
        continue

    print(f"   {number}")


# ============================================================
# 📦 13 — Loop else
# ============================================================

print("\n📦 LOOP ELSE — NORMAL COMPLETION")

for number in range(3):
    print(f"   {number}")
else:
    print("✅ Loop completed without break")


print("\n📦 LOOP ELSE — BREAK CASE")

for number in range(5):
    if number == 2:
        print("🛑 Break at 2")
        break

    print(f"   {number}")
else:
    print("✅ This will NOT run")


# ============================================================
# 🔍 14 — Search Pattern with loop else
# ============================================================

print("\n🔍 SEARCH PATTERN")

numbers = [10, 20, 30, 40]
target = 30

for number in numbers:
    if number == target:
        print(f"🎯 Found target: {target}")
        break
else:
    print(f"❌ Target {target} not found")


# ============================================================
# 🔁 15 — Nested Loops
# ============================================================

print("\n🔁 NESTED LOOPS")

for row in range(3):
    for column in range(3):
        print(f"📍 row={row}, column={column}")


# ============================================================
# 🔄 16 — while Loop
# ============================================================

print("\n🔄 WHILE LOOP")

count = 0

while count < 3:
    print(f"   🔢 count = {count}")
    count += 1


# ============================================================
# 🛑 17 — Controlled Infinite Loop
# ============================================================

print("\n🛑 CONTROLLED LOOP")

commands = ["start", "pause", "quit"]

index = 0

while True:
    command = commands[index]
    index += 1

    print(f"🎮 command = {command}")

    if command == "quit":
        print("🛑 Quit command received")
        break


# ============================================================
# 🎯 18 — match / case
# ============================================================

print("\n🎯 MATCH / CASE")

command = "start"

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
# 🎯 19 — match with values
# ============================================================

status_code = 404

print("\n🎯 MATCH STATUS CODE")

match status_code:
    case 200:
        print("✅ OK")
    case 201:
        print("✅ Created")
    case 400:
        print("⚠️ Bad Request")
    case 404:
        print("🔎 Not Found")
    case 500:
        print("🚨 Server Error")
    case _:
        print("❓ Unknown status")


# ============================================================
# 🧩 20 — match Guards
# ============================================================

score = 85

print("\n🧩 MATCH GUARDS")

match score:
    case value if value >= 90:
        print("🏆 Grade A")
    case value if value >= 70:
        print("🥈 Grade B")
    case value if value >= 50:
        print("📚 Grade C")
    case _:
        print("❌ Fail")


# ============================================================
# ⏭️ 21 — pass
# ============================================================

print("\n⏭️ PASS")

if True:
    pass

print("✅ Program continued after pass")


def future_feature():
    pass


# ============================================================
# 🔙 22 — return
# ============================================================

def check_age(user_age):
    if user_age < 18:
        return "🧒 Minor"

    return "✅ Adult"


print("\n🔙 RETURN")

print(check_age(15))
print(check_age(25))


# ============================================================
# 🚨 23 — Exceptions and Flow
# ============================================================

print("\n🚨 EXCEPTION FLOW")

try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("🚨 Cannot divide by zero")
finally:
    print("🧹 finally executed")


# ============================================================
# 🧱 24 — try / except / finally
# ============================================================

def parse_number(value):
    try:
        number = int(value)
        return number

    except ValueError:
        print(f"❌ Cannot convert {value!r} to int")
        return None

    finally:
        print("🧹 parse_number cleanup")


print("\n🧱 TRY / EXCEPT / FINALLY")

print(f"✅ Valid → {parse_number('100')}")
print(f"❌ Invalid → {parse_number('hello')}")


# ============================================================
# 🧠 25 — Guard Clauses
# ============================================================

class DemoUser:
    def __init__(self, active=True, permission=True):
        self.active = active
        self.permission = permission


def process_user(user):
    # 🛡️ Guard clause 1
    if user is None:
        return "🚫 No user"

    # 🛡️ Guard clause 2
    if not user.active:
        return "⏸️ User inactive"

    # 🛡️ Guard clause 3
    if not user.permission:
        return "🔒 Permission denied"

    return "✅ User processed"


print("\n🧠 GUARD CLAUSES")

print(process_user(None))
print(process_user(DemoUser(active=False)))
print(process_user(DemoUser(active=True, permission=False)))
print(process_user(DemoUser(active=True, permission=True)))


# ============================================================
# 🧩 26 — Deep Nested Flow
# ============================================================

print("\n🧩 NESTED FLOW")

user_age = 25
user_has_id = True
user_is_active = True

if user_is_active:
    if user_age >= 18:
        if user_has_id:
            print("✅ All conditions passed")
        else:
            print("🪪 ID required")
    else:
        print("🧒 Underage")
else:
    print("⏸️ Inactive user")


# ============================================================
# 🧠 27 — Readable Flow Alternative
# ============================================================

def authorize_user(age, has_id, is_active):
    if not is_active:
        return "⏸️ Inactive"

    if age < 18:
        return "🧒 Underage"

    if not has_id:
        return "🪪 ID required"

    return "✅ Authorized"


print("\n🧠 READABLE FLOW")

print(authorize_user(25, True, True))
print(authorize_user(15, True, True))
print(authorize_user(25, False, True))
print(authorize_user(25, True, False))


# ============================================================
# 🧪 28 — Flow Tracing
# ============================================================

print("\n🧪 FLOW TRACING")

for number in range(1, 10):

    print(f"🔎 Checking {number}")

    if number % 2 == 0:
        print(f"   ⏭️ {number} is even → continue")
        continue

    if number > 7:
        print(f"   🛑 {number} > 7 → break")
        break

    print(f"   📤 Output → {number}")
else:
    print("✅ Loop completed normally")


# ============================================================
# 📦 29 — Realistic User Processing Flow
# ============================================================

users = [
    {
        "name": "Kaushik",
        "age": 25,
        "active": True,
        "verified": True,
    },
    {
        "name": "Alex",
        "age": 16,
        "active": True,
        "verified": False,
    },
    {
        "name": "Sam",
        "age": 30,
        "active": False,
        "verified": True,
    },
    {
        "name": "John",
        "age": 28,
        "active": True,
        "verified": True,
    },
]

print("\n📦 REALISTIC USER FLOW")

for user in users:

    if not user["active"]:
        print(f"⏭️ {user['name']} → inactive")
        continue

    if user["age"] < 18:
        print(f"🧒 {user['name']} → minor")
        continue

    if not user["verified"]:
        print(f"⚠️ {user['name']} → not verified")
        continue

    print(f"✅ {user['name']} → processed")


# ============================================================
# 🎯 30 — Complete Command Processor
# ============================================================

def process_command(command):

    match command:
        case "start":
            return "🚀 Starting service"

        case "stop":
            return "🛑 Stopping service"

        case "restart":
            return "🔄 Restarting service"

        case value if value.startswith("echo "):
            message = value[5:]
            return f"📢 {message}"

        case _:
            return "❓ Unknown command"


print("\n🎯 COMMAND PROCESSOR")

commands = [
    "start",
    "echo Hello Python",
    "restart",
    "stop",
    "unknown",
]

for command in commands:
    print(f"🎮 {command!r} → {process_command(command)}")


# ============================================================
# 🧠 31 — Control Flow Mental Model
# ============================================================

print("\n" + "=" * 70)
print("🧠 CONTROL FLOW MASTER MODEL")
print("=" * 70)

print(
    """
📐 Sequence
   ↓
🔀 Branch
   ├── if / elif / else
   └── match / case

🔄 Loop
   ├── for
   ├── while
   ├── break
   └── continue

📦 Loop else
   ↓
✅ Runs after normal completion
❌ Skipped when break happens

🔙 Function exit
   ↓
return

🚨 Exceptional flow
   ↓
raise → try → except → finally
"""
)


# ============================================================
# 🎯 32 — Checklist
# ============================================================

checklist = [
    "📐 Sequential flow",
    "🔀 if",
    "🔀 elif",
    "🔀 else",
    "🎯 Truthiness",
    "🔗 and / or / not",
    "⚡ Short-circuiting",
    "🔄 for",
    "🔢 range()",
    "📦 Iterable",
    "🌀 Iterator",
    "🛑 break",
    "⏭️ continue",
    "📦 Loop else",
    "🔁 Nested loops",
    "🔄 while",
    "🛑 Controlled infinite loop",
    "🎯 match",
    "case",
    "_ wildcard",
    "🧩 Guards",
    "⏭️ pass",
    "🔙 return",
    "🚨 Exception flow",
    "🧱 try / except / finally",
    "🧠 Guard clauses",
    "🧪 Flow tracing",
]

print("\n🎯 CONTROL FLOW CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 70)
print("🚀 Python Control Flow practice completed successfully!")
print("=" * 70)
