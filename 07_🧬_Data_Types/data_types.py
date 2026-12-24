"""
🧬 Python Data Types — Complete Practice
=======================================

Covers:
🧠 Data type basics
📦 Object + type relationship
🔍 type()
✅ isinstance()
🔢 int
🔵 float
🧪 complex
🟢 bool
🚫 NoneType
🔤 str
📋 list
📦 tuple
🔢 range
📚 dict
🔢 set
🧊 frozenset
💾 bytes
🛠️ bytearray
🧩 memoryview
⚙️ function objects
🏛️ class / type
🌀 iterator
🌱 generator
🧬 mutability
🔄 rebinding
🆔 identity
🧮 equality
🔄 type conversion
🧠 duck typing
🏷️ type hints
⚠️ common mistakes
🧪 type prediction
"""

from decimal import Decimal

# ============================================================
# 🧠 01 — Basic Type Inspection
# ============================================================

integer_value = 100
float_value = 3.14
complex_value = 2 + 3j
boolean_value = True
none_value = None
string_value = "Python"

print("🧬 Python Data Types")
print("=" * 70)

basic_values = [
    integer_value,
    float_value,
    complex_value,
    boolean_value,
    none_value,
    string_value,
]

for value in basic_values:
    print(f"📦 {value!r:15} " f"→ 🧬 {type(value).__name__}")


# ============================================================
# 📦 02 — Object + Type Relationship
# ============================================================

age = 25

print("\n📦 OBJECT + TYPE")

print(f"🏷️ Name  : age")
print(f"📦 Value : {age}")
print(f"🧬 Type  : {type(age).__name__}")
print(f"🆔 ID    : {id(age)}")


# ============================================================
# 🔍 03 — type()
# ============================================================

print("\n🔍 type()")

print(type(10))
print(type(3.14))
print(type("Python"))
print(type(True))
print(type(None))


# ============================================================
# ✅ 04 — isinstance()
# ============================================================

print("\n✅ isinstance()")

value = 25

print(f"isinstance(value, int) → {isinstance(value, int)}")
print("isinstance(value, (int, float)) → " f"{isinstance(value, (int, float))}")


# ============================================================
# 🔢 05 — Numeric Types
# ============================================================

integer_value = 10
float_value = 10.5
complex_value = 2 + 3j

print("\n🔢 NUMERIC TYPES")

print(f"🟢 int     → {integer_value}")
print(f"🔵 float   → {float_value}")
print(f"🧪 complex → {complex_value}")


# ============================================================
# 🟢 06 — bool is a subclass of int
# ============================================================

print("\n🟢 BOOL + INT RELATIONSHIP")

print(f"type(True) is bool → {type(True) is bool}")
print(f"isinstance(True, int) → {isinstance(True, int)}")
print(f"True == 1 → {True == 1}")
print(f"False == 0 → {False == 0}")
print(f"type(True) is int → {type(True) is int}")


# ============================================================
# 🚫 07 — NoneType
# ============================================================

result = None

print("\n🚫 NoneType")

print(f"result → {result}")
print(f"type(result) → {type(result).__name__}")

if result is None:
    print("✅ result is None")


# ============================================================
# 🔤 08 — str
# ============================================================

name = "Kaushik"
message = "Hello Python"

print("\n🔤 str")

print(f"📛 name → {name}")
print(f"🔠 upper → {name.upper()}")
print(f"🔡 lower → {name.lower()}")
print(f"📏 length → {len(name)}")
print(f"🔢 index 0 → {name[0]}")
print(f"✂️ slice 0:4 → {name[0:4]}")


# ============================================================
# 📋 09 — list
# ============================================================

skills = ["Python", "React", "SQL"]
multiple_types_list = [10, 3.14, "Python", True, None]

print("\n📋 list")

print(f"Before → {skills}")

skills.append("AWS")

print(f"After  → {skills}")
print(f"🧬 Type → {type(skills).__name__}")
print(f"Multiple types list → {multiple_types_list}")


# ============================================================
# 📦 10 — tuple
# ============================================================

point = (10, 20)
single_item_tuple = (10,)

print("\n📦 tuple")

print(f"point → {point}")
print(f"single_item_tuple → {single_item_tuple}")
print(f"🧬 Type → {type(point).__name__}")
print(f"🧠 (10,) is tuple → {isinstance(single_item_tuple, tuple)}")


# ============================================================
# 🔢 11 — range
# ============================================================

number_range = range(1, 6)

print("\n🔢 range")

print(f"range object → {number_range}")
print(f"list(range) → {list(number_range)}")
print(f"🧬 Type → {type(number_range).__name__}")


# ============================================================
# 📚 12 — dict
# ============================================================

user = {
    "name": "Kaushik",
    "age": 25,
    "active": True,
}

print("\n📚 dict")

print(f"user → {user}")
print(f"user['name'] → {user['name']}")
print(f"🧬 Type → {type(user).__name__}")


# ============================================================
# 🔢 13 — set
# ============================================================

numbers_set = {1, 2, 3, 3}

print("\n🔢 set")

