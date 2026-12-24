"""
🏗️ Python Comprehensions — Complete Practice
=============================================

Covers:
🧠 Comprehension basics
📋 List comprehension
🔄 for inside comprehension
🎯 Filtering with if
🔀 Conditional expression
🔢 Set comprehension
📚 Dictionary comprehension
🌱 Generator expression
🔁 Nested comprehensions
🧩 Multiple conditions
🔢 range()
📦 enumerate()
🔗 zip()
🎁 Unpacking structured data
🧹 Flattening
🧬 Mutable-object aliasing
📋 Shallow copying
🧠 Comprehension scope
⚡ Generator + sum/any/all
📊 Dict filtering/inversion
🔢 Set normalization
📈 Performance intuition
🏗️ Production examples
🧪 Prediction practice
⚠️ Common mistakes
"""

# ============================================================
# 🧠 01 — Basic List Comprehension
# ============================================================

numbers = [1, 2, 3, 4, 5]

squares = [
    number ** 2
    for number in numbers
]

print("🏗️ Python Comprehensions")
print("=" * 75)

print(f"📥 numbers → {numbers}")
print(f"📋 squares → {squares}")


# ============================================================
# 🔄 02 — for Part
# ============================================================

names = ["Kaushik", "Alex", "Sam"]

copied_names = [
    name
    for name in names
]

print("\n🔄 FOR PART")
print(f"📋 {copied_names}")


# ============================================================
# 🎯 03 — Filtering with if
# ============================================================

numbers = range(1, 11)

even_numbers = [
    number
    for number in numbers
    if number % 2 == 0
]

print("\n🎯 FILTERING")
print(f"✅ Even numbers → {even_numbers}")


# ============================================================
# 🧮 04 — Transform + Filter
# ============================================================

squared_evens = [
    number ** 2
    for number in range(1, 11)
    if number % 2 == 0
]

print("\n🧮 TRANSFORM + FILTER")
print(f"🔥 Squared evens → {squared_evens}")


# ============================================================
# 🔀 05 — Conditional Expression
# ============================================================

labels = [
    "Even" if number % 2 == 0 else "Odd"
    for number in range(1, 7)
]

print("\n🔀 CONDITIONAL EXPRESSION")
print(f"🏷️ labels → {labels}")


# ============================================================
# 🔢 06 — Set Comprehension
# ============================================================

numbers_with_duplicates = [1, 2, 2, 3, 3, 4]

unique_squares = {
    number ** 2
    for number in numbers_with_duplicates
}

print("\n🔢 SET COMPREHENSION")
print(f"🎯 unique_squares → {unique_squares}")


# ============================================================
# 📚 07 — Dictionary Comprehension
# ============================================================

numbers = range(1, 6)

square_map = {
    number: number ** 2
    for number in numbers
}

print("\n📚 DICTIONARY COMPREHENSION")
print(f"🗺️ square_map → {square_map}")


# ============================================================
# 🎯 08 — Dictionary Filtering
# ============================================================

scores = {
    "A": 95,
    "B": 72,
    "C": 58,
    "D": 88,
}

passed_scores = {
    name: score
    for name, score in scores.items()
    if score >= 70
}

print("\n🎯 DICT FILTERING")
print(f"✅ passed_scores → {passed_scores}")


# ============================================================
# 🔄 09 — Dictionary Inversion
# ============================================================

original = {
    "a": 1,
    "b": 2,
    "c": 3,
}

inverted = {
    value: key
    for key, value in original.items()
}

print("\n🔄 DICT INVERSION")
print(f"📚 original → {original}")
print(f"🔁 inverted → {inverted}")


# ============================================================
# 🌱 10 — Generator Expression
# ============================================================

generator = (
    number ** 2
    for number in range(1, 6)
)

print("\n🌱 GENERATOR EXPRESSION")

print(f"🧬 Generator type → {type(generator).__name__}")
print(f"📤 Values → {list(generator)}")


# ============================================================
# ⚡ 11 — Generator + sum / any / all
# ============================================================

numbers = range(1, 11)

square_sum = sum(
    number ** 2
    for number in numbers
)

