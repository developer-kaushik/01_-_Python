"""
➕ Python Operators — Complete Practice
=====================================

Covers:
🧠 Operator + operand
🔢 Arithmetic
🔍 Comparison
🔗 Chained comparisons
🧠 Logical
🆔 Identity
🔎 Membership
💾 Bitwise
📦 Assignment
🔄 Augmented assignment
🧠 Walrus :=
🔀 Conditional expression
🧵 String operations
📋 Sequence operations
🧠 Operator overloading
📊 Precedence
🔗 Associativity
⚡ Short-circuiting
🎯 Truthiness
🧪 Prediction practice
⚠️ Common mistakes
"""

# ============================================================
# 🧠 01 — Operator + Operand
# ============================================================

a = 10
b = 20

result = a + b

print("➕ Python Operators")
print("=" * 70)
print(f"📦 Operand A → {a}")
print(f"📦 Operand B → {b}")
print(f"➕ Operator   → +")
print(f"📤 Result     → {result}")


# ============================================================
# 🔢 02 — Arithmetic Operators
# ============================================================

a = 10
b = 3

print("\n🔢 ARITHMETIC")

print(f"+  Addition       : {a + b}")
print(f"-  Subtraction    : {a - b}")
print(f"*  Multiplication : {a * b}")
print(f"/  Division       : {a / b}")
print(f"// Floor division : {a // b}")
print(f"%  Modulo         : {a % b}")
print(f"** Power          : {a ** b}")


# ============================================================
# ➕➖ 03 — Unary Operators
# ============================================================

number = 10

print("\n➕➖ UNARY OPERATORS")

print(f"+number → {+number}")
print(f"-number → {-number}")
print(f"~number → {~number}")


# ============================================================
# 🔍 04 — Comparison Operators
# ============================================================

x = 25
y = 18

print("\n🔍 COMPARISON")

print(f"x == y → {x == y}")
print(f"x != y → {x != y}")
print(f"x <  y → {x < y}")
print(f"x >  y → {x > y}")
print(f"x <= y → {x <= y}")
print(f"x >= y → {x >= y}")


# ============================================================
# 🔗 05 — Chained Comparisons
# ============================================================

age = 25

print("\n🔗 CHAINED COMPARISON")

print(f"18 <= age < 60 → {18 <= age < 60}")

# Conceptually:
print(
    f"18 <= age and age < 60 → "
    f"{18 <= age and age < 60}"
)


# ============================================================
# 🧠 06 — Logical Operators
# ============================================================

is_adult = True
has_id = True
is_admin = False

print("\n🧠 LOGICAL")

print(f"is_adult and has_id → {is_adult and has_id}")
print(f"is_admin or has_id  → {is_admin or has_id}")
print(f"not is_admin        → {not is_admin}")


# ============================================================
# 🧠 07 — and/or Return Operands
# ============================================================

print("\n🧠 AND / OR RETURN OPERANDS")

print(f'"Hello" and "Python" → {"Hello" and "Python"}')
print(f'"" or "Guest"        → {"" or "Guest"}')
print(f'0 or 100             → {0 or 100}')
print(f'10 and 100           → {10 and 100}')


# ============================================================
# 🆔 08 — Identity Operators
# ============================================================

list_a = [1, 2]
list_b = [1, 2]
list_c = list_a

print("\n🆔 IDENTITY")

print(f"list_a == list_b → {list_a == list_b}")
print(f"list_a is list_b → {list_a is list_b}")
print(f"list_a is list_c → {list_a is list_c}")

value = None

print(f"value is None → {value is None}")
print(f"value is not None → {value is not None}")


# ============================================================
# 🔎 09 — Membership Operators
# ============================================================

skills = ["Python", "React", "SQL"]
text = "Python Language"

user = {
    "name": "Kaushik",
    "age": 25,
}

print("\n🔎 MEMBERSHIP")

print(f'"Python" in skills → {"Python" in skills}')
print(f'"Go" not in skills → {"Go" not in skills}')
print(f'"Py" in text       → {"Py" in text}')
print(f'"name" in user     → {"name" in user}')

print("🧠 Dict membership checks keys by default.")


# ============================================================
# 💾 10 — Bitwise Operators
# ============================================================

bit_a = 5  # 101
bit_b = 3  # 011

print("\n💾 BITWISE")

print(f"5 & 3  → {bit_a & bit_b}")
print(f"5 | 3  → {bit_a | bit_b}")
print(f"5 ^ 3  → {bit_a ^ bit_b}")
print(f"~5     → {~bit_a}")
print(f"5 << 1 → {bit_a << 1}")
print(f"5 >> 1 → {bit_a >> 1}")

