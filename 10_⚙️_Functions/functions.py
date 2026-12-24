"""
⚙️ Python Functions — Complete Practice
=======================================

Covers:
🧠 Function basics
def / function definition
📞 Function calls
📥 Parameters
📤 Arguments
🎯 Positional arguments
🏷️ Keyword arguments
⭐ Default parameters
*args
**kwargs
/ Positional-only parameters
* Keyword-only parameters
🔙 return
🚫 Implicit None
🔄 Multiple return values
📝 Docstrings
🏷️ Type hints
🌍 Global scope
⚙️ Local scope
🔗 nonlocal
🥇 First-class functions
🧩 Higher-order functions
⚡ lambda
🧠 Closures
🔄 Recursion
🌱 Generators / yield
📞 Callbacks
🧰 map / filter / sorted
🧬 Function metadata
🧠 Nested functions
🪄 Decorator connection
🧪 Function tracing
⚠️ Mutable default argument
🏗️ Production-style functions
"""

from typing import Callable, Iterable


# ============================================================
# ⚙️ 01 — Basic Function
# ============================================================

def greet():
    """👋 Return a basic greeting."""
    return "Hello Python!"


print("⚙️ Python Functions")
print("=" * 70)

print(f"📞 greet() → {greet()}")


# ============================================================
# 📥 02 — Parameters + 📤 Return
# ============================================================

def add(a, b):
    """➕ Add two values."""
    return a + b


print("\n📥 PARAMETERS + 📤 RETURN")
print(f"➕ add(10, 20) → {add(10, 20)}")


# ============================================================
# 🎯 03 — Positional Arguments
# ============================================================

def describe_user(name, age):
    return f"👤 {name} | 🎂 {age}"


print("\n🎯 POSITIONAL ARGUMENTS")
print(describe_user("Kaushik", 25))


# ============================================================
# 🏷️ 04 — Keyword Arguments
# ============================================================

print("\n🏷️ KEYWORD ARGUMENTS")

print(
    describe_user(
        name="Kaushik",
        age=25,
    )
)


# ============================================================
# ⭐ 05 — Default Parameters
# ============================================================

def welcome(name="Guest"):
    return f"👋 Welcome, {name}!"


print("\n⭐ DEFAULT PARAMETERS")

print(welcome())
print(welcome("Kaushik"))


# ============================================================
# ⭐ 06 — Mutable Default Argument Pitfall
# ============================================================

def unsafe_add_item(item, items=[]):
    """
    ⚠️ Demonstration only.

    The same default list can be reused across calls.
    """
    items.append(item)
    return items


print("\n⚠️ MUTABLE DEFAULT ARGUMENT")

print(unsafe_add_item("A"))
print(unsafe_add_item("B"))


# ✅ Safe pattern
def safe_add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items


print("✅ Safe pattern:")
print(safe_add_item("A"))
print(safe_add_item("B"))


# ============================================================
# *args 07 — Variable Positional Arguments
# ============================================================

def total(*numbers):
    """➕ Accept any number of positional arguments."""
    return sum(numbers)


print("\n*args")

print(f"total(10, 20, 30) → {total(10, 20, 30)}")


# ============================================================
# **kwargs 08 — Variable Keyword Arguments
# ============================================================

def describe_details(**details):
    """📦 Capture keyword arguments in a dictionary."""
    return details


print("\n**kwargs")

print(
    describe_details(
        name="Kaushik",
        age=25,
        active=True,
    )
)


# ============================================================
# / 09 — Positional-Only
# ============================================================

def positional_only(name, /, age):
    return f"{name} is {age}"


print("\n/ POSITIONAL-ONLY")

print(
    positional_only(
        "Kaushik",
        age=25,
    )
)


# ============================================================
# * 10 — Keyword-Only
# ============================================================

def keyword_only(name, *, age, active=True):
    return {
        "name": name,
        "age": age,
        "active": active,
    }


print("\n* KEYWORD-ONLY")

print(
    keyword_only(
        "Kaushik",
        age=25,
        active=True,
    )
)


# ============================================================
# 🔄 11 — Multiple Return Values
# ============================================================

def get_user():
    return "Kaushik", 25


name, age = get_user()

print("\n🔄 MULTIPLE RETURN VALUES")
print(f"📛 name → {name}")
print(f"🎂 age  → {age}")


# ============================================================
# 🚫 12 — Implicit None
# ============================================================

def print_message():
    print("🖨️ This function prints but does not return explicitly.")


print("\n🚫 IMPLICIT NONE")

none_result = print_message()

print(f"📤 Returned value → {none_result!r}")


# ============================================================
# 📝 13 — Docstrings
# ============================================================

def multiply(a, b):
    """✖️ Return the product of two numbers."""
    return a * b


print("\n📝 DOCSTRING")

print(f"__name__ → {multiply.__name__}")
print(f"__doc__  → {multiply.__doc__}")


# ============================================================
# 🏷️ 14 — Type Hints
# ============================================================

def calculate_total(
    price: float,
    quantity: int,
) -> float:
    """💰 Calculate product total."""
    return price * quantity


print("\n🏷️ TYPE HINTS")

