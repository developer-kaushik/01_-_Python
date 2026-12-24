"""
📚 Python Collections — Complete Practice
========================================

Covers:
🧠 Collection basics
📋 list
📦 tuple
📚 dict
🔢 set
🧊 frozenset
🔢 range
📐 Sequence / Mapping / Set
🧬 Mutable vs immutable
🔍 Indexing
✂️ Slicing
➕ Concatenation
🔁 Repetition
🔎 Membership
🔄 Iteration
🎁 Unpacking
⭐ Extended unpacking
📋 List methods
📦 Tuple methods
📚 Dict methods
🔢 Set operations
🧬 Hashability
🧠 Equality vs identity
📋 Shallow copy
🧬 Deep copy
📋 Aliasing
🧩 Nested collections
📊 Sorting
🧮 Aggregation
🔢 Counter
📚 defaultdict
🚪 deque
🗺️ ChainMap
📦 namedtuple
🧠 Collection protocols
⚠️ Common mistakes
🏗️ Production collection design
🧪 Prediction practice
"""

from collections import (
    ChainMap,
    Counter,
    defaultdict,
    deque,
    namedtuple,
)
from collections.abc import Container, Iterable, Mapping, Sequence
import copy


# ============================================================
# 🧠 01 — Collection Basics
# ============================================================

print("📚 Python Collections")
print("=" * 75)

skills = ["Python", "React", "SQL"]
point = (10, 20)
user = {"name": "Kaushik", "age": 25}
unique_numbers = {1, 2, 3}
number_range = range(5)

print(f"📋 list   → {skills}")
print(f"📦 tuple  → {point}")
print(f"📚 dict   → {user}")
print(f"🔢 set    → {unique_numbers}")
print(f"🔢 range  → {list(number_range)}")


# ============================================================
# 📋 02 — List
# ============================================================

skills = ["Python", "React", "SQL"]

print("\n📋 LIST")

skills.append("AWS")
print(f"➕ append  → {skills}")

skills.extend(["Docker", "Linux"])
print(f"➕ extend  → {skills}")

skills.insert(0, "Git")
print(f"📍 insert  → {skills}")

skills.remove("SQL")
print(f"🗑️ remove  → {skills}")

removed = skills.pop()
print(f"📤 pop     → removed={removed}, list={skills}")

print(f"🔎 index   → {skills.index('Python')}")
print(f"🔢 count   → {skills.count('Python')}")

skills.reverse()
print(f"🔄 reverse → {skills}")

skills.sort()
print(f"📊 sort    → {skills}")


# ============================================================
# 📦 03 — Tuple
# ============================================================

point = (10, 20)
values = (10, 20, 10, 30)
single_item_tuple = (10,)

print("\n📦 TUPLE")

print(f"📍 point             → {point}")
print(f"1️⃣ single item tuple → {single_item_tuple}")
print(f"🔢 count(10)         → {values.count(10)}")
print(f"🔎 index(20)         → {values.index(20)}")
print(f"🧊 mutable?          → {hasattr(point, 'append')}")


# ============================================================
# 📚 04 — Dictionary
# ============================================================

user = {
    "name": "Kaushik",
    "age": 25,
    "active": True,
}

print("\n📚 DICTIONARY")

print(f"👤 user           → {user}")
print(f"🔎 user['name']   → {user['name']}")
print(f"🛡️ user.get(...)   → {user.get('email')}")

user["email"] = "kaushik@example.com"

print(f"➕ Added email    → {user}")

user.update(
    {
        "age": 26,
        "role": "developer",
    }
)

print(f"🔄 update         → {user}")
print(f"🔑 keys           → {list(user.keys())}")
print(f"📦 values         → {list(user.values())}")
print(f"🧩 items          → {list(user.items())}")


# ============================================================
# 🔢 05 — Set
# ============================================================

numbers = {1, 2, 2, 3, 3, 4}

print("\n🔢 SET")

print(f"🎯 Unique set → {numbers}")

numbers.add(5)
print(f"➕ add        → {numbers}")

numbers.discard(99)
print(f"🛡️ discard    → {numbers}")

numbers.remove(5)
print(f"🗑️ remove     → {numbers}")


# ============================================================
# 🔢 06 — Set Operations
# ============================================================

