"""
📝 Python Syntax — Complete Practice File
========================================

Covers the major syntax fundamentals from:
02_📝_Syntax

Topics:
🐍 Basic program structure
📝 Comments
✍️ Statements
🧮 Expressions
📐 Indentation
🧱 Code blocks
↩️ Newlines
; Semicolons
: Colons
🧵 Strings
() Parentheses
[] Square brackets
{} Curly braces
, Commas
. Dot access
= Assignment
\\ Line continuation
🧩 Implicit line continuation
🔤 Case sensitivity
🧹 Whitespace
🛑 Syntax errors
🏗️ Nested syntax
🎯 Practical examples
"""

# ============================================================
# 📝 01 — Comments
# ============================================================

# This is a single-line comment.
name = "Kaushik"  # 📝 Inline comment


# ============================================================
# ✍️ 02 — Statements
# ============================================================

# Each of these is a statement.
age = 25
language = "Python"
print(language)

# Multiple statements are normally written on separate lines.
x = 10
y = 20
result = x + y
print(f"🧮 {x} + {y} = {result}")


# ============================================================
# 🧮 03 — Expressions
# ============================================================

addition = 10 + 20
comparison = age >= 18
message = "hello".upper()

print(f"➕ Addition: {addition}")
print(f"🔀 Comparison: {comparison}")
print(f"🔤 Method expression: {message}")


# ============================================================
# 📐 04 — Indentation + 🧱 Code Blocks
# ============================================================

if age >= 18:
    print("✅ Adult")
    print("🧱 Both lines belong to the if block.")
else:
    print("❌ Minor")


# ============================================================
# : 05 — Colon
# ============================================================

def greet(person):
    print(f"👋 Hello, {person}!")


for number in [1, 2, 3]:
    print(f"🔄 Number: {number}")


# ============================================================
# ↩️ 06 — Newlines / Logical Lines
# ============================================================

first_name = "Kaushik"
last_name = "Developer"

full_name = first_name + " " + last_name
print(f"📛 Full name: {full_name}")


# ============================================================
# ; 07 — Semicolon
# ============================================================

# Valid Python, but usually less readable than separate lines.
a = 10; b = 20
print(f"; Semicolon example: {a + b}")

# Preferred style:
c = 30
d = 40
print(f"✅ Preferred style: {c + d}")


# ============================================================
# 🧵 08 — String Syntax
# ============================================================

single_quote = 'Hello'
double_quote = "Python"
triple_quote = """
🐍 Python
📝 Syntax
🔥 Practice
"""

print(single_quote)
print(double_quote)
print(triple_quote)

# Escape sequences
escaped = "Hello\nPython\t🐍"
print(escaped)


# ============================================================
# () 09 — Parentheses
# ============================================================

# 🧮 Grouping
calculation = (10 + 20) * 2
print(f"🧮 Grouped calculation: {calculation}")

# ⚙️ Function call
print("⚙️ Function call")

# 🧩 Implicit line continuation
multi_line_total = (
    10
    + 20
    + 30
)

print(f"🧩 Multi-line expression: {multi_line_total}")


# ============================================================
# [] 10 — Square Brackets
# ============================================================

numbers = [10, 20, 30, 40]

print(f"📦 List: {numbers}")
print(f"🔢 Index [0]: {numbers[0]}")
print(f"✂️ Slice [1:3]: {numbers[1:3]}")

multi_line_list = [
    100,
    200,
    300,
]

print(f"🧩 Multi-line list: {multi_line_list}")


# ============================================================
# {} 11 — Curly Braces
# ============================================================

# 📚 Dictionary
user = {
    "name": "Kaushik",
    "age": 25,
    "language": "Python",
}

print(f"📚 Dictionary: {user}")
print(f"👤 User name: {user['name']}")

# 🔢 Set
unique_numbers = {1, 2, 3, 3}
print(f"🔢 Set: {unique_numbers}")


# ============================================================
# , 12 — Comma
# ============================================================

# Separating list elements
skills = ["Python", "JavaScript", "SQL"]

# Separating function arguments
print("🛠️ Skills:", *skills)

# Separating tuple values
point = (10, 20)
print(f"📍 Point: {point}")


# ============================================================
# . 13 — Dot Access
# ============================================================

text = "python"

uppercase_text = text.upper()
text_length = text.__len__()

print(f"🔤 Uppercase: {uppercase_text}")
print(f"📏 Length: {text_length}")


# ============================================================
# = 14 — Assignment Syntax
# ============================================================

score = 100
print(f"🏆 Score: {score}")

# Multiple assignment
x, y = 10, 20
print(f"🔀 Multiple assignment: x={x}, y={y}")

# Unpacking
a, b, c = [1, 2, 3]
print(f"📦 Unpacking: a={a}, b={b}, c={c}")


