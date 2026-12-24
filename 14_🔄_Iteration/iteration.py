"""
🔄 Python Iteration — Complete Practice
=======================================

Covers:
🧠 Iteration
📦 Iterable
🌀 Iterator
iter()
next()
🛑 StopIteration
🔄 for internals
🔢 range()
🔤 String iteration
📋 List iteration
📦 Tuple iteration
📚 Dictionary iteration
🔢 Set iteration
🧵 File iteration
enumerate()
zip()
reversed()
sorted()
🎯 Conditions
🛑 break
⏭️ continue
📦 loop else
🧩 Nested iteration
🌱 Generators
yield
⚡ Lazy evaluation
♾️ Infinite iterators
🏗️ Custom iterators
🧠 Iterator protocol
📋 Reusable vs one-shot
🧬 Generator expressions
map()
filter()
sum()/any()/all()
🎁 Unpacking
🧩 Nested unpacking
🏗️ Production streaming
⚠️ Common mistakes
🧪 Prediction practice
"""

from itertools import count
from pathlib import Path


# ============================================================
# 🧠 01 — Basic Iteration
# ============================================================

print("🔄 Python Iteration")
print("=" * 75)

numbers = [10, 20, 30]

for number in numbers:
    print(f"📤 {number}")


# ============================================================
# 📦 02 — Iterable
# ============================================================

iterable_values = [
    "Python",
    [1, 2, 3],
    (10, 20),
    {"name": "Kaushik"},
    {1, 2, 3},
    range(3),
]

print("\n📦 ITERABLES")

for value in iterable_values:
    try:
        iterator = iter(value)
        print(
            f"📦 {type(value).__name__:10} "
            f"→ 🌀 {type(iterator).__name__}"
        )
    except TypeError:
        print(
            f"❌ {type(value).__name__:10} "
            "is not iterable"
        )


# ============================================================
# 🌀 03 — Iterator + iter()
# ============================================================

numbers = [10, 20, 30]

iterator = iter(numbers)

print("\n🌀 ITERATOR")

print(f"📋 Iterable type → {type(numbers).__name__}")
print(f"🌀 Iterator type → {type(iterator).__name__}")


# ============================================================
# next() 04 — One Value at a Time
# ============================================================

iterator = iter([10, 20, 30])

print("\nnext() — ONE VALUE AT A TIME")

print(f"1️⃣ next → {next(iterator)}")
print(f"2️⃣ next → {next(iterator)}")
print(f"3️⃣ next → {next(iterator)}")


# ============================================================
# 🛑 05 — StopIteration
# ============================================================

iterator = iter([1, 2])

print("\n🛑 STOPITERATION")

print(next(iterator))
print(next(iterator))

try:
    print(next(iterator))
except StopIteration:
    print("🛑 Iterator exhausted")


# ============================================================
# 🔄 06 — for Loop Internals
# ============================================================

items = ["A", "B", "C"]

print("\n🔄 FOR LOOP INTERNAL IDEA")

manual_iterator = iter(items)

while True:
    try:
        item = next(manual_iterator)
    except StopIteration:
        break

    print(f"📤 manual iteration → {item}")


# ============================================================
# 📝 07 — for vs Manual Iterator
# ============================================================

items = ["Python", "React", "SQL"]

print("\n📝 FOR LOOP")

for item in items:
    print(f"   🔄 {item}")

print("\n📝 MANUAL ITERATOR")

iterator = iter(items)

while True:
    try:
        item = next(iterator)
    except StopIteration:
        break

    print(f"   🌀 {item}")


# ============================================================
# 🔢 08 — range()
# ============================================================

print("\n🔢 RANGE")

range_value = range(2, 10, 2)

print(f"range object → {range_value}")
print(f"As list → {list(range_value)}")

for number in range_value:
    print(f"   🔢 {number}")


# ============================================================
# 🔤 09 — String Iteration
# ============================================================

print("\n🔤 STRING ITERATION")

