"""
📦 Python Variables — Complete Practice
=======================================

Covers:
🏷️ Names
📦 Objects
🔗 References / Binding
= Assignment
🔄 Rebinding
🧬 Dynamic Typing
📝 Naming Rules
🐍 snake_case
🔡 Case Sensitivity
📦 Multiple Assignment
🎁 Unpacking
* Extended Unpacking
🔁 Swapping
🚫 None
✅ Constants Convention
🌍 global
⚙️ Local Variables
🔗 nonlocal
🧬 Mutable Objects
🧊 Immutable Objects
📋 Aliasing
🧠 Identity
🧮 Equality
🔍 id()
🗑️ del
📥 input()
🔄 Type Conversion
🧪 Variable Tracing
"""

# ============================================================
# 📝 01 — Basic Names / Objects / Assignment
# ============================================================

age = 25
name = "Kaushik"
active = True

print("🐍 Python Variables")
print("=" * 60)

print(f"🏷️ name  = {name}")
print(f"🏷️ age   = {age}")
print(f"🏷️ active = {active}")

print(f"🧬 name type   = {type(name).__name__}")
print(f"🧬 age type    = {type(age).__name__}")
print(f"🧬 active type = {type(active).__name__}")


# ============================================================
# 🔗 02 — Names → Objects
# ============================================================

x = 100

print("\n🔗 NAME → OBJECT")
print(f"x = {x}")
print(f"🧬 type(x) = {type(x).__name__}")
print(f"🧠 id(x)   = {id(x)}")


# ============================================================
# 🔄 03 — Rebinding
# ============================================================

value = 10
print(f"\n🔄 Rebinding step 1: value = {value}")

value = 20
print(f"🔄 Rebinding step 2: value = {value}")

value = "Python"
print(f"🔄 Rebinding step 3: value = {value}")

print(f"🧬 Final type: {type(value).__name__}")


# ============================================================
# 🧬 04 — Dynamic Typing
# ============================================================

dynamic_value = 100
print("\n🧬 DYNAMIC TYPING")
print(f"🔢 {dynamic_value} → {type(dynamic_value).__name__}")

dynamic_value = "100"
print(f'🔤 "{dynamic_value}" → {type(dynamic_value).__name__}')

dynamic_value = [1, 2, 3]
print(f"📋 {dynamic_value} → {type(dynamic_value).__name__}")


# ============================================================
# 🔡 05 — Case Sensitivity
# ============================================================

age = 25
Age = 30
AGE = 40

print("\n🔡 CASE SENSITIVITY")
print(f"age = {age}")
print(f"Age = {Age}")
print(f"AGE = {AGE}")
print("⚠️ age, Age and AGE are different names.")


# ============================================================
# 📦 06 — Multiple Assignment
# ============================================================

x, y = 10, 20

print("\n📦 MULTIPLE ASSIGNMENT")
print(f"x = {x}")
print(f"y = {y}")

name, age, active = "Kaushik", 25, True

print(f"👤 {name}")
print(f"🎂 {age}")
print(f"✅ {active}")


# ============================================================
# 🎁 07 — Unpacking
# ============================================================

numbers = [10, 20, 30]

a, b, c = numbers

print("\n🎁 UNPACKING")
print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")

letters = "ABC"

first, second, third = letters

print(f"🔤 first  = {first}")
print(f"🔤 second = {second}")
print(f"🔤 third  = {third}")


# ============================================================
# * 08 — Extended Unpacking
# ============================================================

values = [1, 2, 3, 4, 5]

first, *middle, last = values

print("\n* EXTENDED UNPACKING")
print(f"🥇 first  = {first}")
print(f"📦 middle = {middle}")
print(f"🥉 last   = {last}")

first_value, *rest = [10, 20, 30, 40]

print(f"🥇 first_value = {first_value}")
print(f"📦 rest        = {rest}")


# ============================================================
# 🔁 09 — Swapping
# ============================================================

left = 10
right = 20

print("\n🔁 SWAPPING")
print(f"Before → left={left}, right={right}")

left, right = right, left

print(f"After  → left={left}, right={right}")