print(
    """
🧠 Binary:
5 → 101
3 → 011

AND → 001 = 1
OR  → 111 = 7
XOR → 110 = 6
"""
)


# ============================================================
# 📦 11 — Assignment
# ============================================================

count = 10

print("\n📦 ASSIGNMENT")

print(f"Initial count → {count}")

count = 20

print(f"After count = 20 → {count}")


# ============================================================
# 🔄 12 — Augmented Assignment
# ============================================================

value = 10

print("\n🔄 AUGMENTED ASSIGNMENT")

value += 5
print(f"+=  → {value}")

value -= 2
print(f"-=  → {value}")

value *= 2
print(f"*=  → {value}")

value /= 2
print(f"/=  → {value}")

value //= 2
print(f"//= → {value}")

value %= 3
print(f"%=  → {value}")

value **= 2
print(f"**= → {value}")


# ============================================================
# 💾 13 — Bitwise Augmented Assignment
# ============================================================

bits = 5

print("\n💾 BITWISE AUGMENTED")

bits &= 3
print(f"&= 3 → {bits}")

bits |= 2
print(f"|= 2 → {bits}")

bits ^= 1
print(f"^= 1 → {bits}")

bits <<= 1
print(f"<<= 1 → {bits}")

bits >>= 1
print(f">>= 1 → {bits}")


# ============================================================
# 🧠 14 — Walrus Operator
# ============================================================

print("\n🧠 WALRUS :=")

if (length := len("Python")) > 5:
    print(f"📏 length = {length}")

# Useful in a loop:
data = ["Python", "React", "SQL"]

while (item := data.pop() if data else None) is not None:
    print(f"📦 item = {item}")


# ============================================================
# 🔀 15 — Conditional Expression
# ============================================================

age = 25

status = "Adult" if age >= 18 else "Minor"

print("\n🔀 CONDITIONAL EXPRESSION")

print(f"🎂 age = {age}")
print(f"🏷️ status = {status}")


# ============================================================
# 🧵 16 — String Operators
# ============================================================

first_name = "Kaushik"
last_name = "Developer"

full_name = first_name + " " + last_name
line = "-" * 30

print("\n🧵 STRING OPERATORS")

print(f"🔗 Concatenation → {full_name}")
print(f"🔁 Repetition    → {line}")
print(f"🔎 Membership    → {'Python' in 'Python Language'}")


# ============================================================
# 📋 17 — Sequence Operators
# ============================================================

list_one = [1, 2]
list_two = [3, 4]

tuple_one = (1, 2)
tuple_two = (3, 4)

print("\n📋 SEQUENCE OPERATORS")

print(f"📋 List + → {list_one + list_two}")
print(f"📋 List * → {list_one * 2}")
print(f"📦 Tuple + → {tuple_one + tuple_two}")
print(f"📦 Tuple * → {tuple_one * 2}")


# ============================================================
# 🧠 18 — Operator Overloading
# ============================================================

class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount

    def __repr__(self):
        return f"Money({self.amount})"


money_a = Money(100)
money_b = Money(50)
money_c = money_a + money_b

print("\n🧠 OPERATOR OVERLOADING")

print(f"💰 money_a → {money_a}")
print(f"💰 money_b → {money_b}")
print(f"➕ money_a + money_b → {money_c}")
print(f"🧮 money_c == Money(150) → {money_c == Money(150)}")

print(
    """
🧠 a + b
   ↓
a.__add__(b)

🧠 a == b
   ↓
a.__eq__(b)
"""
)


# ============================================================
# 📊 19 — Precedence
# ============================================================

result_1 = 2 + 3 * 4
result_2 = (2 + 3) * 4

print("\n📊 PRECEDENCE")

print(f"2 + 3 * 4     → {result_1}")
print(f"(2 + 3) * 4   → {result_2}")

print("🧠 Parentheses explicitly change grouping.")


# ============================================================
# 🔗 20 — Associativity
# ============================================================

left_assoc = 10 - 3 - 2
right_assoc = 2 ** 3 ** 2

print("\n🔗 ASSOCIATIVITY")

print(f"10 - 3 - 2 → {left_assoc}")
print(f"2 ** 3 ** 2 → {right_assoc}")

print("🧠 Subtraction groups left-to-right.")
print("🧠 Exponentiation groups right-to-left.")


# ============================================================
# ⚡ 21 — Short-Circuiting
# ============================================================

