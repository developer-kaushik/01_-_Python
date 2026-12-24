# 🏗️ Python Comprehensions

> 🎯 **Goal:** Python comprehensions ko deeply master karna — **list, set, dictionary comprehensions, conditions, nested loops, conditional expressions, unpacking, generator expressions, scope, readability, performance aur production patterns**.

---

# 🗺️ Comprehensions Learning Map

| # | 🏗️ Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Comprehension kya hai | Compact collection construction |
| 02 | 📋 List Comprehension | Main syntax |
| 03 | 🔄 Iteration Part | `for` inside comprehension |
| 04 | 🎯 Condition Part | `if` filtering |
| 05 | 🔀 Conditional Expression | `if ... else ...` |
| 06 | 📦 Set Comprehension | Unique results |
| 07 | 📚 Dict Comprehension | Key-value generation |
| 08 | 🌱 Generator Expression | Lazy evaluation |
| 09 | 🔁 Nested Comprehension | Multiple loops |
| 10 | 🎯 Nested Conditions | Multiple filters |
| 11 | 📋 Identity / Aliasing | Mutable values in results |
| 12 | 🧩 Unpacking | Comprehension with structured data |
| 13 | 🔢 `range()` | Numeric comprehensions |
| 14 | 📦 `enumerate()` | Index + value |
| 15 | 🔗 `zip()` | Parallel iteration |
| 16 | 🧠 Scope | Comprehension variable scope |
| 17 | ⚡ Evaluation Order | How elements are produced |
| 18 | 🧮 Transform + Filter | Core pattern |
| 19 | 🔄 Flattening | Nested data to one list |
| 20 | 📊 Aggregation | `sum`, `any`, `all` |
| 21 | 🧠 Readability | When comprehension is appropriate |
| 22 | ⚠️ Over-comprehension | When not to use it |
| 23 | 🚀 Performance | List vs generator |
| 24 | 🧪 Prediction | Output tracing |
| 25 | 🏗️ Production Patterns | Real-world use |
| 26 | 🏆 Comprehension Mastery | Complete mental model |

---

# 🧠 01. Comprehension Kya Hai?

**Comprehension** ek concise syntax hai jo iterable se new collection/value sequence construct karne mein help karta hai.

Normal loop:

```python
squares = []

for number in range(5):
    squares.append(number ** 2)
```

List comprehension:

```python
squares = [
    number ** 2
    for number in range(5)
]
```

Result:

```text
[0, 1, 4, 9, 16]
```

### 🧠 Mental Model

```text
📦 Input Iterable
      ↓
🔄 Iterate
      ↓
🎯 Optional Filter
      ↓
🧮 Transform
      ↓
📋 New Collection
```

---

# 📋 02. Basic List Comprehension

Syntax:

```python
[expression for item in iterable]
```

Example:

```python
numbers = [1, 2, 3, 4]

squares = [
    number ** 2
    for number in numbers
]
```

Result:

```text
[1, 4, 9, 16]
```

---

# 🔄 03. Iteration Part

Comprehension ke andar `for` input iterable ko traverse karta hai.

```python
names = ["A", "B", "C"]

result = [
    name
    for name in names
]
```

Equivalent:

```python
result = []

for name in names:
    result.append(name)
```

So:

```text
for item in iterable
       ↓
🔄 iteration source
```

---

# 🧮 04. Transformation

Expression input item ko transform kar sakta hai.

```python
numbers = [1, 2, 3]

double = [
    number * 2
    for number in numbers
]
```

Result:

```text
[2, 4, 6]
```

Pattern:

```text
[item transformation for item in iterable]
```

---

# 🎯 05. Filtering with `if`

Syntax:

```python
[expression for item in iterable if condition]
```

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [
    number
    for number in numbers
    if number % 2 == 0
]
```

Result:

```text
[2, 4, 6]
```

Mental model:

```text
item
 ↓
🎯 condition?
 ├── ✅ keep
 └── ❌ skip
```

---

# 🔀 06. Conditional Expression

Filtering `if` aur value-selecting `if/else` alag concepts hain.

Transform based on condition:

```python
numbers = [1, 2, 3, 4]

