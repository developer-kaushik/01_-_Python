# 🔢 Python Literals

> 🎯 **Goal:** Python source code mein directly written values ko deeply understand karna: numeric, string, boolean, `None`, collection, raw, f-string aur base-prefixed literals.

## 🗺️ Learning Map

| # | 🔢 Topic | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Literal | Literal kya hai |
| 02 | 🔢 Integer | Whole-number literals |
| 03 | 🔵 Float | Decimal/scientific notation |
| 04 | 🧪 Complex | `j` based literals |
| 05 | 0️⃣ Binary | `0b` |
| 06 | 0️⃣ Octal | `0o` |
| 07 | 0️⃣ Hex | `0x` |
| 08 | `_` Separators | Large-number readability |
| 09 | 🔤 Strings | Text literals |
| 10 | 🔀 Escapes | Special characters |
| 11 | 🪢 Raw Strings | Backslash-heavy text |
| 12 | 🧵 F-Strings | Formatted string literals |
| 13 | 🟢 Booleans | `True`, `False` |
| 14 | 🚫 None | Absence/no-value representation |
| 15 | 📋 List | List literals |
| 16 | 📦 Tuple | Tuple literals |
| 17 | 📚 Dict | Dictionary literals |
| 18 | 🔢 Set | Set literals |
| 19 | 🧩 Nested | Nested literals |
| 20 | 🔄 Constructor | Literal vs constructor |
| 21 | ⚠️ Mistakes | Common mistakes |
| 22 | 🧪 Practice | Prediction + mastery |

---

# 🧠 01. Literal Kya Hai?

A **literal** source code mein directly written value representation hoti hai.

```python
25
3.14
"Python"
True
None
[1, 2, 3]
(10, 20)
{"name": "Kaushik"}
{1, 2, 3}
```

Mental model:

```text
📝 Source Code
     ↓
🔢 Literal
     ↓
📦 Runtime Object
```

Example:

```python
age = 25
```

```text
25 → 🔢 integer literal
     ↓
📦 int object
     ↓
🏷️ age binds to object
```

---

# 🔢 02. Integer Literals

Whole-number examples:

```python
0
1
25
1000
-50
```

Type:

```python
value = 25
print(type(value))
```

➡️ `int`

> 🧠 More precisely, `-50` can be viewed as unary `-` applied to the integer literal `50`.

---

# 🔵 03. Floating-Point Literals

Examples:

```python
3.14
0.5
10.0
1.5e3
2.5E-2
```

Scientific notation:

```text
1.5e3
 ↓
1.5 × 10³
 ↓
1500.0
```

Type:

```python
print(type(3.14))
```

➡️ `float`

---

# 🧪 04. Complex Literals

Use `j`:

```python
z = 2 + 3j
```

```text
2 + 3j
│   │
│   └── 🧪 Imaginary part
└────── Real part
```

Type:

```python
print(type(z))
```

➡️ `complex`

---

# 0️⃣ 05. Binary Literals

Binary = base 2.

```python
value = 0b1010

print(value)
```

Output:

```text
10
```

Allowed digits:

```text
0, 1
```

---

# 0️⃣ 06. Octal Literals

Octal = base 8.

```python
value = 0o12

print(value)
```

Output:

```text
10
```

Allowed digits:

```text
0–7
```

---

# 0️⃣ 07. Hexadecimal Literals

Hexadecimal = base 16.

```python
value = 0xFF

print(value)
```

Output:

```text
255
```

Digits:

```text
0–9
A–F
```

---

# `_` 08. Numeric Digit Separators

Large values readable banane ke liye underscores:

```python
one_million = 1_000_000
binary_value = 0b1010_1010
hex_value = 0xFF_FF
```

```python
print(1_000 == 1000)
```

➡️ `True`

---

# 🔤 09. String Literals

Single quotes:

```python
name = 'Kaushik'
```

Double quotes:

```python
name = "Kaushik"
```

Both create strings.

```text
'Python' → 📦 str
"Python" → 📦 str
```

---

# 📝 10. Triple-Quoted Strings

Multi-line strings:

```python
message = """
Line 1
Line 2
Line 3
"""
```

Also possible with triple single quotes.

Common uses:

```text
📝 Multi-line strings
📚 Docstrings
```

---

# 🔀 11. Escape Sequences

Common sequences:

| Sequence | Meaning |
|---|---|
| `\n` | ↩️ Newline |
| `\t` | ↔️ Tab |
| `\\` | Backslash |
| `\'` | Single quote |
| `\"` | Double quote |
| `\r` | Carriage return |
| `\b` | Backspace |

Example:

```python
message = "Hello\nPython"
print(message)
```

Output:

```text
Hello
Python
```

---

# 🪢 12. Raw String Literals

Useful when backslashes are common:

```python
path = r"C:\new\test"
```

Without raw string, escaping may be required:

```python
path = "C:\\new\\test"
```

Common uses:

```text
🧩 Regular expressions
📁 Windows-style paths
```

> ⚠️ A raw string still follows Python string syntax rules; for example, it cannot end with a single backslash.

---

# 🧵 13. F-String Literals

Formatted string literals:

```python
name = "Kaushik"
age = 25

message = f"👋 Hello {name}, age = {age}"
```

Expressions can be embedded:

```python
price = 500
quantity = 3

message = f"💰 Total = {price * quantity}"
```

Mental model:

```text
f"Hello {name}"
       │
       └── 🧮 expression evaluated
```

---

# 🟢 14. Boolean Literals

Python has two boolean literals:

```python
True
False
```

Examples:

```python
is_active = True
is_deleted = False
```

Type:

```python
type(True)
```

➡️ `bool`

---

# 🚫 15. None

`None` no-value/absence representation ke liye commonly use hota hai.

```python
result = None
```

Preferred check:

```python
if result is None:
    print("🚫 No result")
```

Remember:

```text
None ≠ 0
None ≠ ""
None ≠ False
```

---

# 📋 16. List Literals

```python
numbers = [1, 2, 3]
names = ["A", "B", "C"]
```

Nested list:

```python
matrix = [
    [1, 2],
    [3, 4],
]
```

List mutable hoti hai.

---

# 📦 17. Tuple Literals

```python
point = (10, 20)
```

One-item tuple:

```python
single = (10,)
```

Important:

```python
not_a_tuple = (10)
```

Ye integer `10` hai.

```text
(10)  → 🔢 int
(10,) → 📦 tuple
```

---

# 📚 18. Dictionary Literals

```python
user = {
    "name": "Kaushik",
    "age": 25,
}
```

Structure:

```text
{
    key : value
}
```

Example:

```python
config = {
    "debug": True,
    "port": 8000,
}
```

---

# 🔢 19. Set Literals

```python
numbers = {1, 2, 3}
```

Duplicate members collapse into a set containing unique elements:

```python
numbers = {1, 2, 2, 3}

print(numbers)
```

---

# 🚫 20. Empty Set

Important difference:

```python
{}
```

➡️ empty dictionary

```python
set()
```

➡️ empty set

```text
{}      → 📚 dict
set()   → 🔢 set
```

---

# 🧩 21. Nested Literals

```python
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
```

Structure:

```text
📋 List
 ├── 📚 Dict
 │    ├── 🔤 String
 │    └── 📋 List
 └── 📚 Dict
      ├── 🔤 String
      └── 📋 List
```

---

# 🔄 22. Literal vs Constructor

Literal:

```python
100
[1, 2, 3]
{"a": 1}
```

Constructor/call:

```python
int("100")
list((1, 2, 3))
dict(a=1)
```

Mental model:

```text
🔢 Literal
→ Value directly written in source syntax

⚙️ Constructor
→ Callable used to create or convert an object
```

---

# 🧠 23. Literal Categories

```text
                     🔢 PYTHON LITERALS
                            │
       ┌────────────────────┼────────────────────┐
       ▼                    ▼                    ▼
    🔢 Numeric            🔤 String            📌 Special
       │                    │                    │
  int / float          normal / raw / f      True / False
  complex              multi-line                None
  binary
  octal
  hex
       │
       └──────────────────┬─────────────────────┐
                          ▼                     ▼
                    📦 Collections           🧩 Nested
                          │
                 ┌────────┼────────┐
                 ▼        ▼        ▼
               📋 list  📦 tuple  📚 dict
                                      🔢 set
```