print(f"Set → {numbers_set}")
print(f"🧬 Type → {type(numbers_set).__name__}")


# ============================================================
# 🧊 14 — frozenset
# ============================================================

permissions = frozenset({"read", "write"})

print("\n🧊 frozenset")

print(f"Permissions → {permissions}")
print(f"🧬 Type → {type(permissions).__name__}")


# ============================================================
# 💾 15 — bytes
# ============================================================

byte_data = b"Python"

print("\n💾 bytes")

print(f"Data → {byte_data}")
print(f"Index 0 → {byte_data[0]}")
print(f"🧬 Type → {type(byte_data).__name__}")


# ============================================================
# 🛠️ 16 — bytearray
# ============================================================

mutable_bytes = bytearray(b"Python")

print("\n🛠️ bytearray")

print(f"Before → {mutable_bytes}")

mutable_bytes[0] = ord("p")

print(f"After  → {mutable_bytes}")
print(f"🧬 Type → {type(mutable_bytes).__name__}")


# ============================================================
# 🧩 17 — memoryview
# ============================================================

buffer = bytearray(b"Python")
view = memoryview(buffer)

print("\n🧩 memoryview")

print(f"View → {view}")
print(f"First byte → {view[0]}")
print(f"🧬 Type → {type(view).__name__}")


# ============================================================
# ⚙️ 18 — Functions are Objects
# ============================================================


def greet(name: str) -> str:
    return f"👋 Hello, {name}!"


print("\n⚙️ FUNCTION OBJECT")

print(f"greet('Kaushik') → {greet('Kaushik')}")
print(f"type(greet) → {type(greet).__name__}")

say_hello = greet

print(f"say_hello('Alex') → {say_hello('Alex')}")


# ============================================================
# 🏛️ 19 — Classes + type
# ============================================================


class User:
    def __init__(self, name: str, age: int = 22):
        self.name = name
        self.age = age


user_object = User("Kaushik", 22)

print("\n🏛️ CLASS + INSTANCE")

print(f"📦 user_object → {user_object}")
print(f"🧬 type(user_object) → {type(user_object).__name__}")
print(f"🧬 type(User) → {type(User).__name__}")
print(f"✅ isinstance(user_object, User) → {isinstance(user_object, User)}")


# ============================================================
# 🌀 20 — Iterator
# ============================================================

iterator = iter([10, 20, 30])

print("\n🌀 ITERATOR")

print(f"🧬 Type → {type(iterator).__name__}")
print(f"next() → {next(iterator)}")
print(f"next() → {next(iterator)}")
print(f"next() → {next(iterator)}")


# ============================================================
# 🌱 21 — Generator
# ============================================================


def generate_numbers():
    yield 1
    yield 2
    yield 3


generator = generate_numbers()

print("\n🌱 GENERATOR")

print(f"🧬 Type → {type(generator).__name__}")

for number in generator:
    print(f"   🌱 {number}")


# ============================================================
# 🧬 22 — Mutability
# ============================================================

mutable_list = [1, 2]
immutable_string = "Python"

print("\n🧬 MUTABILITY")

mutable_list.append(3)

print(f"✅ list after mutation → {mutable_list}")
print(f"🧊 str → {immutable_string}")

print("📌 Common mutable types: list, dict, set, bytearray")
print(
    "📌 Common immutable types: int, float, complex, bool, "
    "str, tuple, range, frozenset, bytes, NoneType"
)


# ============================================================
# 🔄 23 — Mutation vs Rebinding
# ============================================================

items = [1, 2]

print("\n🔄 MUTATION vs REBINDING")

print(f"Before mutation → {items}")
items.append(3)
print(f"After mutation  → {items}")

items = [10, 20]

print(f"After rebinding → {items}")

print("""
🧬 Mutation:
   Same object → state changes

🔄 Rebinding:
   Same name → new object
""")


# ============================================================
# 📋 24 — Aliasing
# ============================================================

a = [1, 2, 3]
b = a

print("\n📋 ALIASING")

print(f"a → {a}")
print(f"b → {b}")
print(f"a is b → {a is b}")

b.append(4)

print(f"After b.append(4):")
print(f"a → {a}")
print(f"b → {b}")


# ============================================================
# 🧮 25 — Equality vs Identity
# ============================================================

list_a = [1, 2]
list_b = [1, 2]

print("\n🧮 EQUALITY vs IDENTITY")

print(f"list_a == list_b → {list_a == list_b}")
print(f"list_a is list_b → {list_a is list_b}")

print("== → value/equality comparison")
print("is → object identity comparison")


# ============================================================
# 🔍 26 — id()
# ============================================================

obj_a = []
obj_b = obj_a

print("\n🔍 id()")

print(f"id(obj_a) → {id(obj_a)}")
print(f"id(obj_b) → {id(obj_b)}")
print(f"obj_a is obj_b → {obj_a is obj_b}")


# ============================================================
# 🔄 27 — Type Conversion
# ============================================================

age_text = "25"
age = int(age_text)

price_text = "99.99"
price = float(price_text)

number = 100
number_text = str(number)