labels = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]
```

Result:

```text
["Odd", "Even", "Odd", "Even"]
```

### 🧠 Difference

Filter:

```python
[
    number
    for number in numbers
    if number % 2 == 0
]
```

Value selection:

```python
[
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]
```

---

# 📋 07. Set Comprehension

Syntax:

```python
{expression for item in iterable}
```

Example:

```python
numbers = [1, 2, 2, 3, 3]

squares = {
    number ** 2
    for number in numbers
}
```

Result:

```text
{1, 4, 9}
```

Set uniqueness preserve karta hai.

---

# 📚 08. Dictionary Comprehension

Syntax:

```python
{key_expression: value_expression for item in iterable}
```

Example:

```python
numbers = [1, 2, 3]

squares = {
    number: number ** 2
    for number in numbers
}
```

Result:

```text
{
    1: 1,
    2: 4,
    3: 9,
}
```

---

# 🌱 09. Generator Expression

List comprehension:

```python
squares = [
    number ** 2
    for number in range(1_000_000)
]
```

Ye complete list create karta hai.

Generator expression:

```python
squares = (
    number ** 2
    for number in range(1_000_000)
)
```

Ye values lazily produce karta hai.

Mental model:

```text
📋 List comprehension
→ eager collection

🌱 Generator expression
→ lazy iterator-like production
```

---

# 🔄 10. Generator Expression with `sum`

```python
total = sum(
    number ** 2
    for number in range(100)
)
```

Intermediate giant list ki zaroorat nahi.

Common pattern:

```text
🌱 generator expression
       ↓
sum()
       ↓
📤 total
```

---

# 🔁 11. Nested Comprehensions

Two loops:

```python
pairs = [
    (x, y)
    for x in range(3)
    for y in range(3)
]
```

Equivalent nested loops:

```python
pairs = []

for x in range(3):
    for y in range(3):
        pairs.append((x, y))
```

Flow:

```text
x = 0
 ├── y = 0
 ├── y = 1
 └── y = 2

x = 1
 ├── y = 0
 ├── y = 1
 └── y = 2
```

---

# 🧩 12. Nested Conditions

Multiple `if` clauses:

```python
pairs = [
    (x, y)
    for x in range(5)
    for y in range(5)
    if x != y
    if x + y > 3
]
```

Equivalent:

```python
pairs = []

for x in range(5):
    for y in range(5):
        if x != y:
            if x + y > 3:
                pairs.append((x, y))
```

---

# 📦 13. Comprehension with Strings

Characters transform:

```python
text = "python"

upper_chars = [
    char.upper()
    for char in text
]
```

Result:

```text
["P", "Y", "T", "H", "O", "N"]
```

Join:

```python
result = "".join(
    char.upper()
    for char in text
)
```

---

# 🔢 14. `range()` + Comprehension

Squares:

```python
squares = [
    number ** 2
    for number in range(10)
]
```

Even numbers:

```python
evens = [
    number
    for number in range(20)
    if number % 2 == 0
]
```

---

# 📦 15. `enumerate()`

Index + value:

```python
skills = ["Python", "React", "SQL"]

indexed = [
    (index, skill)
    for index, skill in enumerate(skills)
]
```

Result:

```text
[
    (0, "Python"),
    (1, "React"),
    (2, "SQL"),
]
```

---

# 🔗 16. `zip()`

Parallel collections:

```python
names = ["A", "B", "C"]
ages = [20, 25, 30]

users = [
    (name, age)
    for name, age in zip(names, ages)
]
```

Result:

```text
[
    ("A", 20),
    ("B", 25),
    ("C", 30),
]
```

---

# 🎁 17. Unpacking Structured Data

Dictionary records:

```python
users = [
    {"name": "A", "age": 20},
    {"name": "B", "age": 25},
]

names = [
    user["name"]
    for user in users
]
```

Result:

```text
["A", "B"]
```

---

# 🧩 18. Nested Dictionary Data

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

Extract skills:

```python
all_skills = [
    skill
    for user in users
    for skill in user["skills"]
]
```

Result:

```text
[
    "Python",
    "React",
    "Go",
    "SQL",
]
```

---

# 🔄 19. Flattening

Nested list:

```python
matrix = [
    [1, 2],
    [3, 4],
    [5, 6],
]
```

Flatten:

```python
flat = [
    value
    for row in matrix
    for value in row
]
```

Result:

```text
[1, 2, 3, 4, 5, 6]
```

Mental model:

```text
📋 rows
 ↓