---

# ⚠️ 24. Common Mistakes

## Empty set

```python
{}
```

❌ Not a set.

```python
set()
```

✅ Empty set.

## One-item tuple

```python
(10)
```

❌ Integer.

```python
(10,)
```

✅ Tuple.

## Boolean capitalization

```python
true
false
```

❌

Correct:

```python
True
False
```

## None capitalization

```python
none
```

❌

Correct:

```python
None
```

## Number vs string

```python
age = "25"
```

➡️ `str`

```python
age = 25
```

➡️ `int`

## Invalid bases

```python
0b102
0o89
0xG1
```

❌ Invalid digits for their bases.

---

# 🧪 25. Prediction Practice

### Challenge 1

```python
a = 100
b = 100.0

print(type(a))
print(type(b))
```

### Challenge 2

```python
a = (10)
b = (10,)

print(type(a))
print(type(b))
```

### Challenge 3

```python
a = {}
b = set()

print(type(a))
print(type(b))
```

### Challenge 4

```python
a = 0b1010
b = 0x0A

print(a)
print(b)
print(a == b)
```

### Challenge 5

```python
message = f"Total = {10 + 20}"

print(message)
```

---

# 🧪 26. Complete Practice Program

```python
# 🔢 Numeric
integer_value = 100
float_value = 99.99
complex_value = 2 + 3j

binary_value = 0b1010
octal_value = 0o12
hex_value = 0xFF

# 🔤 Strings
single = 'Python'
double = "Python"

multi_line = """
Python
Literals
"""

raw_path = r"C:\test"

name = "Kaushik"
formatted = f"👋 Hello {name}"

# 🟢 Boolean / 🚫 None
is_active = True
is_deleted = False
result = None

# 📦 Collections
numbers = [1, 2, 3]
point = (10, 20)

user = {
    "name": "Kaushik",
    "age": 25,
}

skills = {"Python", "React", "SQL"}

print(integer_value)
print(float_value)
print(complex_value)

print(binary_value)
print(octal_value)
print(hex_value)

print(single)
print(double)
print(multi_line)
print(raw_path)
print(formatted)

print(is_active)
print(is_deleted)
print(result)

print(numbers)
print(point)
print(user)
print(skills)
```

---

# 🏆 27. Mastery Model

```text
                         🔢 LITERAL
                             │
            ┌────────────────┼────────────────┐
            ▼                ▼                ▼
         🔢 Numeric        🔤 String        📌 Special
            │                │                │
       int / float       str / raw / f     True / False
       complex                                None
       binary
       octal
       hex
            │
            └───────────────┬────────────────┐
                            ▼                ▼
                       📦 Collections     🧩 Nested
                            │
                   ┌────────┼────────┐
                   ▼        ▼        ▼
                 📋 list  📦 tuple  📚 dict
                                      🔢 set
```

### 🔥 Golden Rule

> **Literal = source code mein directly written value representation.**

---

# 🎯 28. Checklist

```text
☐ Explain literal
☐ Integer literals
☐ Float literals
☐ Complex literals
☐ Binary / octal / hex
☐ Numeric underscores
☐ Strings
☐ Single / double quotes
☐ Triple-quoted strings
☐ Escape sequences
☐ Raw strings
☐ F-strings
☐ True / False
☐ None
☐ List literals
☐ Tuple literals
☐ One-item tuple
☐ Dictionary literals
☐ Set literals
☐ Empty set vs empty dict
☐ Nested literals
☐ Literal vs constructor
☐ Predict literal types
☐ Recognize common mistakes
```

---

# 🚀 Next

➡️ **07_🧬_Data_Types**

<div align="center">

### 🐍 Python Language Learning

**Literals → Data Types → Objects → Operations → Deep Python**

🔥 **Don't just recognize the value. Recognize the syntax that represents it.**

</div>