letters = list("ABC")
tuple_value = tuple([1, 2, 3])
set_value = set([1, 1, 2, 3])

print("\n🔄 TYPE CONVERSION")

print(f'"25" → int → {age}')
print(f'"99.99" → float → {price}')
print(f"100 → str → {number_text!r}")
print(f'"ABC" → list → {letters}')
print(f"[1,2,3] → tuple → {tuple_value}")
print(f"[1,1,2,3] → set → {set_value}")


# ============================================================
# 💰 28 — float vs Decimal
# ============================================================

float_result = 0.1 + 0.2
decimal_result = Decimal("0.1") + Decimal("0.2")

print("\n💰 FLOAT vs DECIMAL")

print(f"float 0.1 + 0.2 → {float_result}")
print(f"Decimal('0.1') + Decimal('0.2') → {decimal_result}")

print(
    "🧠 Decimal is useful when exact decimal arithmetic "
    "is required by the application."
)


# ============================================================
# 🧠 29 — Duck Typing
# ============================================================


def print_length(value):
    print(f"📏 Length → {len(value)}")


print("\n🧠 DUCK TYPING")

print_length("Python")
print_length([1, 2, 3])
print_length((10, 20, 30))

print(
    "💡 Function cares about required behavior (len), " "not one exact concrete type."
)


# ============================================================
# 🏷️ 30 — Type Hints
# ============================================================


def add_numbers(a: int, b: int) -> int:
    return a + b


typed_result = add_numbers(10, 20)

print("\n🏷️ TYPE HINTS")

print(f"add_numbers(10, 20) → {typed_result}")
print("🧠 Type hints improve readability and static analysis.")
print("⚠️ They do not automatically enforce runtime argument types.")


# ============================================================
# 🔍 31 — type() vs isinstance()
# ============================================================


class Animal:
    pass


class Dog(Animal):
    pass


dog = Dog()

print("\n🔍 type() vs isinstance()")

print(f"type(dog) is Dog → {type(dog) is Dog}")
print(f"isinstance(dog, Dog) → {isinstance(dog, Dog)}")
print(f"isinstance(dog, Animal) → {isinstance(dog, Animal)}")
print(f"type(dog) is Animal → {type(dog) is Animal}")


# ============================================================
# 🧪 32 — Type Prediction
# ============================================================

prediction_values = [
    10,
    10.0,
    2 + 3j,
    True,
    None,
    "Python",
    [1, 2],
    (1, 2),
    range(3),
    {"a": 1},
    {1, 2},
    frozenset({1, 2}),
    b"abc",
    bytearray(b"abc"),
]

print("\n🧪 TYPE PREDICTION")

for value in prediction_values:
    print(f"{value!r:25} " f"→ {type(value).__name__:12}")


# ============================================================
# ⚠️ 33 — Common Mistake Awareness
# ============================================================

print("\n⚠️ COMMON MISTAKE AWARENESS")

print("1️⃣ input() normally returns str")
input_example = "25"
print(f"   {input_example!r} → " f"{type(input_example).__name__}")

print("2️⃣ Use == for normal equality")
print("3️⃣ Use is for identity checks such as None")
print("4️⃣ list is mutable, tuple is immutable")
print("5️⃣ bool is a subclass of int")
print("6️⃣ type hints are not automatic runtime validation")


# ============================================================
# 🧩 34 — Complete Data Type Map
# ============================================================

print("\n" + "=" * 70)
print("🧩 DATA TYPE MAP")
print("=" * 70)

print("""
🔢 Numeric
   ├── int
   ├── float
   ├── complex
   └── bool

🔤 Text
   └── str

📦 Collections
   ├── list
   ├── tuple
   ├── range
   ├── dict
   ├── set
   └── frozenset

💾 Binary
   ├── bytes
   ├── bytearray
   └── memoryview

⚙️ Callable / Runtime
   ├── function
   ├── class / type
   ├── iterator
   └── generator

🚫 Special
   └── NoneType
""")


# ============================================================
# 🎯 35 — Master Checklist
# ============================================================

checklist = [
    "🧠 Data type meaning",
    "📦 Object + type relationship",
    "🔍 type()",
    "✅ isinstance()",
    "🟢 int",
    "🔵 float",
    "🧪 complex",
    "✅ bool",
    "🚫 NoneType",
    "🔤 str",
    "📋 list",
    "📦 tuple",
    "🔢 range",
    "📚 dict",
    "🔢 set",
    "🧊 frozenset",
    "💾 bytes",
    "🛠️ bytearray",
    "🧩 memoryview",
    "⚙️ function objects",
    "🏛️ class / type",
    "🌀 iterator",
    "🌱 generator",
    "🧬 mutability",
    "🔄 mutation vs rebinding",
    "📋 aliasing",
    "🆔 identity",
    "🧮 equality",
    "🔄 type conversion",
    "🧠 duck typing",
    "🏷️ type hints",
    "🧪 type prediction",
]

print("\n🎯 DATA TYPE CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 70)
print("🚀 Python Data Types practice completed successfully!")
print("=" * 70)