🔄 each row
 ↓
🔄 each value
 ↓
📋 flat list
```

---

# 🧠 20. Comprehension Scope

Comprehensions have their own implicit scope for their iteration variables in modern Python.

```python
numbers = [
    value * 2
    for value in range(3)
]
```

Outside:

```python
try:
    print(value)
except NameError:
    print("✅ value is not available here")
```

Important contrast:

```python
for value in range(3):
    pass

print(value)
```

Normal `for` loop target surrounding scope mein remain kar sakta hai.

---

# ⚡ 21. Evaluation Order

Nested comprehension:

```python
result = [
    (x, y)
    for x in [1, 2]
    for y in [10, 20]
]
```

Execution order approximately:

```text
x = 1
 ├── y = 10
 └── y = 20

x = 2
 ├── y = 10
 └── y = 20
```

Result:

```text
[
    (1, 10),
    (1, 20),
    (2, 10),
    (2, 20),
]
```

---

# 🧬 22. Mutable Values and Aliasing

Comprehension new outer list create karti hai, but expression existing mutable objects ko return kar raha ho to references remain ho sakte hain.

```python
items = [{"value": 1}, {"value": 2}]

result = [
    item
    for item in items
]
```

Now:

```python
result[0]["value"] = 99
```

Original bhi change hoga:

```text
items[0]["value"] → 99
```

Because:

```text
result[0] ──┐
            ├──► same dict object
items[0] ───┘
```

---

# 📋 23. Copying in Comprehensions

Shallow copy of dict elements:

```python
result = [
    item.copy()
    for item in items
]
```

Now outer dict objects separate hain.

For deeply nested structures:

```python
import copy

result = [
    copy.deepcopy(item)
    for item in items
]
```

Use deep copying only when its semantics are actually needed.

---

# 🧮 24. Transform + Filter Pattern

One of the most common patterns:

```python
numbers = range(10)

result = [
    number ** 2
    for number in numbers
    if number % 2 == 0
]
```

Pipeline:

```text
📦 numbers
   ↓
🔄 iterate
   ↓
🎯 even?
   ↓
🧮 square
   ↓
📋 result
```

---

# 🧠 25. Conditional Transformation Pattern

```python
users = [
    {"name": "A", "active": True},
    {"name": "B", "active": False},
]

statuses = [
    "🟢 Active" if user["active"] else "🔴 Inactive"
    for user in users
]
```

---

# 📊 26. Dictionary Comprehension Patterns

### Invert mapping

```python
data = {
    "a": 1,
    "b": 2,
    "c": 3,
}

inverted = {
    value: key
    for key, value in data.items()
}
```

### Filter dictionary

```python
filtered = {
    key: value
    for key, value in data.items()
    if value > 1
}
```

---

# 🔢 27. Set Comprehension Patterns

Unique normalized values:

```python
names = [
    "python",
    "Python",
    "PYTHON",
]

normalized = {
    name.lower()
    for name in names
}
```

Result:

```text
{"python"}
```

---

# 🌱 28. Generator Expression Patterns

Any:

```python
has_negative = any(
    number < 0
    for number in numbers
)
```

All:

```python
all_positive = all(
    number > 0
    for number in numbers
)
```

Sum:

```python
total = sum(
    number ** 2
    for number in numbers
)
```

This avoids materializing an intermediate list.

---

# ⚡ 29. Performance Intuition

### List comprehension

```python
result = [
    transform(x)
    for x in data
]
```

Creates result collection immediately.

### Generator expression

```python
result = (
    transform(x)
    for x in data
)
```

Produces values lazily.

Use list when:

```text
📋 Need reusable materialized collection
🔍 Need indexing
🔄 Need repeated traversal
```

Generator when:

```text
🌱 One-pass/lazy processing
💾 Large or streaming input
🧮 Consumer can process incrementally
```

> 💡 Exact performance depends on operation, data size, Python implementation and usage pattern. Don't optimize purely by syntax preference.

---

# 🧠 30. Comprehension vs Loop

Simple transformation:

```python
squares = [
    x * x
    for x in numbers
]
```

✅ Great comprehension.

Complex business logic:

```python
result = []

