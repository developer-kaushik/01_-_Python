"""
🌳 Python Scope — Complete Practice
===================================

Covers:
🧠 Scope
🗃️ Namespace
🌍 Global scope
⚙️ Local scope
🔗 Enclosing scope
🐍 Built-in scope
🧠 LEGB
🔍 Name resolution
🏷️ Name binding
🌑 Shadowing
🌍 global
🔗 nonlocal
🧩 Nested functions
🧠 Closures
🏛️ Class scope
🎭 Method scope
🔄 Comprehension scope
🌀 for-loop target scope
🚨 Exception variable behavior
🗑️ del
⚠️ UnboundLocalError
🚨 NameError
🔎 locals()
🌍 globals()
🐍 Built-in shadowing
⏳ Scope vs lifetime
🧪 Scope tracing
🏗️ Production scope design
"""

# ============================================================
# 🌍 01 — Global Scope
# ============================================================

global_message = "🌍 Global value"

print("🌳 Python Scope")
print("=" * 70)

print(global_message)


# ============================================================
# ⚙️ 02 — Local Scope
# ============================================================

def local_demo():
    local_message = "⚙️ Local value"
    print(local_message)


print("\n⚙️ LOCAL SCOPE")

local_demo()


# ============================================================
# 🌍 03 — Global Name Accessible Inside Function
# ============================================================

app_name = "DuoDive"


def show_global():
    print(f"🌍 app_name → {app_name}")


print("\n🌍 GLOBAL NAME LOOKUP")

show_global()


# ============================================================
# 🌑 04 — Shadowing
# ============================================================

x = "GLOBAL"


def shadow_demo():
    x = "LOCAL"
    print(f"⚙️ Inside function → {x}")


print("\n🌑 SHADOWING")

shadow_demo()
print(f"🌍 Outside function → {x}")


# ============================================================
# 🧠 05 — LEGB
# ============================================================

legb_value = "GLOBAL"


def outer():
    legb_value = "ENCLOSING"

    def inner():
        legb_value = "LOCAL"
        print(f"⚙️ Local → {legb_value}")

    inner()


print("\n🧠 LEGB — LOCAL FOUND FIRST")

outer()

print(
    """
🔎 Lookup order:
L → Local
E → Enclosing
G → Global
B → Built-in
"""
)


# ============================================================
# 🔗 06 — Enclosing Scope
# ============================================================

def enclosing_demo():
    message = "🔗 Enclosing value"

    def inner():
        print(message)

    inner()


print("\n🔗 ENCLOSING SCOPE")

enclosing_demo()


# ============================================================
# 🐍 07 — Built-in Scope
# ============================================================

def builtin_demo():
    values = [1, 2, 3]

    print(f"🐍 len(values) → {len(values)}")
    print(f"🐍 type(values) → {type(values).__name__}")


print("\n🐍 BUILT-IN SCOPE")

builtin_demo()


# ============================================================
# 🔍 08 — Name Resolution
# ============================================================

name = "🌍 global"


def resolution_outer():
    name = "🔗 enclosing"

    def resolution_inner():
        print(f"🔎 Resolved name → {name}")

    resolution_inner()


print("\n🔎 NAME RESOLUTION")

resolution_outer()


# ============================================================
# 🏷️ 09 — Name Binding / Rebinding
# ============================================================

value = 10

print("\n🏷️ NAME BINDING")

print(f"Before → value = {value}")

value = 20

print(f"After  → value = {value}")


# ============================================================
# 🌍 10 — global
# ============================================================

counter = 0


def increment_global():
    global counter
    counter += 1


print("\n🌍 GLOBAL KEYWORD")

increment_global()
increment_global()
increment_global()

print(f"counter → {counter}")


# ============================================================
# 🔗 11 — nonlocal
# ============================================================

def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


print("\n🔗 NONLOCAL")

counter_function = make_counter()

print(counter_function())
print(counter_function())
print(counter_function())


# ============================================================
# 🧩 12 — Nested Functions
# ============================================================

def outer_function():

    def inner_function():
        return "🧩 Inner function executed"

    return inner_function()


print("\n🧩 NESTED FUNCTIONS")

print(outer_function())


# ============================================================
# 🧠 13 — Closures
# ============================================================

def make_multiplier(factor):

    def multiply(value):
        return value * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

print("\n🧠 CLOSURES")

print(f"double(10) → {double(10)}")
print(f"triple(10) → {triple(10)}")


# ============================================================
# 🔍 14 — Closure Inspection
# ============================================================

def create_adder(amount):

    def add(value):
        return value + amount

    return add


add_ten = create_adder(10)

print("\n🔍 CLOSURE INSPECTION")

print(f"add_ten(5) → {add_ten(5)}")
print(f"__closure__ → {add_ten.__closure__}")