python_skills = {"Python", "SQL", "Git"}
web_skills = {"React", "JavaScript", "Git"}

print("\n🔢 SET OPERATIONS")

print(f"∪ Union        → {python_skills | web_skills}")
print(f"∩ Intersection → {python_skills & web_skills}")
print(f"− Difference   → {python_skills - web_skills}")
print(f"^ Symmetric    → {python_skills ^ web_skills}")

print(
    f"📚 union()     → "
    f"{python_skills.union(web_skills)}"
)

print(
    f"🎯 intersection() → "
    f"{python_skills.intersection(web_skills)}"
)


# ============================================================
# 🧊 07 — frozenset
# ============================================================

permissions = frozenset(
    {"read", "write"}
)

print("\n🧊 FROZENSET")

print(f"Permissions → {permissions}")
print(f"Type        → {type(permissions).__name__}")


# ============================================================
# 🔢 08 — range
# ============================================================

even_numbers = range(2, 10, 2)

print("\n🔢 RANGE")

print(f"Range object → {even_numbers}")
print(f"As list      → {list(even_numbers)}")
print(f"Index [1]    → {even_numbers[1]}")
print(f"Length       → {len(even_numbers)}")


# ============================================================
# 📐 09 — Collection Categories / Protocols
# ============================================================

print("\n📐 COLLECTION PROTOCOLS")

test_list = [1, 2, 3]
test_tuple = (1, 2, 3)
test_dict = {"a": 1}
test_set = {1, 2, 3}

for value in [
    test_list,
    test_tuple,
    test_dict,
    test_set,
]:
    print(
        f"{type(value).__name__:10} | "
        f"Iterable={isinstance(value, Iterable)} | "
        f"Container={isinstance(value, Container)}"
    )

print(
    f"📋 list is Sequence → "
    f"{isinstance(test_list, Sequence)}"
)

print(
    f"📦 tuple is Sequence → "
    f"{isinstance(test_tuple, Sequence)}"
)

print(
    f"📚 dict is Mapping → "
    f"{isinstance(test_dict, Mapping)}"
)


# ============================================================
# 🧬 10 — Mutable vs Immutable
# ============================================================

mutable_list = [1, 2, 3]
immutable_tuple = (1, 2, 3)

print("\n🧬 MUTABLE vs IMMUTABLE")

mutable_list.append(4)

print(f"🧬 Mutable list → {mutable_list}")
print(f"🧊 Immutable tuple → {immutable_tuple}")


# ============================================================
# 🔍 11 — Indexing
# ============================================================

languages = [
    "Python",
    "JavaScript",
    "Go",
    "Rust",
]

print("\n🔍 INDEXING")

print(f"[0]  → {languages[0]}")
print(f"[1]  → {languages[1]}")
print(f"[-1] → {languages[-1]}")
print(f"[-2] → {languages[-2]}")


# ============================================================
# ✂️ 12 — Slicing
# ============================================================

numbers = [0, 1, 2, 3, 4, 5]

print("\n✂️ SLICING")

print(f"[1:4]   → {numbers[1:4]}")
print(f"[:3]    → {numbers[:3]}")
print(f"[3:]    → {numbers[3:]}")
print(f"[::2]   → {numbers[::2]}")
print(f"[::-1]  → {numbers[::-1]}")


# ============================================================
# ➕ 13 — Concatenation
# ============================================================

list_a = [1, 2]
list_b = [3, 4]

tuple_a = (1, 2)
tuple_b = (3, 4)

print("\n➕ CONCATENATION")

print(f"📋 list  → {list_a + list_b}")
print(f"📦 tuple → {tuple_a + tuple_b}")


# ============================================================
# 🔁 14 — Repetition
# ============================================================

print("\n🔁 REPETITION")

print(f"📋 [1, 2] * 3 → {[1, 2] * 3}")
print(f"🔤 'Hi ' * 3 → {'Hi ' * 3}")


# ============================================================
# ⚠️ 15 — Nested Repetition Aliasing
# ============================================================

bad_matrix = [[0] * 3] * 3

bad_matrix[0][0] = 1

print("\n⚠️ NESTED REPETITION ALIASING")

print(f"❌ bad_matrix → {bad_matrix}")