for user in users:
    if not user["active"]:
        continue

    if user["age"] < 18:
        continue

    score = calculate_complex_score(user)

    if score > threshold:
        result.append(
            build_output(user, score)
        )
```

✅ Normal loop is often much clearer.

### 🔥 Rule

```text
Simple + readable → 🏗️ comprehension
Complex + multi-step → 🔄 normal loop
```

---

# ⚠️ 31. Over-Complex Comprehension

Avoid code like:

```python
result = [
    transform(
        x,
        y,
        z
    )
    for x in xs
    for y in ys
    for z in zs
    if complex_condition(x, y, z)
    if another_condition(x, y, z)
]
```

Even if valid, readability can collapse.

Better:

```python
result = []

for x in xs:
    for y in ys:
        for z in zs:
            if not complex_condition(x, y, z):
                continue

            if not another_condition(x, y, z):
                continue

            result.append(
                transform(x, y, z)
            )
```

---

# 🧠 32. `if` Position Matters

Filtering:

```python
[
    x
    for x in numbers
    if x > 0
]
```

Conditional expression:

```python
[
    x if x > 0 else 0
    for x in numbers
]
```

Difference:

```text
Filtering
→ removes elements

Conditional expression
→ keeps element count but chooses value
```

---

# 🧩 33. Nested Comprehension vs Matrix Transpose

Matrix:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
```

Transpose:

```python
transposed = [
    list(column)
    for column in zip(*matrix)
]
```

Result:

```text
[
    [1, 4],
    [2, 5],
    [3, 6],
]
```

Useful example of:

```text
🔗 zip
⭐ unpacking
🏗️ comprehension
```

---

# 🧪 34. Prediction Practice

### Challenge 1

```python
numbers = [1, 2, 3, 4]

result = [
    x * 2
    for x in numbers
    if x % 2 == 0
]

print(result)
```

### Challenge 2

```python
result = {
    x: x ** 2
    for x in range(4)
}

print(result)
```

### Challenge 3

```python
result = {
    x % 2
    for x in range(6)
}

print(result)
```

### Challenge 4

```python
result = [
    (x, y)
    for x in range(2)
    for y in range(2)
]

print(result)
```

### Challenge 5

```python
result = [
    "even" if x % 2 == 0 else "odd"
    for x in range(4)
]

print(result)
```

### Challenge 6

```python
numbers = [1, -2, 3]

result = (
    x
    for x in numbers
    if x > 0
)

print(result)
print(list(result))
```

---

# 🧪 35. Complete Comprehension Practice

```python
numbers = range(1, 11)

# 📋 List
squares = [
    x ** 2
    for x in numbers
]

# 🎯 Filter
evens = [
    x
    for x in numbers
    if x % 2 == 0
]

# 🔀 Conditional transformation
labels = [
    "Even" if x % 2 == 0 else "Odd"
    for x in numbers
]

# 🔢 Set
unique_remainders = {
    x % 3
    for x in numbers
}

# 📚 Dictionary
square_map = {
    x: x ** 2
    for x in numbers
}

# 🌱 Generator
square_sum = sum(
    x ** 2
    for x in numbers
)

print(squares)
print(evens)
print(labels)
print(unique_remainders)
print(square_map)
print(square_sum)
```

---

# 🏗️ 36. Production Example

API-style records:

```python
users = [
    {
        "id": 1,
        "name": "Kaushik",
        "active": True,
        "roles": ["admin", "developer"],
    },
    {
        "id": 2,
        "name": "Alex",
        "active": False,
        "roles": ["developer"],
    },
    {
        "id": 3,
        "name": "Sam",
        "active": True,
        "roles": ["editor"],
    },
]
```

Active users:

```python
active_users = [
    user
    for user in users
    if user["active"]
]
```

Index by ID:

```python
user_by_id = {
    user["id"]: user
    for user in users
}
```

Extract names:

```python
active_names = [
    user["name"]
    for user in users
    if user["active"]
]
```

Flatten roles:

```python
roles = {
    role
    for user in users
    for role in user["roles"]
}
```

---

# 🧠 37. Comprehension Architecture