print(
    f"calculate_total(99.5, 3) → "
    f"{calculate_total(99.5, 3)}"
)

print(
    f"🧾 Annotations → "
    f"{calculate_total.__annotations__}"
)


# ============================================================
# 🌍 15 — Global Variable
# ============================================================

GLOBAL_COUNT = 0


def increment_global():
    global GLOBAL_COUNT
    GLOBAL_COUNT += 1


print("\n🌍 GLOBAL")

increment_global()
increment_global()

print(f"GLOBAL_COUNT → {GLOBAL_COUNT}")


# ============================================================
# ⚙️ 16 — Local Variable
# ============================================================

def local_demo():
    local_value = 100
    return local_value


print("\n⚙️ LOCAL VARIABLE")
print(f"local_demo() → {local_demo()}")


# ============================================================
# 🔗 17 — nonlocal
# ============================================================

def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


print("\n🔗 NONLOCAL")

counter = make_counter()

print(counter())
print(counter())
print(counter())


# ============================================================
# 🥇 18 — First-Class Functions
# ============================================================

def say_hello():
    return "👋 Hello"


say_hi = say_hello

print("\n🥇 FIRST-CLASS FUNCTIONS")

print(f"say_hello() → {say_hello()}")
print(f"say_hi()    → {say_hi()}")


# ============================================================
# 🧩 19 — Higher-Order Function
# ============================================================

def execute(function):
    """📞 Accept a function and call it."""
    return function()


def hello():
    return "🚀 Higher-order function executed"


print("\n🧩 HIGHER-ORDER FUNCTION")

print(execute(hello))


# ============================================================
# ⚡ 20 — lambda
# ============================================================

square = lambda value: value * value
triple = lambda value: value * 3

print("\n⚡ LAMBDA")

print(f"square(5) → {square(5)}")
print(f"triple(5) → {triple(5)}")


# ============================================================
# 🧠 21 — Closure
# ============================================================

def make_multiplier(factor):

    def multiply_by_factor(value):
        return value * factor

    return multiply_by_factor


double = make_multiplier(2)
triple = make_multiplier(3)

print("\n🧠 CLOSURES")

print(f"double(10) → {double(10)}")
print(f"triple(10) → {triple(10)}")


# ============================================================
# 🔄 22 — Recursion
# ============================================================

def countdown(number):
    """🔄 Print countdown recursively."""

    # 🛑 Base case
    if number == 0:
        print("🚀 Go!")
        return

    print(f"⏳ {number}")

    # 🔄 Recursive call
    countdown(number - 1)


print("\n🔄 RECURSION")

countdown(3)


# ============================================================
# 🌱 23 — Generator / yield
# ============================================================

def generate_numbers(limit):
    """🌱 Yield values lazily."""
    for number in range(1, limit + 1):
        yield number


print("\n🌱 GENERATOR")

generator = generate_numbers(3)

print(f"🧬 Generator type → {type(generator).__name__}")

for number in generator:
    print(f"   🌱 {number}")


# ============================================================
# 📞 24 — Callback
# ============================================================

def process(value, callback):
    """📞 Call the provided callback."""
    return callback(value)


def double_value(value):
    return value * 2


print("\n📞 CALLBACK")

print(
    f"process(10, double_value) → "
    f"{process(10, double_value)}"
)


# ============================================================
# 🧰 25 — map / filter / sorted
# ============================================================

numbers = [1, 2, 3, 4, 5]

mapped = map(
    lambda x: x * 2,
    numbers,
)

filtered = filter(
    lambda x: x % 2 == 0,
    numbers,
)

users = [
    {"name": "A", "age": 30},
    {"name": "B", "age": 20},
    {"name": "C", "age": 25},
]

sorted_users = sorted(
    users,
    key=lambda user: user["age"],
)

print("\n🧰 FUNCTIONAL HELPERS")

print(f"map     → {list(mapped)}")
print(f"filter  → {list(filtered)}")
print(f"sorted  → {sorted_users}")


# ============================================================
# 🧠 26 — Nested Function
# ============================================================

def outer():
    """🧠 Function containing another function."""

    def inner():
        return "🔗 Inner function executed"

    return inner()


print("\n🧠 NESTED FUNCTION")

print(outer())


# ============================================================
# 🪄 27 — Decorator Connection
# ============================================================

def logger(function):

    def wrapper(*args, **kwargs):
        print("🟢 Before function")
        result = function(*args, **kwargs)
        print("🔴 After function")
        return result

    return wrapper


@logger
def decorated_greet(name):
    return f"👋 Hello, {name}!"


print("\n🪄 DECORATOR CONNECTION")

print(decorated_greet("Kaushik"))


# ============================================================
# 🧬 28 — Function Metadata
# ============================================================

def metadata_demo(value: int) -> int:
    """📝 Function metadata example."""
    return value * 2


print("\n🧬 FUNCTION METADATA")

print(f"__name__        → {metadata_demo.__name__}")
print(f"__doc__         → {metadata_demo.__doc__}")
print(f"__module__      → {metadata_demo.__module__}")
print(f"__annotations__ → {metadata_demo.__annotations__}")