has_large_number = any(
    number > 8
    for number in numbers
)

all_positive = all(
    number > 0
    for number in numbers
)

print("\n⚡ GENERATOR AGGREGATION")
print(f"➕ square_sum → {square_sum}")
print(f"🔎 has_large_number → {has_large_number}")
print(f"✅ all_positive → {all_positive}")


# ============================================================
# 🔁 12 — Nested Comprehension
# ============================================================

pairs = [
    (x, y)
    for x in range(3)
    for y in range(3)
]

print("\n🔁 NESTED COMPREHENSION")
print(f"🔗 pairs → {pairs}")


# ============================================================
# 🧩 13 — Nested Conditions
# ============================================================

filtered_pairs = [
    (x, y)
    for x in range(5)
    for y in range(5)
    if x != y
    if x + y > 5
]

print("\n🧩 NESTED CONDITIONS")
print(f"🎯 filtered_pairs → {filtered_pairs}")


# ============================================================
# 🔤 14 — String Comprehension
# ============================================================

text = "python"

upper_chars = [
    char.upper()
    for char in text
]

vowels = [
    char
    for char in text
    if char in "aeiou"
]

print("\n🔤 STRING COMPREHENSION")
print(f"🔠 upper_chars → {upper_chars}")
print(f"🗣️ vowels → {vowels}")


# ============================================================
# 🔢 15 — range()
# ============================================================

squares_0_to_9 = [
    number ** 2
    for number in range(10)
]

even_range = [
    number
    for number in range(2, 20, 2)
]

print("\n🔢 RANGE + COMPREHENSION")
print(f"📋 squares → {squares_0_to_9}")
print(f"✅ evens   → {even_range}")


# ============================================================
# 📦 16 — enumerate()
# ============================================================

skills = ["Python", "React", "SQL"]

indexed_skills = [
    (index, skill)
    for index, skill in enumerate(skills)
]

print("\n📦 ENUMERATE")
print(f"🔢 indexed_skills → {indexed_skills}")


# ============================================================
# 🔗 17 — zip()
# ============================================================

names = ["A", "B", "C"]
ages = [20, 25, 30]

users = [
    (name, age)
    for name, age in zip(names, ages)
]

print("\n🔗 ZIP")
print(f"👤 users → {users}")


# ============================================================
# 🎁 18 — Structured Data Extraction
# ============================================================

user_records = [
    {"name": "Kaushik", "age": 25},
    {"name": "Alex", "age": 30},
    {"name": "Sam", "age": 18},
]

user_names = [
    user["name"]
    for user in user_records
]

adult_users = [
    user
    for user in user_records
    if user["age"] >= 18
]

print("\n🎁 STRUCTURED DATA")
print(f"👤 user_names → {user_names}")
print(f"✅ adult_users → {adult_users}")


# ============================================================
# 🧹 19 — Flattening
# ============================================================

matrix = [
    [1, 2],
    [3, 4],
    [5, 6],
]

flat = [
    value
    for row in matrix
    for value in row
]

print("\n🧹 FLATTENING")
print(f"📊 matrix → {matrix}")
print(f"📋 flat   → {flat}")


# ============================================================
# 🔢 20 — Flatten Nested User Skills
# ============================================================

users = [
    {
        "name": "Kaushik",
        "skills": ["Python", "React"],
    },
    {
        "name": "Alex",
        "skills": ["Go", "SQL"],
    },
]

all_skills = [
    skill
    for user in users
    for skill in user["skills"]
]

print("\n🔢 NESTED SKILL FLATTENING")
print(f"🛠️ all_skills → {all_skills}")


# ============================================================
# 🧬 21 — Mutable Object Aliasing
# ============================================================

items = [
    {"value": 1},
    {"value": 2},
]

result = [
    item
    for item in items
]

result[0]["value"] = 99

print("\n🧬 MUTABLE ALIASING")
print(f"📥 items  → {items}")
print(f"📤 result → {result}")
print("🧠 Comprehension copied references, not nested dict objects.")


# ============================================================
# 📋 22 — Copying Elements
# ============================================================