for character in "Python":
    print(f"   🔤 {character}")


# ============================================================
# 📋 10 — List Iteration
# ============================================================

print("\n📋 LIST ITERATION")

skills = ["Python", "React", "SQL"]

for skill in skills:
    print(f"   🛠️ {skill}")


# ============================================================
# 📦 11 — Tuple Iteration
# ============================================================

print("\n📦 TUPLE ITERATION")

point = (10, 20)

for value in point:
    print(f"   📍 {value}")


# ============================================================
# 📚 12 — Dictionary Iteration
# ============================================================

print("\n📚 DICTIONARY ITERATION")

user = {
    "name": "Kaushik",
    "age": 25,
    "active": True,
}

print("🔑 Keys:")
for key in user:
    print(f"   {key}")

print("📦 Values:")
for value in user.values():
    print(f"   {value}")

print("🧩 Items:")
for key, value in user.items():
    print(f"   {key} → {value}")


# ============================================================
# 🔢 13 — Set Iteration
# ============================================================

print("\n🔢 SET ITERATION")

unique_skills = {"Python", "React", "SQL"}

for skill in unique_skills:
    print(f"   🛠️ {skill}")

print("⚠️ Do not rely on set iteration order.")


# ============================================================
# 🧵 14 — File Iteration
# ============================================================

print("\n🧵 FILE ITERATION")

file_path = Path("iteration_demo.txt")

file_path.write_text(
    "🐍 Python\n"
    "🔄 Iteration\n"
    "🌱 Generators\n",
    encoding="utf-8",
)

with file_path.open(
    "r",
    encoding="utf-8",
) as file:
    for line in file:
        print(f"   📄 {line.strip()}")


# ============================================================
# 📦 15 — enumerate()
# ============================================================

print("\n📦 ENUMERATE")

skills = ["Python", "React", "SQL"]

for index, skill in enumerate(skills):
    print(f"   {index} → {skill}")

print("\n📦 ENUMERATE START=1")

for index, skill in enumerate(
    skills,
    start=1,
):
    print(f"   {index}. {skill}")


# ============================================================
# 🔗 16 — zip()
# ============================================================

print("\n🔗 ZIP")

names = ["A", "B", "C"]
ages = [20, 25, 30]

for name, age in zip(names, ages):
    print(f"   👤 {name} → 🎂 {age}")

print(
    f"📦 zip shortest-input behavior → "
    f"{list(zip(['A', 'B'], [1, 2, 3]))}"
)


# ============================================================
# 🔄 17 — reversed()
# ============================================================

print("\n🔄 REVERSED")

numbers = [1, 2, 3, 4]

for number in reversed(numbers):
    print(f"   🔄 {number}")


# ============================================================
# 📊 18 — sorted()
# ============================================================

print("\n📊 SORTED")

numbers = [4, 1, 3, 2]

print(f"Original → {numbers}")

for number in sorted(numbers):
    print(f"   📊 {number}")

print(f"Original after sorted() → {numbers}")


# ============================================================
# 🎯 19 — Conditions in Iteration
# ============================================================

print("\n🎯 CONDITIONS")

for number in range(10):
    if number % 2 == 0:
        print(f"✅ Even → {number}")


# ============================================================
# 🛑 20 — break
# ============================================================

print("\n🛑 BREAK")

for number in range(10):
    if number == 5:
        print("🛑 Reached 5")
        break

    print(f"   {number}")


# ============================================================
# ⏭️ 21 — continue
# ============================================================

print("\n⏭️ CONTINUE")

for number in range(5):
    if number == 2:
        print("⏭️ Skipping 2")
        continue

    print(f"   {number}")


# ============================================================
# 📦 22 — Loop else
# ============================================================

print("\n📦 LOOP ELSE — NORMAL COMPLETION")

for number in range(3):
    print(f"   {number}")
else:
    print("✅ Loop completed without break")