# ============================================================
# 🧠 29 — Function Argument Binding
# ============================================================

def binding_demo(a, b, c=30):
    return a, b, c


print("\n🧠 ARGUMENT BINDING")

print(binding_demo(10, 20))
print(binding_demo(10, b=20))
print(binding_demo(a=10, b=20, c=40))


# ============================================================
# 🧪 30 — Function Tracing
# ============================================================

def trace_outer(x):
    print("1️⃣ trace_outer entered")

    y = x + 1

    print(f"2️⃣ y = {y}")

    def trace_inner():
        print("3️⃣ trace_inner entered")
        return y * 2

    print("4️⃣ returning trace_inner")
    return trace_inner


print("\n🧪 FUNCTION TRACING")

trace_function = trace_outer(10)

print("5️⃣ Calling returned function")
trace_result = trace_function()

print(f"6️⃣ Result = {trace_result}")


# ============================================================
# 🏗️ 31 — Production-Style Function
# ============================================================

def calculate_order_total(
    prices: Iterable[float],
    *,
    tax_rate: float = 0.18,
    discount: float = 0.0,
) -> float:
    """
    💰 Calculate an order total.

    subtotal + tax - discount
    """

    subtotal = sum(prices)
    tax = subtotal * tax_rate

    return subtotal + tax - discount


print("\n🏗️ PRODUCTION-STYLE FUNCTION")

order_total = calculate_order_total(
    [100.0, 200.0, 50.0],
    tax_rate=0.18,
    discount=20.0,
)

print(f"💰 Order total → {order_total:.2f}")


# ============================================================
# 🧩 32 — Complete Function Composition
# ============================================================

def clean_name(name: str) -> str:
    return name.strip().title()


def create_profile(name: str, age: int) -> dict:
    cleaned_name = clean_name(name)

    return {
        "name": cleaned_name,
        "age": age,
        "active": True,
    }


def format_profile(profile: dict) -> str:
    return (
        f"👤 {profile['name']} | "
        f"🎂 {profile['age']} | "
        f"✅ active={profile['active']}"
    )


print("\n🧩 FUNCTION COMPOSITION")

profile = create_profile("  kaushik  ", 25)

print(format_profile(profile))


# ============================================================
# 🧪 33 — Prediction Examples
# ============================================================

print("\n🧪 PREDICTION EXAMPLES")

print("1️⃣ add(10, 20) →", add(10, 20))

print("2️⃣ greet function object →", greet)

print("3️⃣ greet() result →", greet())

print("4️⃣ square(5) →", square(5))

print("5️⃣ double(10) →", double(10))

print("6️⃣ get_user() →", get_user())


# ============================================================
# ⚠️ 34 — Common Mistake Awareness
# ============================================================

print("\n⚠️ COMMON FUNCTION MISTAKES")

print("❌ greet     → references the function object")
print("✅ greet()   → calls the function")

print("❌ Missing return → often results in None")
print("✅ Explicit return when a result is needed")

print("❌ Mutable default list without intention")
print("✅ Use None sentinel pattern")

print("❌ Positional argument after keyword argument")
print("✅ Put positional arguments before keyword arguments")

print("❌ Deep recursive solution for every problem")
print("✅ Prefer iteration when it is clearer and safer")


# ============================================================
# 🧠 35 — Master Mental Model
# ============================================================

print("\n" + "=" * 70)
print("🧠 FUNCTION MASTER MODEL")
print("=" * 70)

print(
    """
⚙️ Function
   │
   ├── 📥 Parameters / Arguments
   │
   ├── 🧱 Execution Body
   │
   ├── 🧠 Local Scope
   │
   └── 📤 Return value / None

Advanced:
🥇 First-class object
🧩 Higher-order
⚡ Lambda
🧠 Closure
🔄 Recursion
🌱 Generator
📞 Callback
🪄 Decorator
"""
)


# ============================================================
# 🎯 36 — Checklist
# ============================================================

checklist = [
    "⚙️ Function definition",
    "📞 Function call",
    "📥 Parameters",
    "📤 Arguments",
    "🎯 Positional arguments",
    "🏷️ Keyword arguments",
    "⭐ Default parameters",
    "*args",
    "**kwargs",
    "/ Positional-only",
    "* Keyword-only",
    "🔙 return",
    "🚫 Implicit None",
    "🔄 Multiple returns",
    "📝 Docstrings",
    "🏷️ Type hints",
    "🌍 Global scope",
    "⚙️ Local scope",
    "🔗 nonlocal",
    "🥇 First-class functions",
    "🧩 Higher-order functions",
    "⚡ lambda",
    "🧠 Closures",
    "🔄 Recursion",
    "🌱 Generators",
    "📞 Callbacks",
    "🧰 map/filter/sorted",
    "🧬 Function metadata",
    "🧠 Nested functions",
    "🪄 Decorator connection",
    "🧪 Function tracing",
    "⚠️ Mutable default pitfall",
    "🏗️ Production design",
]

print("\n🎯 FUNCTION CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 70)
print("🚀 Python Functions practice completed successfully!")
print("=" * 70)