items = [
    {"value": 1},
    {"value": 2},
]

copied_items = [
    item.copy()
    for item in items
]

copied_items[0]["value"] = 99

print("\n📋 SHALLOW COPY IN COMPREHENSION")
print(f"📥 items        → {items}")
print(f"📤 copied_items → {copied_items}")


# ============================================================
# 🧠 23 — Comprehension Scope
# ============================================================

scope_numbers = [
    value * 2
    for value in range(3)
]

print("\n🧠 COMPREHENSION SCOPE")
print(f"scope_numbers → {scope_numbers}")

try:
    print(value)
except NameError:
    print("✅ Comprehension variable is not available here.")


# ============================================================
# 🔄 24 — Normal for Loop Scope Comparison
# ============================================================

for loop_value in range(3):
    pass

print("\n🔄 NORMAL FOR LOOP TARGET")

print(f"loop_value after loop → {loop_value}")
print("🧠 Normal for loops do not create a new lexical scope.")


# ============================================================
# 🎯 25 — Set Normalization
# ============================================================

raw_names = [
    "python",
    "Python",
    "PYTHON",
    "react",
    "React",
]

normalized_names = {
    name.lower()
    for name in raw_names
}

print("\n🎯 SET NORMALIZATION")
print(f"raw_names        → {raw_names}")
print(f"normalized_names → {normalized_names}")


# ============================================================
# 📚 26 — Dictionary from Two Lists
# ============================================================

keys = ["name", "age", "active"]
values = ["Kaushik", 25, True]

profile = {
    key: value
    for key, value in zip(keys, values)
}

print("\n📚 DICT FROM TWO LISTS")
print(f"👤 profile → {profile}")


# ============================================================
# 🔀 27 — Conditional Transformation
# ============================================================

users = [
    {"name": "A", "active": True},
    {"name": "B", "active": False},
    {"name": "C", "active": True},
]

statuses = [
    "🟢 Active" if user["active"] else "🔴 Inactive"
    for user in users
]

print("\n🔀 CONDITIONAL TRANSFORMATION")

print(f"🏷️ statuses → {statuses}")


# ============================================================
# 🧮 28 — Aggregation Without Materializing List
# ============================================================

prices = [100, 200, 50, 300]

total = sum(
    price
    for price in prices
    if price >= 100
)

print("\n🧮 AGGREGATION")
print(f"💰 qualifying total → {total}")


# ============================================================
# 📊 29 — Comprehension vs Normal Loop
# ============================================================

numbers = [1, 2, 3, 4]

# 🔄 Normal loop
loop_result = []

for number in numbers:
    if number % 2 == 0:
        loop_result.append(number ** 2)

# 🏗️ Comprehension
comprehension_result = [
    number ** 2
    for number in numbers
    if number % 2 == 0
]

print("\n📊 LOOP vs COMPREHENSION")

print(f"🔄 loop_result          → {loop_result}")
print(f"🏗️ comprehension_result → {comprehension_result}")


# ============================================================
# 🚀 30 — Production-Style API Data
# ============================================================

api_users = [
    {
        "id": 1,
        "name": "Kaushik",
        "active": True,
        "roles": ["admin", "developer"],
    },
    {
        "id": 2,
        "name": "Alex",
        "active": False,
        "roles": ["developer"],
    },
    {
        "id": 3,
        "name": "Sam",
        "active": True,
        "roles": ["editor"],
    },
]

# 🟢 Active users
active_users = [
    user
    for user in api_users
    if user["active"]
]

# 📚 Fast ID lookup
user_by_id = {
    user["id"]: user
    for user in api_users
}

# 👤 Active names
active_names = [
    user["name"]
    for user in api_users
    if user["active"]
]

# 🔐 All unique roles
all_roles = {
    role
    for user in api_users
    for role in user["roles"]
}

print("\n🚀 PRODUCTION-STYLE API DATA")

print(f"🟢 active_users → {active_users}")
print(f"📚 user_by_id   → {user_by_id}")
print(f"👤 active_names → {active_names}")
print(f"🔐 all_roles    → {all_roles}")


