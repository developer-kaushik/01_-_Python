# 📝 Python Syntax

> 🎯 **Goal:** Python syntax ko deeply understand karna — code ka structure, indentation, statements, expressions, blocks, line rules aur formatting.

---

## 🗺️ Syntax Learning Map

| # | 🧩 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🐍 Python Syntax kya hai | Syntax ka meaning |
| 02 | 📄 Program Structure | Python code ka structure |
| 03 | ✍️ Statements | Instructions |
| 04 | 🧮 Expressions | Value-producing code |
| 05 | 📐 Indentation | Blocks define karna |
| 06 | 🧱 Code Blocks | Grouped statements |
| 07 | ↩️ Newlines | Logical lines |
| 08 | `;` Semicolon | Multiple statements |
| 09 | `:` Colon | Blocks introduce karna |
| 10 | 📝 Comments | Code documentation |
| 11 | 🧵 Strings | String syntax |
| 12 | `()` Parentheses | Grouping & calls |
| 13 | `[]` Brackets | Collections & indexing |
| 14 | `{}` Braces | Dicts & sets |
| 15 | `,` Comma | Separating elements |
| 16 | `.` Dot | Attribute access |
| 17 | `=` Assignment | Name binding |
| 18 | `\` Line Continuation | Explicit continuation |
| 19 | `()` Implicit Continuation | Multi-line expressions |
| 20 | 🔤 Case Sensitivity | Names are case-sensitive |
| 21 | 🧹 Whitespace | Spaces & readability |
| 22 | 🧪 Syntax Errors | Invalid syntax |
| 23 | 🏗️ Nested Syntax | Nested blocks |
| 24 | 🧠 Syntax Mental Model | Complete structure |

---

# 🐍 01. Syntax Kya Hai?

**Syntax** programming language ke rules ka collection hai jo define karta hai ki code kaise likhna valid hai.

Example:

```python
age = 25
print(age)
```

Ye valid Python syntax hai.

Incorrect:

```python
if age >= 18
    print("Adult")
```

Yahan `:` missing hai:

```python
if age >= 18:
    print("Adult")
```

### 🧠 Simple Mental Model

```text
📝 Syntax
   ↓
📐 Rules
   ↓
✅ Valid Python Code
   │
   └── ❌ Invalid Python Code → SyntaxError
```

---

# 📄 02. Python Program Structure

Basic Python program:

```python
name = "Kaushik"

print(name)
```

Structure:

```text
📄 Python File
│
├── 📝 Comments
├── 🏷️ Names / Assignments
├── 🧮 Expressions
├── ✍️ Statements
└── 📦 Blocks
```

Python source code multiple **logical statements** se construct hota hai.

---

# ✍️ 03. Statements

Statement ek instruction/action represent karta hai.

```python
name = "Kaushik"
```

```python
print(name)
```

```python
import math
```

Multiple statements:

```python
name = "Kaushik"
age = 25
print(name)
print(age)
```

Flow:

```text
✍️ Statement
    ↓
⚙️ Python interprets/executes it
    ↓
📤 Result / State change
```

---

# 🧮 04. Expressions

Expression evaluate hokar value produce karta hai.

```python
10 + 20
```

➡️ `30`

```python
age >= 18
```

➡️ `True`

```python
"hello".upper()
```

➡️ `"HELLO"`

### 🔑 Difference

```text
✍️ Statement → instruction
🧮 Expression → value-producing construct
```

Example:

```python
result = 10 + 20
```

Yahan:

```text
result = 10 + 20
│        └──────── Expression
└───────────────── Assignment statement
```

---

# 📐 05. Indentation

Python blocks ko indentation se define karta hai.

```python
if age >= 18:
    print("Adult")
```

Structure:

```text
if condition:
│
└── 📦 Block
      │
      └── print()
```

Indentation missing:

```python
if age >= 18:
print("Adult")
```

❌ Invalid.

Correct:

```python
if age >= 18:
    print("Adult")
```

---

# 🧱 06. Code Blocks

A block related statements ka group hota hai.

```python
if age >= 18:
    print("Adult")
    print("Can vote")