# ============================================================
# 🚫 10 — None
# ============================================================

result = None

print("\n🚫 NONE")

if result is None:
    print("✅ result has no value yet")


# ============================================================
# ✅ 11 — Constants Convention
# ============================================================

MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30
APP_NAME = "DuoDive"

print("\n✅ CONSTANT CONVENTION")
print(f"🔁 MAX_RETRIES = {MAX_RETRIES}")
print(f"⏱️ DEFAULT_TIMEOUT = {DEFAULT_TIMEOUT}")
print(f"📱 APP_NAME = {APP_NAME}")


# ============================================================
# 🌍 12 — Global Variable
# ============================================================

GLOBAL_COUNT = 0


def increment_global():
    global GLOBAL_COUNT
    GLOBAL_COUNT += 1


increment_global()
increment_global()

print("\n🌍 GLOBAL")
print(f"GLOBAL_COUNT = {GLOBAL_COUNT}")


# ============================================================
# ⚙️ 13 — Local Variable
# ============================================================

def local_demo():
    local_value = 100
    print(f"⚙️ Inside function → local_value = {local_value}")


local_demo()


# ============================================================
# 🔗 14 — nonlocal
# ============================================================

def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


counter = make_counter()

print("\n🔗 NONLOCAL")
print(f"Counter 1 → {counter()}")
print(f"Counter 2 → {counter()}")
print(f"Counter 3 → {counter()}")


# ============================================================
# 🧬 15 — Mutable Object
# ============================================================

numbers = [1, 2, 3]

print("\n🧬 MUTABLE OBJECT")
print(f"Before mutation → {numbers}")

numbers.append(4)

print(f"After mutation  → {numbers}")


# ============================================================
# 🧊 16 — Immutable Object
# ============================================================

number = 10

print("\n🧊 IMMUTABLE OBJECT")
print(f"Before → number = {number}")

number += 1

print(f"After  → number = {number}")
print("🧠 Name is rebound to the new result.")


# ============================================================
# 📋 17 — Aliasing
# ============================================================

a = [1, 2, 3]
b = a

print("\n📋 ALIASING")
print(f"a = {a}")
print(f"b = {b}")
print(f"🧠 a is b → {a is b}")

b.append(4)

print(f"After b.append(4):")
print(f"a = {a}")
print(f"b = {b}")


# ============================================================
# 📋 18 — Independent Copy
# ============================================================

original = [1, 2, 3]
copied = original.copy()

copied.append(4)

print("\n📋 INDEPENDENT COPY")
print(f"original = {original}")
print(f"copied   = {copied}")
print(f"🧠 original is copied → {original is copied}")


# ============================================================
# 🧠 19 — Identity vs Equality
# ============================================================

list_a = [1, 2]
list_b = [1, 2]

print("\n🧠 IDENTITY vs EQUALITY")
print(f"list_a == list_b → {list_a == list_b}")
print(f"list_a is list_b → {list_a is list_b}")


# ============================================================
# 🔍 20 — id()
# ============================================================

identity_a = []
identity_b = identity_a

print("\n🔍 OBJECT IDENTITY")
print(f"id(identity_a) = {id(identity_a)}")
print(f"id(identity_b) = {id(identity_b)}")
print(f"identity_a is identity_b → {identity_a is identity_b}")


# ============================================================
# 🗑️ 21 — del
# ============================================================

delete_demo = [10, 20, 30]

print("\n🗑️ DEL")
print(f"Before → {delete_demo}")

del delete_demo[1]

print(f"After  → {delete_demo}")


# ============================================================
# 📥 22 — input() + 🔄 Type Conversion
# ============================================================

print("\n📥 INPUT + 🔄 TYPE CONVERSION")

# Change to interactive input if needed:
# user_name = input("👤 Enter your name: ")
# user_age = int(input("🎂 Enter your age: "))

# Non-interactive demonstration:
user_name = "Kaushik"
user_age = int("25")

print(f"👤 user_name = {user_name}")
print(f"🎂 user_age  = {user_age}")
print(f"🧬 user_age type = {type(user_age).__name__}")


# ============================================================
# 🧪 23 — Variable Tracing: Rebinding
# ============================================================