print("\n📦 LOOP ELSE — BREAK")

for number in range(5):
    if number == 2:
        break
else:
    print("✅ This will not execute")


# ============================================================
# 🔎 23 — Search Pattern
# ============================================================

print("\n🔎 SEARCH PATTERN")

numbers = [10, 20, 30, 40]
target = 30

for number in numbers:
    if number == target:
        print(f"🎯 Found {target}")
        break
else:
    print(f"❌ {target} not found")


# ============================================================
# 🧩 24 — Nested Iteration
# ============================================================

print("\n🧩 NESTED ITERATION")

matrix = [
    [1, 2],
    [3, 4],
    [5, 6],
]

for row in matrix:
    for value in row:
        print(f"   📍 {value}")


# ============================================================
# 🎁 25 — Loop Unpacking
# ============================================================

print("\n🎁 LOOP UNPACKING")

records = [
    ("Kaushik", 25),
    ("Alex", 30),
]

for name, age in records:
    print(f"👤 {name} | 🎂 {age}")


# ============================================================
# 🧩 26 — Nested Unpacking
# ============================================================

print("\n🧩 NESTED UNPACKING")

records = [
    ("Kaushik", (25, "India")),
    ("Alex", (30, "USA")),
]

for name, (age, country) in records:
    print(
        f"👤 {name} | "
        f"🎂 {age} | "
        f"🌍 {country}"
    )


# ============================================================
# 🌱 27 — Generator Function
# ============================================================

def generate_numbers(limit):
    """🌱 Yield values one at a time."""

    for number in range(1, limit + 1):
        yield number


print("\n🌱 GENERATOR FUNCTION")

generator = generate_numbers(3)

print(
    f"🧬 Type → "
    f"{type(generator).__name__}"
)

for number in generator:
    print(f"   🌱 {number}")


# ============================================================
# ⚡ 28 — Generator + next()
# ============================================================

generator = generate_numbers(3)

print("\n⚡ GENERATOR + next()")

try:
    while True:
        print(f"📤 {next(generator)}")
except StopIteration:
    print("🛑 Generator exhausted")


# ============================================================
# 🌱 29 — Lazy Evaluation
# ============================================================

print("\n🌱 LAZY EVALUATION")

def expensive_numbers():
    for number in range(5):
        print(f"⚙️ Producing {number}")
        yield number


lazy_values = expensive_numbers()

print("✅ Generator created — values not all produced yet.")

print(f"📤 First → {next(lazy_values)}")
print(f"📤 Second → {next(lazy_values)}")


# ============================================================
# ♾️ 30 — Infinite Iterator
# ============================================================

print("\n♾️ INFINITE ITERATOR")

counter = count()

for value in counter:
    print(f"   ♾️ {value}")

    if value == 4:
        print("🛑 Manual stopping condition")
        break


# ============================================================
# 🏗️ 31 — Custom Iterator
# ============================================================

class CountUpTo:
    """🏗️ Custom iterator."""

    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current += 1

        return value


print("\n🏗️ CUSTOM ITERATOR")

for number in CountUpTo(3):
    print(f"   🏗️ {number}")


# ============================================================
# 🧠 32 — Iterator Protocol
# ============================================================

custom_iterator = CountUpTo(2)

print("\n🧠 ITERATOR PROTOCOL")

print(
    f"__iter__ exists → "
    f"{hasattr(custom_iterator, '__iter__')}"
)

print(
    f"__next__ exists → "
    f"{hasattr(custom_iterator, '__next__')}"
)

print(f"next() → {next(custom_iterator)}")
print(f"next() → {next(custom_iterator)}")

try:
    next(custom_iterator)
except StopIteration:
    print("🛑 Protocol signaled completion")


# ============================================================
# 📋 33 — Reusable Iterable vs One-Shot Iterator
# ============================================================

print("\n📋 REUSABLE vs ONE-SHOT")

values = [1, 2, 3]