good_matrix = [
    [0] * 3
    for _ in range(3)
]

good_matrix[0][0] = 1

print(f"✅ good_matrix → {good_matrix}")


# ============================================================
# 🔎 16 — Membership
# ============================================================

skills = ["Python", "React"]

user = {
    "name": "Kaushik",
    "age": 25,
}

print("\n🔎 MEMBERSHIP")

print(f'"Python" in skills → {"Python" in skills}')
print(f'"Go" not in skills → {"Go" not in skills}')

print(f'"name" in user → {"name" in user}')
print(f'"Kaushik" in user → {"Kaushik" in user}')

print(
    f'"Kaushik" in user.values() → '
    f'{"Kaushik" in user.values()}'
)


# ============================================================
# 🔄 17 — Iteration
# ============================================================

print("\n🔄 ITERATION")

for skill in skills:
    print(f"🛠️ {skill}")

print("\n📚 DICT ITERATION")

for key, value in user.items():
    print(f"🔑 {key} → {value}")


# ============================================================
# 🎁 18 — Unpacking
# ============================================================

numbers = [10, 20, 30]

a, b, c = numbers

print("\n🎁 UNPACKING")

print(f"a → {a}")
print(f"b → {b}")
print(f"c → {c}")


# ============================================================
# ⭐ 19 — Extended Unpacking
# ============================================================

values = [1, 2, 3, 4, 5]

first, *middle, last = values

print("\n⭐ EXTENDED UNPACKING")

print(f"🥇 first  → {first}")
print(f"📦 middle → {middle}")
print(f"🥉 last   → {last}")


# ============================================================
# 🧠 20 — Equality vs Identity
# ============================================================

a = [1, 2]
b = [1, 2]
c = a

print("\n🧠 EQUALITY vs IDENTITY")

print(f"a == b → {a == b}")
print(f"a is b → {a is b}")
print(f"a is c → {a is c}")


# ============================================================
# 📋 21 — Aliasing
# ============================================================

original = [1, 2, 3]
alias = original

alias.append(4)

print("\n📋 ALIASING")

print(f"original → {original}")
print(f"alias    → {alias}")
print(f"same object? → {original is alias}")


# ============================================================
# 📋 22 — Shallow Copy
# ============================================================

original = [1, 2, 3]
shallow = original.copy()

shallow.append(4)

print("\n📋 SHALLOW COPY")

print(f"original → {original}")
print(f"shallow  → {shallow}")
print(f"same object? → {original is shallow}")


# ============================================================
# 🧬 23 — Shallow Copy with Nested Data
# ============================================================

original = [
    [1, 2],
    [3, 4],
]

shallow = original.copy()

shallow[0].append(99)

print("\n🧬 SHALLOW COPY + NESTED DATA")

print(f"original → {original}")
print(f"shallow  → {shallow}")

print(
    "🧠 Outer list is copied, nested inner list is shared."
)


# ============================================================
# 🧬 24 — Deep Copy
# ============================================================

original = [
    [1, 2],
    [3, 4],
]

deep = copy.deepcopy(original)

deep[0].append(99)

print("\n🧬 DEEP COPY")

print(f"original → {original}")
print(f"deep     → {deep}")

print(
    "✅ Nested objects are copied recursively where deepcopy supports it."
)


# ============================================================
# 🧩 25 — Nested Collections
# ============================================================

users = [
    {
        "name": "Kaushik",
        "skills": ["Python", "React"],
        "roles": {"admin", "developer"},
    },
    {
        "name": "Alex",
        "skills": ["Go", "SQL"],
        "roles": {"editor"},
    },
]

print("\n🧩 NESTED COLLECTIONS")

for user in users:
    print(f"👤 {user['name']}")
    print(f"   🛠️ skills → {user['skills']}")
    print(f"   🔐 roles  → {user['roles']}")


# ============================================================
# 📊 26 — sorted() vs list.sort()
# ============================================================

numbers = [3, 1, 2]

sorted_numbers = sorted(numbers)

print("\n📊 SORTING")

print(f"Original        → {numbers}")
print(f"sorted()        → {sorted_numbers}")

numbers.sort()

print(f".sort() result  → {numbers}")