```text
                    🏗️ COMPREHENSION
                           │
             ┌─────────────┼─────────────┐
             ▼             ▼             ▼
         📥 Input       🎯 Filter      🧮 Transform
             │             │             │
         iterable          if          expression
             │             │             │
             └─────────────┼─────────────┘
                           ▼
                     📦 Result
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼                ▼
        📋 list          🔢 set           📚 dict

                       🌱 Generator
```

---

# 🔥 38. Comprehension Golden Pattern

### List

```python
[
    expression
    for item in iterable
]
```

### Filtered List

```python
[
    expression
    for item in iterable
    if condition
]
```

### Conditional Value

```python
[
    value_if_true
    if condition
    else value_if_false
    for item in iterable
]
```

### Set

```python
{
    expression
    for item in iterable
}
```

### Dict

```python
{
    key_expression: value_expression
    for item in iterable
}
```

### Generator

```python
(
    expression
    for item in iterable
)
```

---

# 🎯 39. Comprehension Checklist

```text
☐ Explain comprehension
☐ List comprehension
☐ Understand expression part
☐ Understand for part
☐ Filtering with if
☐ Conditional expression with if/else
☐ Set comprehension
☐ Dictionary comprehension
☐ Generator expression
☐ Nested comprehensions
☐ Multiple conditions
☐ String comprehensions
☐ range()
☐ enumerate()
☐ zip()
☐ Structured-data unpacking
☐ Flatten nested collections
☐ Comprehension scope
☐ Evaluation order
☐ Mutable-object aliasing
☐ Shallow/deep copying
☐ Transform + filter
☐ Dict filtering/inversion
☐ Set normalization
☐ Generator with sum/any/all
☐ List vs generator trade-offs
☐ Readability judgment
☐ Avoid over-complex comprehensions
☐ Trace nested comprehensions
☐ Production patterns
```

---

# 🏆 40. Mastery Standard

Tumhe immediately convert karna aana chahiye:

### Normal Loop

```python
result = []

for number in numbers:
    if number % 2 == 0:
        result.append(number ** 2)
```

### Comprehension

```python
result = [
    number ** 2
    for number in numbers
    if number % 2 == 0
]
```

Aur identify karna:

```text
number ** 2 → 🧮 expression
for number → 🔄 iteration
if ...      → 🎯 filter
[...]       → 📋 result list
```

---

# 🧠 Advanced Mastery

Ye difference crystal clear hona chahiye:

```python
# 🎯 Filter
[x for x in numbers if x > 0]

# 🔀 Conditional value
[x if x > 0 else 0 for x in numbers]

# 📋 Eager list
[x * 2 for x in numbers]

# 🌱 Lazy generator
(x * 2 for x in numbers)
```

Meaning:

```text
🎯 Filter
→ elements remove ho sakte hain

🔀 Conditional
→ elements remain, value changes

📋 List
→ collection immediately materialized

🌱 Generator
→ values lazily produced
```

---

# 🔥 Golden Rules

```text
1️⃣ 🏗️ Comprehension = concise collection construction.

2️⃣ 📋 List comprehension creates a list immediately.

3️⃣ 🔢 Set comprehension produces unique set elements.

4️⃣ 📚 Dict comprehension creates key-value mappings.

5️⃣ 🌱 Generator expression is lazy.

6️⃣ 🎯 `if` after iterable filters elements.

7️⃣ 🔀 `if/else` before `for` chooses the produced value.

8️⃣ 🔄 Nested comprehensions follow nested-loop order.

9️⃣ 🧠 Comprehension iteration variables have their own implicit scope.

🔟 🧬 Comprehensions don't automatically deep-copy mutable objects.

1️⃣1️⃣ 📖 Readability > cleverness.

1️⃣2️⃣ 🏗️ Use a normal loop when business logic becomes multi-step or difficult to read.

1️⃣3️⃣ ⚡ Prefer generator expressions when lazy, one-pass processing is sufficient.

1️⃣4️⃣ 🧠 Choose list/set/dict/generator based on the desired result semantics.
```

---

# 🚀 Next

➡️ **14_🔄_Iteration**

<div align="center">

### 🐍 Python Language Learning

**Comprehensions → Iteration → Exceptions → File Handling → Modules**

🔥 **Write compact code only when the compact code stays clear.**

</div>