```

Yahan dono statements `if` ke block ke andar hain.

```text
if condition:
│
├── print("Adult")
└── print("Can vote")
```

Blocks commonly appear with:

```text
🔀 if / elif / else
🔄 for / while
⚙️ def
🏛️ class
🚨 try / except / finally
🔗 with
🎯 match / case
```

---

# 🏷️ 07. Colon `:`

Colon block start hone ko indicate karta hai.

```python
if age >= 18:
    print("Adult")
```

```python
for number in numbers:
    print(number)
```

```python
def greet():
    print("Hello")
```

Mental model:

```text
header:
   ↓
📦 indented block
```

---

# ↩️ 08. Newlines

Python generally statements ko lines ke through separate karta hai.

```python
name = "Kaushik"
age = 25
```

Do logical statements:

```text
name = "Kaushik"
        ↓
age = 25
```

Python code mein newline ka role important hai.

---

# `;` 09. Semicolon

Python mein semicolon use karke same physical line par statements likhe ja sakte hain:

```python
x = 10; y = 20
```

Lekin normal Python style mein:

```python
x = 10
y = 20
```

✅ Better readability.

> 💡 Semicolon Python mein generally necessary nahi hota.

---

# 📝 10. Comments

Single-line comment:

```python
# This is a comment
```

Inline:

```python
age = 25  # User age
```

Comments:

```text
👨‍💻 Human-readable
❌ Normal executable statement nahi
```

---

# 🧵 11. String Syntax

Single quotes:

```python
name = 'Kaushik'
```

Double quotes:

```python
name = "Kaushik"
```

Triple quotes:

```python
message = """
Hello
Python
"""
```

Common escape sequences:

```text
\n → New line
\t → Tab
\\ → Backslash
\' → Single quote
\" → Double quote
```

Example:

```python
print("Hello\nPython")
```

Output:

```text
Hello
Python
```

---

# `()` 12. Parentheses

Parentheses multiple purposes serve karte hain.

### 🧮 Grouping

```python
result = (10 + 20) * 2
```

### ⚙️ Function Call

```python
print("Hello")
```

### 🧵 Multi-line Expression

```python
result = (
    10
    + 20
    + 30
)
```

---

# `[]` 13. Square Brackets

Lists:

```python
numbers = [1, 2, 3]
```

Indexing:

```python
numbers[0]
```

Slicing:

```python
numbers[1:3]
```

---

# `{}` 14. Curly Braces

Dictionary:

```python
user = {
    "name": "Kaushik",
    "age": 25,
}
```

Set:

```python
numbers = {1, 2, 3}
```

---

# `,` 15. Comma

Comma elements ko separate karta hai.

```python
numbers = [1, 2, 3]
```

Function arguments:

```python
print("Hello", "Python")
```

Dictionary entries:

```python
user = {
    "name": "Kaushik",
    "age": 25,
}
```

---

# `.` 16. Dot Operator

Dot attribute/method access ke liye use hota hai.

```python
name = "python"

print(name.upper())
```

Structure:

```text
name
 │
 └── .upper()
       ↓
    method access
```

---

# `=` 17. Assignment Syntax

```python
x = 10
```

Mental model:

```text
🏷️ x
 │
 └────► 📦 10
```

Multiple assignment:

```python
x, y = 10, 20
```

Unpacking:

```python
a, b, c = [1, 2, 3]
```

---

# `\` 18. Explicit Line Continuation

Backslash se statement ko next line par continue kiya ja sakta hai:

```python
total = 10 + \
        20 + \
        30
```

Result:

```text
60
```

> ⚠️ Modern Python code mein possible ho to implicit continuation ya parentheses prefer kiye jaate hain.

---

# 🧩 19. Implicit Line Continuation

Parentheses ke andar expression multiple lines mein likh sakte ho:

```python
total = (
    10
    + 20
    + 30
)
```

List:

```python
numbers = [
    10,
    20,
    30,
]
```

Dictionary:

```python
user = {
    "name": "Kaushik",
    "age": 25,
}
```

Ye clean aur readable style hai.

---

# 🔤 20. Case Sensitivity

Python case-sensitive hai.

```python
name = "Kaushik"
Name = "Python"
NAME = "Language"
```

Ye teen different names hain:

```text
name ≠ Name ≠ NAME
```

Example:

```python
user = "Kaushik"