trace_x = 10
trace_y = trace_x
trace_x = 20

print("\n🧪 TRACE — REBINDING")
print(f"trace_x = {trace_x}")
print(f"trace_y = {trace_y}")

print("🧠 Mental model:")
print("   trace_x ───► 📦 20")
print("   trace_y ───► 📦 10")


# ============================================================
# 🧪 24 — Variable Tracing: Mutation
# ============================================================

trace_a = [1, 2]
trace_b = trace_a

trace_a.append(3)

print("\n🧪 TRACE — MUTATION")
print(f"trace_a = {trace_a}")
print(f"trace_b = {trace_b}")

print("🧠 Mental model:")
print("   trace_a ─────┐")
print("               ├──► 📦 [1, 2, 3]")
print("   trace_b ─────┘")


# ============================================================
# 🧠 25 — Mutation vs Rebinding
# ============================================================

# 🔄 Rebinding
rebind = [1, 2]
print("\n🔄 REBINDING")
print(f"Before → {rebind}")

rebind = [3, 4]

print(f"After  → {rebind}")

# 🧬 Mutation
mutate = [1, 2]
print("\n🧬 MUTATION")
print(f"Before → {mutate}")

mutate.append(3)

print(f"After  → {mutate}")


# ============================================================
# 📦 26 — Variable Inside a Function
# ============================================================

def calculate_total(price, quantity):
    total = price * quantity

    return total


price = 500
quantity = 3

total = calculate_total(price, quantity)

print("\n📦 FUNCTION VARIABLES")
print(f"💰 price    = {price}")
print(f"🔢 quantity = {quantity}")
print(f"🧮 total    = {total}")


# ============================================================
# 🏗️ 27 — Production-Style Example
# ============================================================

MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30


def create_profile(
    profile_name: str,
    profile_age: int,
    profile_skills: list[str],
) -> dict:
    profile = {
        "name": profile_name,
        "age": profile_age,
        "skills": profile_skills,
    }

    return profile


profile_name = "Kaushik"
profile_age = 25
profile_skills = ["Python", "JavaScript", "SQL"]

profile = create_profile(
    profile_name,
    profile_age,
    profile_skills,
)

print("\n🏗️ PRODUCTION-STYLE EXAMPLE")
print(f"📛 Name: {profile['name']}")
print(f"🎂 Age: {profile['age']}")
print(f"🛠️ Skills: {profile['skills']}")


# ============================================================
# 🎯 28 — Master Mental Model
# ============================================================

print("\n" + "=" * 60)
print("🎯 VARIABLE MASTER MENTAL MODEL")
print("=" * 60)

print(
    """
🏷️ name
   │
   │ 🔗 binding
   ▼
📦 object
   │
   ├── 🧬 type
   ├── 💾 state
   └── 🧠 identity

🔄 Rebinding:
name = new_object

🧬 Mutation:
object changes internally

==  → 📊 equality
is  → 🧠 identity
"""
)


# ============================================================
# ✅ 29 — Checklist
# ============================================================

checklist = [
    "🏷️ Names",
    "📦 Objects",
    "🔗 Binding / References",
    "= Assignment",
    "🔄 Rebinding",
    "🧬 Dynamic Typing",
    "📝 Naming Rules",
    "🐍 snake_case",
    "🔡 Case Sensitivity",
    "📦 Multiple Assignment",
    "🎁 Unpacking",
    "* Extended Unpacking",
    "🔁 Swapping",
    "🚫 None",
    "✅ Constant Convention",
    "🌍 global",
    "⚙️ Local Variables",
    "🔗 nonlocal",
    "🧬 Mutable Objects",
    "🧊 Immutable Objects",
    "📋 Aliasing",
    "🧠 Identity",
    "🧮 Equality",
    "🔍 id()",
    "🗑️ del",
    "📥 input()",
    "🔄 Type Conversion",
    "🧪 Variable Tracing",
    "🧬 Mutation vs Rebinding",
]

print("\n🎯 VARIABLES CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 60)
print("🚀 Python Variables practice completed successfully!")
print("=" * 60)