# ============================================================
# 📊 27 — Custom Sorting
# ============================================================

users = [
    {"name": "A", "age": 30},
    {"name": "B", "age": 20},
    {"name": "C", "age": 25},
]

sorted_users = sorted(
    users,
    key=lambda user: user["age"],
)

print("\n📊 CUSTOM SORTING")

for user in sorted_users:
    print(f"👤 {user['name']} → {user['age']}")


# ============================================================
# 🧮 28 — Aggregation
# ============================================================

numbers = [10, 20, 30]

print("\n🧮 AGGREGATION")

print(f"📏 len → {len(numbers)}")
print(f"➕ sum → {sum(numbers)}")
print(f"⬇️ min → {min(numbers)}")
print(f"⬆️ max → {max(numbers)}")
print(f"✅ any → {any(numbers)}")
print(f"✅ all → {all(numbers)}")


# ============================================================
# 🔑 29 — Hashability
# ============================================================

hashable_tuple = (1, 2, 3)
hashable_string = "Python"

print("\n🔑 HASHABILITY")

print(f"hash(tuple)  → {hash(hashable_tuple)}")
print(f"hash(string) → {hash(hashable_string)}")

print("❌ list is unhashable and cannot be a dict key.")
print("❌ dict is unhashable and cannot be a set element.")
print("❌ set is unhashable and cannot be a dict key.")


# ============================================================
# 📚 30 — Dictionary Key Examples
# ============================================================

data = {
    "name": "Kaushik",
    1: "One",
    (10, 20): "Point",
}

print("\n📚 DICTIONARY KEY EXAMPLES")

for key, value in data.items():
    print(f"🔑 {key!r} → {value!r}")


# ============================================================
# 🔢 31 — Counter
# ============================================================

words = [
    "python",
    "react",
    "python",
    "sql",
    "python",
    "react",
]

counts = Counter(words)

print("\n🔢 COUNTER")

print(f"📊 counts → {counts}")
print(f"🐍 python → {counts['python']}")
print(f"🏆 most_common → {counts.most_common(2)}")


# ============================================================
# 📚 32 — defaultdict
# ============================================================

groups = defaultdict(list)

groups["python"].append("Kaushik")
groups["python"].append("Alex")
groups["react"].append("Sam")

print("\n📚 DEFAULTDICT")

print(dict(groups))
print(f"🐍 Python group → {groups['python']}")
print(f"🚀 New group   → {groups['new']}")


# ============================================================
# 🚪 33 — deque
# ============================================================

queue = deque(["A", "B"])

print("\n🚪 DEQUE")

queue.append("C")
queue.appendleft("START")

print(f"📦 queue → {queue}")

print(f"⬅️ popleft → {queue.popleft()}")
print(f"➡️ pop     → {queue.pop()}")
print(f"📦 queue  → {queue}")


# ============================================================
# 🗺️ 34 — ChainMap
# ============================================================

defaults = {
    "theme": "dark",
    "timeout": 30,
}

user_config = {
    "theme": "light",
}

config = ChainMap(
    user_config,
    defaults,
)

print("\n🗺️ CHAINMAP")

print(f"🎨 theme   → {config['theme']}")
print(f"⏱️ timeout → {config['timeout']}")


# ============================================================
# 📦 35 — namedtuple
# ============================================================

Point = namedtuple(
    "Point",
    ["x", "y"],
)

point = Point(10, 20)

print("\n📦 NAMEDTUPLE")

print(f"📍 point → {point}")
print(f"x → {point.x}")
print(f"y → {point.y}")


# ============================================================
# 🏗️ 36 — Production Collection Design
# ============================================================

users = [
    {
        "id": 1,
        "name": "Kaushik",
        "skills": ["Python", "React"],
    },
    {
        "id": 2,
        "name": "Alex",
        "skills": ["Go", "SQL"],
    },
    {
        "id": 3,
        "name": "Sam",
        "skills": ["Python", "AWS"],
    },
]

user_by_id = {
    user["id"]: user
    for user in users
}

print("\n🏗️ PRODUCTION COLLECTION DESIGN")

print(f"📋 users → {users}")
print(f"📚 user_by_id → {user_by_id}")
print(f"🔎 User 2 → {user_by_id[2]}")