if add_ten.__closure__:
    for cell in add_ten.__closure__:
        print(f"📦 Captured value → {cell.cell_contents}")


# ============================================================
# 🏛️ 15 — Class Scope
# ============================================================

class User:
    role = "member"

    def show_role(self):
        message = f"🎭 Instance role → {self.role}"
        return message


user = User()

print("\n🏛️ CLASS SCOPE")

print(f"🏛️ User.role → {User.role}")
print(user.show_role())


# ============================================================
# 🎭 16 — Method Local Scope
# ============================================================

class Demo:

    class_value = "🏛️ Class value"

    def method(self):
        local_value = "⚙️ Method local value"

        print(local_value)
        print(self.class_value)


print("\n🎭 METHOD SCOPE")

Demo().method()


# ============================================================
# 🔄 17 — Comprehension Scope
# ============================================================

numbers = [value * 2 for value in range(3)]

print("\n🔄 COMPREHENSION SCOPE")

print(f"numbers → {numbers}")

try:
    print(value)
except NameError:
    print("✅ Comprehension variable is not available here.")


# ============================================================
# 🔄 18 — for Loop Variable Scope
# ============================================================

for loop_value in ["A", "B", "C"]:
    pass

print("\n🔄 FOR LOOP TARGET")

print(f"loop_value after loop → {loop_value}")
print("🧠 Normal for-loop target remains in the surrounding scope.")


# ============================================================
# 🚨 19 — Exception Variable Behavior
# ============================================================

print("\n🚨 EXCEPTION VARIABLE")

try:
    1 / 0

except ZeroDivisionError as error:
    print(f"Inside except → {error}")

try:
    print(error)
except NameError:
    print("✅ Exception target is cleared after the handler.")


# ============================================================
# 🗑️ 20 — del
# ============================================================

delete_value = 100

print("\n🗑️ DEL")

print(f"Before → {delete_value}")

del delete_value

try:
    print(delete_value)
except NameError:
    print("✅ delete_value binding was removed.")


# ============================================================
# ⚠️ 21 — UnboundLocalError
# ============================================================

scope_count = 10


def unbound_local_demo():
    """
    ⚠️ Assignment makes scope_count local to this function,
    so reading it before local assignment raises UnboundLocalError.
    """
    try:
        print(scope_count)
        scope_count = 20

    except UnboundLocalError as error:
        print(f"⚠️ Caught UnboundLocalError → {error}")


print("\n⚠️ UNBOUNDLOCALERROR")

unbound_local_demo()


# ============================================================
# ✅ 22 — Fix with global
# ============================================================

fixed_count = 10


def fixed_with_global():
    global fixed_count

    print(f"Before → {fixed_count}")
    fixed_count = 20
    print(f"After  → {fixed_count}")


print("\n✅ FIX WITH GLOBAL")

fixed_with_global()


# ============================================================
# ✅ 23 — Better Fix: Explicit Input/Output
# ============================================================

def update_count(current_count):
    return current_count + 10


print("\n✅ EXPLICIT INPUT / OUTPUT")

count = 10
count = update_count(count)

print(f"count → {count}")


# ============================================================
# 🚨 24 — NameError
# ============================================================

print("\n🚨 NAMEERROR")

try:
    print(undefined_name)
except NameError as error:
    print(f"✅ NameError caught → {error}")


# ============================================================
# 🔎 25 — locals()
# ============================================================

def inspect_locals():
    local_name = "Kaushik"
    local_age = 25

    print("\n🔎 LOCAL NAMESPACE")
    print(locals())


print("\n🔎 locals()")

inspect_locals()


# ============================================================
# 🌍 26 — globals()
# ============================================================

global_demo_value = 999

print("\n🌍 globals()")

print(
    f"global_demo_value → "
    f"{globals()['global_demo_value']}"
)


# ============================================================
# 🐍 27 — Built-in Shadowing Awareness
# ============================================================

print("\n🐍 BUILT-IN SHADOWING AWARENESS")

print("⚠️ Avoid naming variables: list, str, len, id, type, sum, etc.")

# Demonstration without actually shadowing a built-in:
list_value = [1, 2, 3]

print(f"✅ list_value → {list_value}")
print(f"🐍 len(list_value) → {len(list_value)}")


# ============================================================
# ⏳ 28 — Scope vs Lifetime
# ============================================================

def lifetime_demo():
    captured_value = "🧠 Captured"

    def inner():
        return captured_value

    return inner


print("\n⏳ SCOPE vs LIFETIME")

captured_function = lifetime_demo()

print(f"Captured result → {captured_function()}")
print(
    "🧠 The outer call ended, but the closure can retain access "
    "to the captured value."
)


# ============================================================
# 🧪 29 — LEGB Trace
# ============================================================

trace_name = "GLOBAL"


def trace_outer():
    trace_name = "ENCLOSING"

    def trace_inner():
        print(f"🔎 Found → {trace_name}")

    trace_inner()