# ============================================================
# ⚡ 31 — Generator for Lazy Large-Data Processing
# ============================================================

large_numbers = range(1_000_000)

even_sum = sum(
    number
    for number in large_numbers
    if number % 2 == 0
)

print("\n⚡ LAZY LARGE-DATA PROCESSING")
print(f"➕ Sum of first 1,000,000 even integers → {even_sum}")


# ============================================================
# 🧩 32 — Matrix Transpose
# ============================================================

matrix = [
    [1, 2, 3],
    [4, 5, 6],
]

transposed = [
    list(column)
    for column in zip(*matrix)
]

print("\n🧩 MATRIX TRANSPOSE")
print(f"📊 matrix     → {matrix}")
print(f"🔄 transposed → {transposed}")


# ============================================================
# 🧪 33 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

prediction_1 = [
    x * 2
    for x in [1, 2, 3]
]

prediction_2 = {
    x: x ** 2
    for x in range(4)
}

prediction_3 = {
    x % 2
    for x in range(6)
}

prediction_4 = [
    (x, y)
    for x in range(2)
    for y in range(2)
]

prediction_5 = [
    "even" if x % 2 == 0 else "odd"
    for x in range(4)
]

print(f"1️⃣ → {prediction_1}")
print(f"2️⃣ → {prediction_2}")
print(f"3️⃣ → {prediction_3}")
print(f"4️⃣ → {prediction_4}")
print(f"5️⃣ → {prediction_5}")


# ============================================================
# ⚠️ 34 — Common Mistake Awareness
# ============================================================

print("\n⚠️ COMMON MISTAKE AWARENESS")

print("1️⃣ 🎯 Filter: [x for x in xs if condition]")
print("2️⃣ 🔀 Value selection: [A if condition else B for x in xs]")
print("3️⃣ 🧬 Comprehensions do not deep-copy nested mutable objects.")
print("4️⃣ 📖 Complex business logic may be clearer as a normal loop.")
print("5️⃣ 🌱 Generator expressions are lazy.")
print("6️⃣ 🔄 Nested comprehensions follow nested-loop order.")
print("7️⃣ 🧠 Comprehension variables do not normally leak to outer scope.")
print("8️⃣ 📊 Avoid creating a list when a lazy generator is sufficient.")


# ============================================================
# 🧠 35 — Master Mental Model
# ============================================================

print("\n" + "=" * 75)
print("🧠 COMPREHENSION MASTER MODEL")
print("=" * 75)

print(
    """
🏗️ COMPREHENSION
       │
       ├── 📥 Iterable
       │
       ├── 🔄 for
       │
       ├── 🎯 optional if filter
       │
       ├── 🧮 expression
       │
       └── 📦 result

📋 List  → eager collection
🔢 Set   → unique results
📚 Dict  → key/value results
🌱 Gen   → lazy values

🎯 Filter:
[x for x in xs if condition]

🔀 Transform:
[expression for x in xs]

🔀 Conditional:
[A if condition else B for x in xs]

🌱 Generator:
(expression for x in xs)
"""
)


# ============================================================
# 🎯 36 — Checklist
# ============================================================

checklist = [
    "🧠 Comprehension basics",
    "📋 List comprehension",
    "🔄 for part",
    "🎯 Filtering",
    "🔀 Conditional expression",
    "🔢 Set comprehension",
    "📚 Dict comprehension",
    "🌱 Generator expression",
    "🔁 Nested comprehensions",
    "🧩 Multiple conditions",
    "🔢 range()",
    "📦 enumerate()",
    "🔗 zip()",
    "🎁 Structured data",
    "🧹 Flattening",
    "🧬 Mutable aliasing",
    "📋 Shallow copying",
    "🧠 Comprehension scope",
    "⚡ any/all/sum",
    "📊 Dict filtering",
    "🔢 Set normalization",
    "🧩 Matrix transpose",
    "🏗️ Production patterns",
    "🧪 Prediction",
    "⚠️ Readability decisions",
]

print("\n🎯 COMPREHENSION CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 75)
print("🚀 Python Comprehensions practice completed successfully!")
print("=" * 75)