# ============================================================
# 🧠 37 — Choosing Collections
# ============================================================

print("\n🧠 COLLECTION CHOICE GUIDE")

choices = [
    ("Ordered + mutable", "📋 list"),
    ("Ordered + immutable", "📦 tuple"),
    ("Key → value lookup", "📚 dict"),
    ("Unique membership", "🔢 set"),
    ("Immutable unique set", "🧊 frozenset"),
    ("Integer progression", "🔢 range"),
    ("Double-ended queue", "🚪 deque"),
    ("Frequency counting", "🔢 Counter"),
    ("Grouping with defaults", "📚 defaultdict"),
    ("Layered mappings", "🗺️ ChainMap"),
]

for requirement, collection in choices:
    print(f"❓ {requirement:25} → {collection}")


# ============================================================
# 🧪 38 — Collection Prediction
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

prediction_a = [1, 2]
prediction_b = prediction_a

prediction_b.append(3)

print(f"1️⃣ aliasing → a={prediction_a}, b={prediction_b}")

prediction_a = [1, 2]
prediction_b = prediction_a.copy()

prediction_b.append(3)

print(f"2️⃣ copy → a={prediction_a}, b={prediction_b}")

prediction_data = {
    "name": "Kaushik",
    "age": 25,
}

print(f"3️⃣ 'name' in dict → {'name' in prediction_data}")
print(f"4️⃣ 'Kaushik' in dict → {'Kaushik' in prediction_data}")

first, *middle, last = [1, 2, 3, 4, 5]

print(
    f"5️⃣ unpacking → "
    f"first={first}, middle={middle}, last={last}"
)


# ============================================================
# ⚠️ 39 — Common Mistakes
# ============================================================

print("\n⚠️ COMMON MISTAKE AWARENESS")

print("1️⃣ b = a creates an alias, not an independent copy.")
print("2️⃣ [[0] * 3] * 3 can alias inner rows.")
print("3️⃣ dict membership checks keys by default.")
print("4️⃣ set does not provide positional indexing.")
print("5️⃣ Do not rely on set iteration order.")
print("6️⃣ Mutable objects can change through aliases.")
print("7️⃣ Shallow copy does not recursively copy nested objects.")


# ============================================================
# 🧠 40 — Master Mental Model
# ============================================================

print("\n" + "=" * 75)
print("🧠 COLLECTION MASTER MODEL")
print("=" * 75)

print(
    """
📋 list
   → ordered + mutable

📦 tuple
   → ordered + immutable

📚 dict
   → key → value mapping

🔢 set
   → unique membership

🧊 frozenset
   → immutable unique membership

🔢 range
   → arithmetic progression

🚪 deque
   → efficient double-ended queue

🔢 Counter
   → frequency counting

📚 defaultdict
   → default-backed mapping

🗺️ ChainMap
   → layered mapping lookup
"""
)


# ============================================================
# 🎯 41 — Checklist
# ============================================================

checklist = [
    "🧠 Collection basics",
    "📋 list",
    "📦 tuple",
    "📚 dict",
    "🔢 set",
    "🧊 frozenset",
    "🔢 range",
    "📐 Sequence / Mapping / Set",
    "🧬 Mutable vs immutable",
    "🔍 Indexing",
    "✂️ Slicing",
    "➕ Concatenation",
    "🔁 Repetition",
    "🔎 Membership",
    "🔄 Iteration",
    "🎁 Unpacking",
    "⭐ Extended unpacking",
    "📋 List methods",
    "📦 Tuple methods",
    "📚 Dict methods",
    "🔢 Set operations",
    "🔑 Hashability",
    "🧠 Equality vs identity",
    "📋 Shallow copy",
    "🧬 Deep copy",
    "📋 Aliasing",
    "🧩 Nested collections",
    "📊 Sorting",
    "🧮 Aggregation",
    "🔢 Counter",
    "📚 defaultdict",
    "🚪 deque",
    "🗺️ ChainMap",
    "📦 namedtuple",
    "🧠 Collection protocols",
    "🏗️ Production design",
    "🧪 Prediction",
]

print("\n🎯 COLLECTION CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 75)
print("🚀 Python Collections practice completed successfully!")
print("=" * 75)
