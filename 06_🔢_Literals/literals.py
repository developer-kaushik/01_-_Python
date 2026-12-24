"""
🔢 Python Literals — Complete Practice
======================================

Covers major literal forms with runnable examples.
"""

# ============================================================
# 🔢 Numeric literals
# ============================================================
integer_value = 100
float_value = 99.99
complex_value = 2 + 3j
binary_value = 0b1010
octal_value = 0o12
hex_value = 0xFF

print("🔢 Python Literals")
print("=" * 60)
print(f"🟢 Integer   : {integer_value}")
print(f"🔵 Float     : {float_value}")
print(f"🧪 Complex   : {complex_value}")
print(f"0️⃣ Binary   : {binary_value}")
print(f"0️⃣ Octal    : {octal_value}")
print(f"0️⃣ Hex      : {hex_value}")

# _ Numeric separators
one_million = 1_000_000
binary_grouped = 0b1010_1010
hex_grouped = 0xFF_FF

print("\n_ NUMERIC SEPARATORS")
print(one_million)
print(binary_grouped)
print(hex_grouped)

# ➕ / ➖ Unary operators
positive = +10
negative = -10
print("\n➕➖ UNARY OPERATORS")
print(positive, negative)

# ============================================================
# 🔤 String literals
# ============================================================
single_quoted = 'Python'
double_quoted = "Python"
multi_line = """
Line 1
Line 2
Line 3
"""
escaped = "Hello\nPython\t🐍"
raw_path = r"C:\new\test"
name = "Kaushik"
formatted = f"👋 Hello {name}"

print("\n🔤 STRING LITERALS")
print(single_quoted)
print(double_quoted)
print(multi_line)
print(escaped)
print(raw_path)
print(formatted)

# ============================================================
# ✅❌🚫 Special literals
# ============================================================
is_active = True
is_deleted = False
result = None

print("\n📌 SPECIAL LITERALS")
print(f"✅ True  : {is_active}")
print(f"❌ False : {is_deleted}")
print(f"🚫 None  : {result}")

# ============================================================
# 📦 Collection literals
# ============================================================
numbers_list = [1, 2, 3]
point_tuple = (10, 20)
single_tuple = (10,)
user_dict = {"name": "Kaushik", "age": 25}
number_set = {1, 2, 3, 3}
empty_dict = {}
empty_set = set()

print("\n📦 COLLECTION LITERALS")
print(f"📋 List          : {numbers_list}")
print(f"📦 Tuple         : {point_tuple}")
print(f"📦 One-item tuple: {single_tuple}")
print(f"📚 Dict          : {user_dict}")
print(f"🔢 Set           : {number_set}")
print(f"📚 {{}} type       : {type(empty_dict).__name__}")
print(f"🔢 set() type    : {type(empty_set).__name__}")
print(f"🧠 (10) type     : {type((10)).__name__}")

# ============================================================
# 🧩 Nested literals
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

print("\n🧩 NESTED LITERALS")
print(users)

# ============================================================
# 🔄 Literal vs constructor
# ============================================================
literal_int = 100
constructed_int = int("100")
literal_list = [1, 2, 3]
constructed_list = list((1, 2, 3))
literal_dict = {"a": 1}
constructed_dict = dict(a=1)

print("\n🔄 LITERAL vs CONSTRUCTOR")
print("🔢", literal_int, constructed_int)
print("📋", literal_list, constructed_list)
print("📚", literal_dict, constructed_dict)

# ============================================================
# 🧠 Type overview
# ============================================================
literals = {
    "integer": 42,
    "float": 3.14,
    "complex": 2 + 3j,
    "string": "Python",
    "bool": True,
    "none": None,
    "list": [1, 2],
    "tuple": (1, 2),
    "dict": {"a": 1},
    "set": {1, 2},
}

print("\n🧠 TYPE OVERVIEW")
for label, value in literals.items():
    print(f"   {label:8} → {value!r:20} → {type(value).__name__}")

# ============================================================
# 🧪 Prediction / edge cases
# ============================================================
print("\n🧪 EDGE CASES")
print(f"(10)  → {type((10)).__name__}")
print(f"(10,) → {type((10,)).__name__}")
print(f"{{}}   → {type({}).__name__}")
print(f"set() → {type(set()).__name__}")
print(f"0b1010 == 10 → {0b1010 == 10}")
print(f"0x0A == 10 → {0x0A == 10}")

# ============================================================
# 🏆 Master mental model
# ============================================================
print("\n" + "=" * 60)
print("🏆 LITERAL MASTER MODEL")
print("=" * 60)
print("📝 Source code → 🔢 Literal → 📦 Runtime value/object")
print("🔢 Numeric | 🔤 String | 📌 Special | 📦 Collection")

# ============================================================
# 🚀 Entry Point
# ============================================================
if __name__ == "__main__":
    print("\n🚀 Python Literals practice completed successfully!")