print(f"List pass 1 → {list(values)}")
print(f"List pass 2 → {list(values)}")

one_shot = (
    value * 2
    for value in values
)

print(f"Generator pass 1 → {list(one_shot)}")
print(f"Generator pass 2 → {list(one_shot)}")


# ============================================================
# 🧬 34 — Generator Expression
# ============================================================

print("\n🧬 GENERATOR EXPRESSION")

squares = (
    number ** 2
    for number in range(5)
)

print(
    f"🧬 Type → "
    f"{type(squares).__name__}"
)

for square in squares:
    print(f"   🔢 {square}")


# ============================================================
# 🧰 35 — map()
# ============================================================

print("\n🧰 MAP")

numbers = [1, 2, 3]

doubled = map(
    lambda value: value * 2,
    numbers,
)

print(f"map result → {list(doubled)}")


# ============================================================
# 🧰 36 — filter()
# ============================================================

print("\n🧰 FILTER")

numbers = [1, 2, 3, 4, 5]

evens = filter(
    lambda value: value % 2 == 0,
    numbers,
)

print(f"filter result → {list(evens)}")


# ============================================================
# 🧮 37 — sum / any / all
# ============================================================

numbers = range(1, 6)

print("\n🧮 ITERATION CONSUMERS")

print(
    f"sum → "
    f"{sum(number for number in numbers)}"
)

print(
    f"any > 4 → "
    f"{any(number > 4 for number in numbers)}"
)

print(
    f"all > 0 → "
    f"{all(number > 0 for number in numbers)}"
)


# ============================================================
# 📏 38 — Avoid range(len()) When Not Needed
# ============================================================

print("\n📏 VALUES vs INDEX")

languages = [
    "Python",
    "JavaScript",
    "Go",
]

print("✅ Values only:")

for language in languages:
    print(f"   {language}")

print("✅ Index + values:")

for index, language in enumerate(languages):
    print(f"   {index} → {language}")


# ============================================================
# 🔎 39 — Search with enumerate()
# ============================================================

print("\n🔎 SEARCH WITH ENUMERATE")

target = "SQL"

for index, skill in enumerate(skills):
    if skill == target:
        print(f"🎯 Found {target} at index {index}")
        break
else:
    print(f"❌ {target} not found")


# ============================================================
# 🔗 40 — zip() + condition
# ============================================================

print("\n🔗 ZIP + CONDITION")

names = ["A", "B", "C"]
scores = [90, 65, 80]

for name, score in zip(names, scores):
    if score >= 70:
        print(f"✅ {name}: {score}")
    else:
        print(f"❌ {name}: {score}")


# ============================================================
# 🧠 41 — Iteration State
# ============================================================

print("\n🧠 ITERATION STATE")

iterator = iter(["A", "B", "C"])

print(f"Step 1 → {next(iterator)}")
print(f"Step 2 → {next(iterator)}")
print(f"Step 3 → {next(iterator)}")

try:
    next(iterator)
except StopIteration:
    print("🛑 No more values")


# ============================================================
# ⚠️ 42 — Mutation During Iteration Awareness
# ============================================================

print("\n⚠️ MUTATION DURING ITERATION")

original = [1, 2, 3, 4, 5]

# Safe filtering approach:
filtered = [
    value
    for value in original
    if value % 2 == 0
]

print(f"📥 original → {original}")
print(f"📤 filtered → {filtered}")

print(
    "🧠 Prefer building a new result instead of "
    "carelessly mutating a collection while iterating."
)


# ============================================================
# 🏗️ 43 — Production Streaming Pattern
# ============================================================

def process_records(records):
    """
    🌱 Stream active records one at a time.
    """

    for record in records:

        if not record["active"]:
            continue

        yield {
            "id": record["id"],
            "name": record["name"].strip(),
        }


print("\n🏗️ PRODUCTION STREAMING")