print("\n🧪 LEGB TRACE")

trace_outer()

print(
    """
Expected lookup:
L → trace_inner local? ❌
E → trace_outer binding? ✅
G → not needed
B → not needed
"""
)


# ============================================================
# 🧪 30 — Deep Scope Trace
# ============================================================

x = "GLOBAL"


def level_one():
    x = "LEVEL 1"

    def level_two():
        x = "LEVEL 2"

        def level_three():
            print(f"🎯 level_three sees → {x}")

        level_three()

    level_two()


print("\n🧪 DEEP SCOPE TRACE")

level_one()


# ============================================================
# 🔗 31 — nonlocal State Mutation
# ============================================================

def create_score_manager():

    score = 0

    def add_points(points):
        nonlocal score

        score += points

        return score

    return add_points


print("\n🔗 NONLOCAL STATE")

add_points = create_score_manager()

print(f"🏆 +10 → {add_points(10)}")
print(f"🏆 +20 → {add_points(20)}")
print(f"🏆 +5  → {add_points(5)}")


# ============================================================
# 🏗️ 32 — Production Scope Design
# ============================================================

def calculate_total(price, tax_rate):
    """
    🏗️ Good scope design:
    explicit inputs + explicit output.
    """
    tax = price * tax_rate
    total = price + tax

    return total


print("\n🏗️ PRODUCTION SCOPE DESIGN")

price = 1000
tax_rate = 0.18

total = calculate_total(
    price,
    tax_rate,
)

print(f"💰 total → {total}")


# ============================================================
# 🧠 33 — Scope vs Namespace vs Object
# ============================================================

scope_value = [1, 2, 3]

print("\n🧠 SCOPE vs NAMESPACE vs OBJECT")

print(
    """
🌳 Scope
→ Where a name can be resolved.

🗃️ Namespace
→ Name → object mapping.

📦 Object
→ Runtime entity/value.
"""
)

print(f"🏷️ scope_value → {scope_value}")


# ============================================================
# 🎯 34 — Complete LEGB Demonstration
# ============================================================

built_in_demo = "GLOBAL VALUE"


def legb_demo():

    enclosing = "ENCLOSING VALUE"

    def inner():

        local = "LOCAL VALUE"

        print("\n🎯 LEGB VALUES")
        print(f"L → {local}")
        print(f"E → {enclosing}")
        print(f"G → {built_in_demo}")
        print(f"B → {len('Python')}")

    inner()


legb_demo()


# ============================================================
# ⚠️ 35 — Scope Mistake Awareness
# ============================================================

print("\n⚠️ SCOPE MISTAKE AWARENESS")

print("1️⃣ Assignment inside a function usually creates a local binding.")
print("2️⃣ Use global only when module-level rebinding is intentional.")
print("3️⃣ Use nonlocal for enclosing-function state.")
print("4️⃣ Avoid shadowing built-ins.")
print("5️⃣ Loops do not create a new lexical scope.")
print("6️⃣ Comprehension iteration variables have their own implicit scope.")
print("7️⃣ Scope and object lifetime are different concepts.")


# ============================================================
# 🧩 36 — Scope Decision Diagram
# ============================================================

print("\n" + "=" * 70)
print("🧩 SCOPE DECISION MODEL")
print("=" * 70)

print(
    """
🔎 Need to read a name?
   ↓
⚙️ Local?
   ↓ no
🔗 Enclosing?
   ↓ no
🌍 Global?
   ↓ no
🐍 Built-in?
   ↓ no
🚨 NameError

Need to REBIND?
   ↓
⚙️ Local by default
🌍 global → module-level binding
🔗 nonlocal → enclosing-function binding
"""
)


# ============================================================
# 🎯 37 — Scope Checklist
# ============================================================

checklist = [
    "🌳 Scope",
    "🗃️ Namespace",
    "⚙️ Local",
    "🔗 Enclosing",
    "🌍 Global",
    "🐍 Built-in",
    "🧠 LEGB",
    "🔍 Name resolution",
    "🏷️ Binding / rebinding",
    "🌑 Shadowing",
    "🌍 global",
    "🔗 nonlocal",
    "🧩 Nested functions",
    "🧠 Closures",
    "🏛️ Class scope",
    "🎭 Method scope",
    "🔄 Comprehension scope",
    "🔄 for-loop target",
    "🚨 Exception variable",
    "🗑️ del",
    "⚠️ UnboundLocalError",
    "🚨 NameError",
    "🔎 locals()",
    "🌍 globals()",
    "🐍 Built-in shadowing",
    "⏳ Scope vs lifetime",
    "🧪 LEGB tracing",
    "🏗️ Production scope design",
]

print("\n🎯 SCOPE CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 70)
print("🚀 Python Scope practice completed successfully!")
print("=" * 70)