print(user)
```

Valid.

```python
print(User)
```

❌ `User` alag name hai.

---

# 🧹 21. Whitespace

Readable:

```python
x = 10
y = 20
result = x + y
```

Python mein unnecessary spaces avoid karo:

```python
x     =     10
```

Readable code generally preferred hai:

```python
x = 10
```

> 💡 Indentation whitespace, however, Python syntax ka meaningful part hai.

---

# 🛑 22. Syntax Errors

Invalid syntax par Python `SyntaxError` raise kar sakta hai.

Example:

```python
if age >= 18
    print("Adult")
```

Problem:

```text
❌ Missing :
```

Correct:

```python
if age >= 18:
    print("Adult")
```

### 🧠 Syntax vs Runtime

```text
📝 Invalid Syntax
      ↓
🛑 SyntaxError
```

versus:

```text
✅ Valid Syntax
      ↓
⚙️ Execution
      ↓
💥 Runtime Error
```

---

# 🏗️ 23. Nested Syntax

Python blocks ke andar blocks ho sakte hain.

```python
if age >= 18:
    if has_id:
        print("Allowed")
    else:
        print("ID required")
else:
    print("Not allowed")
```

Structure:

```text
if age >= 18:
│
├── if has_id:
│   │
│   ├── print("Allowed")
│   └── else:
│       └── print("ID required")
│
└── else:
    └── print("Not allowed")
```

Indentation hierarchy determine karti hai.

---

# 🧠 24. Syntax Master Mental Model

```text
                    🐍 PYTHON SYNTAX
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
    ✍️ Statements      🧮 Expressions      📦 Blocks
        │                  │                  │
        ▼                  ▼                  ▼
    Instructions        Values            Indentation
        │                  │                  │
        └──────────────────┼──────────────────┘
                           ▼
                     ⚙️ Execution
```

### 🔥 Core Syntax Chain

```text
📝 Source Code
      ↓
📄 Logical Lines
      ↓
✍️ Statements
      ↓
🧮 Expressions
      ↓
📦 Blocks
      ↓
📐 Indentation
      ↓
⚙️ Python Execution
```

---

# 🧪 Syntax Practice

## Example 1 — Basic

```python
name = "Kaushik"
print(name)
```

## Example 2 — Condition

```python
age = 25

if age >= 18:
    print("Adult")
```

## Example 3 — Loop

```python
for number in [1, 2, 3]:
    print(number)
```

## Example 4 — Function

```python
def greet(name):
    print(f"Hello, {name}!")


greet("Kaushik")
```

## Example 5 — Multi-line Structure

```python
user = {
    "name": "Kaushik",
    "age": 25,
    "skills": [
        "Python",
        "JavaScript",
    ],
}
```

---

# 🎯 Syntax Checklist

```text
☐ Explain what syntax means
☐ Identify statements
☐ Identify expressions
☐ Understand indentation
☐ Understand code blocks
☐ Use :
☐ Understand newlines
☐ Understand ;
☐ Write comments
☐ Use strings correctly
☐ Understand (), [], {}
☐ Understand commas
☐ Understand dot access
☐ Understand assignment syntax
☐ Understand line continuation
☐ Understand case sensitivity
☐ Understand whitespace
☐ Recognize SyntaxError
☐ Read nested blocks
```

---

# 🏆 Mastery Test

Before moving to the next topic, explain this code yourself:

```python
def calculate_total(price, quantity):
    total = price * quantity

    if total >= 1000:
        discount = 0.10
    else:
        discount = 0

    return total - (total * discount)


result = calculate_total(500, 3)
print(result)
```

You should be able to identify:

```text
⚙️ Function definition
📐 Indentation
🧱 Blocks
🏷️ Names
🧮 Expressions
🔀 Condition
↩️ Return statement
⚙️ Function call
📤 Output
```

---

# 🚀 Next

➡️ **03_🔤_Keywords**

**Learn → Understand → Practice → Predict → Master**

<div align="center">

### 🐍 Python Language Learning

🔥 **Clean Syntax → Strong Fundamentals → Deep Python**

</div>