def expensive_operation():
    print("💥 expensive_operation() executed")
    return True


print("\n⚡ SHORT-CIRCUITING")

print("Case 1: False and expensive_operation()")
result = False and expensive_operation()
print(f"📤 result → {result}")

print("\nCase 2: True or expensive_operation()")
result = True or expensive_operation()
print(f"📤 result → {result}")

print(
    "🧠 Notice: expensive_operation() is not called in either case."
)


# ============================================================
# 🎯 22 — Truthiness
# ============================================================

falsey_values = [
    False,
    None,
    0,
    0.0,
    0j,
    "",
    [],
    (),
    {},
    set(),
]

print("\n🎯 FALSEY VALUES")

for value in falsey_values:
    print(f"❌ {value!r:10} → bool = {bool(value)}")

truthy_values = [
    True,
    1,
    -1,
    "Python",
    [1],
    (1,),
    {"a": 1},
]

print("\n✅ TRUTHY VALUES")

for value in truthy_values:
    print(f"✅ {value!r:10} → bool = {bool(value)}")


# ============================================================
# 🧮 23 — Complex Expression
# ============================================================

a = 10
b = 5
c = 2

complex_result = (
    a + b * c
    > 15
    and "Python"
    or "Guest"
)

print("\n🧮 COMPLEX EXPRESSION")

print(f"Result → {complex_result}")

print(
    """
🧠 Evaluation idea:
1️⃣ b * c
2️⃣ a + result
3️⃣ comparison
4️⃣ and
5️⃣ or
"""
)


# ============================================================
# 🧪 24 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

predictions = {
    "2 + 3 * 4": 2 + 3 * 4,
    "2 ** 3 ** 2": 2 ** 3 ** 2,
    "10 // 4": 10 // 4,
    "-10 // 4": -10 // 4,
    "10 % 3": 10 % 3,
    '"A" and "B"': "A" and "B",
    '"" or "Guest"': "" or "Guest",
    "5 & 3": 5 & 3,
    "5 | 3": 5 | 3,
    "5 ^ 3": 5 ^ 3,
    "~5": ~5,
}

for expression, result in predictions.items():
    print(f"🧪 {expression:18} → {result!r}")


# ============================================================
# ⚠️ 25 — Common Mistakes
# ============================================================

print("\n⚠️ COMMON OPERATOR MISTAKES")

print("❌ '=' is assignment, not equality.")
print("✅ '==' checks equality.")

print("❌ 'is' should not replace normal value comparison.")
print("✅ Use '==' for value equality and 'is' for identity.")

print("❌ 10 / 4 is not 2.")
print("✅ 10 // 4 is 2.")

print("❌ and/or do not necessarily return True/False.")
print("✅ They can return one of their operands.")

print("❌ & | ^ are not replacements for and/or.")
print("✅ & | ^ are bitwise operators.")


# ============================================================
# 🧩 26 — Operator Category Map
# ============================================================

print("\n" + "=" * 70)
print("🧩 OPERATOR CATEGORY MAP")
print("=" * 70)

print(
    """
🔢 Arithmetic
   + - * / // % **

🔍 Comparison
   == != < > <= >=

🧠 Logical
   and or not

🆔 Identity
   is / is not

🔎 Membership
   in / not in

💾 Bitwise
   & | ^ ~ << >>

📦 Assignment
   =

🔄 Augmented
   += -= *= /= //= %= **= &= |= ^= <<= >>=

🧠 Assignment Expression
   :=

🔀 Conditional Expression
   A if condition else B
"""
)


# ============================================================
# 🎯 27 — Final Checklist
# ============================================================

checklist = [
    "🧠 Operator vs operand",
    "➕ Arithmetic",
    "🔍 Comparison",
    "🔗 Chained comparison",
    "🧠 and",
    "🧠 or",
    "🧠 not",
    "🆔 is / is not",
    "🔎 in / not in",
    "💾 Bitwise &, |, ^, ~",
    "💾 Bitwise shifts",
    "📦 Assignment =",
    "🔄 Augmented assignment",
    "🧠 Walrus :=",
    "🔀 Conditional expression",
    "🧵 String operators",
    "📋 Sequence operators",
    "🧠 Operator overloading",
    "📊 Precedence",
    "🔗 Associativity",
    "⚡ Short-circuiting",
    "🎯 Truthiness",
    "🧪 Expression prediction",
]

print("\n🎯 OPERATOR CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 70)
print("🚀 Python Operators practice completed successfully!")
print("=" * 70)