# ============================================================
# \\ 15 — Explicit Line Continuation
# ============================================================

explicit_total = 10 + \
                 20 + \
                 30

print(f"↩️ Explicit continuation: {explicit_total}")


# ============================================================
# 🧩 16 — Implicit Line Continuation
# ============================================================

implicit_total = (
    100
    + 200
    + 300
)

print(f"🧩 Implicit continuation: {implicit_total}")

items = [
    "🐍 Python",
    "📝 Syntax",
    "🧠 Fundamentals",
]

print(f"📋 Multi-line items: {items}")


# ============================================================
# 🔤 17 — Case Sensitivity
# ============================================================

name = "lowercase"
Name = "Capitalized"
NAME = "UPPERCASE"

print(f"🔤 name = {name}")
print(f"🔤 Name = {Name}")
print(f"🔤 NAME = {NAME}")

print("⚠️ These are three different names in Python.")


# ============================================================
# 🧹 18 — Whitespace
# ============================================================

# Readable formatting:
price = 500
quantity = 3

total_price = price * quantity

print(f"💰 Total price: {total_price}")

# Indentation whitespace is syntactically meaningful:
if total_price > 1000:
    print("🔥 Large order")
    discount = 0.10
else:
    print("📦 Normal order")
    discount = 0.0


# ============================================================
# 🏗️ 19 — Nested Syntax
# ============================================================

has_id = True

if age >= 18:
    if has_id:
        print("✅ Adult + ID verified")
    else:
        print("🪪 ID required")
else:
    print("❌ Not an adult")


# ============================================================
# ⚙️ 20 — Function Syntax
# ============================================================

def calculate_total(price, quantity):
    """📝 Function with a nested conditional block."""
    total = price * quantity

    if total >= 1000:
        discount = 0.10
    else:
        discount = 0.0

    return total - (total * discount)


final_price = calculate_total(500, 3)

print(f"💳 Final price: {final_price}")


# ============================================================
# 🔄 21 — Loop Syntax
# ============================================================

for number in [1, 2, 3]:
    if number % 2 == 0:
        print(f"🔢 {number} → Even")
    else:
        print(f"🔢 {number} → Odd")


# ============================================================
# 🧪 22 — Comma + Parentheses + Brackets + Braces Together
# ============================================================

product = {
    "name": "Python Course",
    "price": 999,
    "topics": [
        "Syntax",
        "Functions",
        "OOP",
    ],
}

print("📚 Product:")
print(f"   📛 Name: {product['name']}")
print(f"   💰 Price: {product['price']}")
print(f"   🧠 Topics: {product['topics']}")


# ============================================================
# 🧠 23 — Syntax Master Example
# ============================================================

def process_user(user_data):
    """
    🧠 Combines:
    - function syntax
    - dictionary access
    - list indexing
    - expressions
    - conditions
    - indentation
    - return
    """
    username = user_data["name"]
    user_age = user_data["age"]
    skills_list = user_data["skills"]

    if user_age >= 18:
        status = "Adult"
    else:
        status = "Minor"

    return (
        f"👤 {username} | "
        f"🎂 {user_age} | "
        f"🏷️ {status} | "
        f"🛠️ Primary skill: {skills_list[0]}"
    )


sample_user = {
    "name": "Kaushik",
    "age": 25,
    "skills": [
        "Python",
        "JavaScript",
        "React",
    ],
}

print("\n" + "=" * 60)
print("🧠 SYNTAX MASTER EXAMPLE")
print("=" * 60)
print(process_user(sample_user))


# ============================================================
# 🛑 24 — Syntax Error Awareness
# ============================================================

print("\n🛑 Syntax Error Awareness")
print("❌ Example of invalid syntax:")
print('   if age >= 18')
print('       print("Adult")')
print("")
print("✅ Correct syntax:")
print('   if age >= 18:')
print('       print("Adult")')


# ============================================================
# 🎯 25 — Final Syntax Checklist
# ============================================================

print("\n" + "=" * 60)
print("🎯 PYTHON SYNTAX CHECKLIST")
print("=" * 60)

checklist = [
    "📝 Comments",
    "✍️ Statements",
    "🧮 Expressions",
    "📐 Indentation",
    "🧱 Blocks",
    ": Colon",
    "↩️ Newlines",
    "; Semicolon",
    "🧵 Strings",
    "() Parentheses",
    "[] Square brackets",
    "{} Curly braces",
    ", Commas",
    ". Dot access",
    "= Assignment",
    "\\ Line continuation",
    "🧩 Implicit continuation",
    "🔤 Case sensitivity",
    "🧹 Whitespace",
    "🛑 Syntax errors",
    "🏗️ Nested syntax",
]

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

if __name__ == "__main__":
    print("\n🚀 Python Syntax practice completed successfully!")