records = [
    {
        "id": 1,
        "name": " Kaushik ",
        "active": True,
    },
    {
        "id": 2,
        "name": " Alex ",
        "active": False,
    },
    {
        "id": 3,
        "name": " Sam ",
        "active": True,
    },
]

for processed in process_records(records):
    print(f"📤 {processed}")


# ============================================================
# 🏗️ 44 — File Streaming Pattern
# ============================================================

stream_file = Path("streaming_demo.txt")

stream_file.write_text(
    "\n".join(
        f"record-{index}"
        for index in range(5)
    ),
    encoding="utf-8",
)

print("\n🏗️ FILE STREAMING")

with stream_file.open(
    "r",
    encoding="utf-8",
) as file:

    for line in file:
        print(f"📄 {line.strip()}")


# ============================================================
# 🧪 45 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

iterator = iter([10, 20, 30])

print(f"1️⃣ → {next(iterator)}")
print(f"2️⃣ → {next(iterator)}")

generator = (
    x * 2
    for x in range(3)
)

print(f"3️⃣ → {list(generator)}")
print(f"4️⃣ → {list(generator)}")

print(
    f"5️⃣ → "
    f"{list(zip(['A', 'B'], [1, 2, 3]))}"
)

print(
    f"6️⃣ → "
    f"{list(reversed([1, 2, 3]))}"
)


# ============================================================
# ⚠️ 46 — Common Mistake Awareness
# ============================================================

print("\n⚠️ COMMON ITERATION MISTAKES")

print("1️⃣ 📋 Iterable != Iterator")
print("2️⃣ 🌀 next(list) is invalid; use next(iter(list))")
print("3️⃣ 🛑 Exhausted iterator cannot normally be replayed")
print("4️⃣ 🔢 Set order should not be treated as positional")
print("5️⃣ 🧬 Avoid careless mutation during iteration")
print("6️⃣ ♾️ Infinite iterators need an intentional stopping condition")
print("7️⃣ 📏 Prefer direct iteration or enumerate() over unnecessary range(len(...))")


# ============================================================
# 🧠 47 — Complete Iteration Mental Model
# ============================================================

print("\n" + "=" * 75)
print("🧠 ITERATION MASTER MODEL")
print("=" * 75)

print(
    """
📦 Iterable
    ↓
  iter()
    ↓
🌀 Iterator
    ↓
  next()
    ↓
📤 One value
    ↓
🔄 Repeat
    ↓
🛑 StopIteration
    ↓
🏁 End

🔄 for-loop:
   iterable → iter() → next() → body → repeat

🌱 Generator:
   yield → pause → resume → next yield

🏗️ Custom Iterator:
   __iter__ + __next__
"""
)


# ============================================================
# 🎯 48 — Checklist
# ============================================================

checklist = [
    "🧠 Iteration",
    "📦 Iterable",
    "🌀 Iterator",
    "iter()",
    "next()",
    "🛑 StopIteration",
    "🔄 for internals",
    "🔢 range()",
    "🔤 String iteration",
    "📋 List iteration",
    "📦 Tuple iteration",
    "📚 Dict iteration",
    "🔢 Set iteration",
    "🧵 File iteration",
    "enumerate()",
    "zip()",
    "reversed()",
    "sorted()",
    "🎯 Conditions",
    "🛑 break",
    "⏭️ continue",
    "📦 Loop else",
    "🧩 Nested iteration",
    "🌱 Generators",
    "yield",
    "⚡ Lazy evaluation",
    "♾️ Infinite iterators",
    "🏗️ Custom iterators",
    "🧠 Iterator protocol",
    "📋 Reusable vs one-shot",
    "🧬 Generator expressions",
    "map()",
    "filter()",
    "sum()/any()/all()",
    "🎁 Unpacking",
    "🏗️ Streaming",
    "⚠️ Safe mutation",
    "🧪 Prediction",
]

print("\n🎯 ITERATION CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 75)
print("🚀 Python Iteration practice completed successfully!")
print("=" * 75)
