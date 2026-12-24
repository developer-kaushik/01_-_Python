# 🔄 Python Iteration

> 🎯 **Goal:** Python iteration ko deeply understand karna — **iterable vs iterator, `iter()`, `next()`, `for` loop internals, `StopIteration`, generators, lazy evaluation, `enumerate()`, `zip()`, `reversed()`, custom iterators, infinite iterators aur production-level iteration patterns**.

---

# 🗺️ Iteration Learning Map

| # | 🔄 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Iteration kya hai | Values ko one-by-one process karna |
| 02 | 📦 Iterable | `for` kis object par chal sakta hai |
| 03 | 🌀 Iterator | Next value produce karne wala object |
| 04 | `iter()` | Iterable → iterator |
| 05 | `next()` | Next value retrieve karna |
| 06 | 🛑 `StopIteration` | Iterator completion signal |
| 07 | 🔄 `for` Internals | Loop actually kaise kaam karta hai |
| 08 | 📝 `for` Syntax | Basic iteration |
| 09 | 🔢 `range()` | Numeric iteration |
| 10 | 🔤 String Iteration | Characters |
| 11 | 📋 List Iteration | Elements |
| 12 | 📦 Tuple Iteration | Elements |
| 13 | 📚 Dict Iteration | Keys / values / items |
| 14 | 🔢 Set Iteration | Unique elements |
| 15 | 🧵 File Iteration | Line-by-line reading |
| 16 | 📦 `enumerate()` | Index + value |
| 17 | 🔗 `zip()` | Parallel iteration |
| 18 | 🔄 `reversed()` | Reverse iteration |
| 19 | 🪄 `sorted()` | Ordered copy iteration |
| 20 | 🎯 Conditions in Iteration | Filtering |
| 21 | 🛑 `break` | Stop iteration early |
| 22 | ⏭️ `continue` | Skip current iteration |
| 23 | 📦 Loop `else` | Normal completion |
| 24 | 🧩 Nested Iteration | Loop inside loop |
| 25 | 🌱 Generator | Lazy iteration |
| 26 | `yield` | Produce one value at a time |
| 27 | ⚡ Lazy Evaluation | Values on demand |
| 28 | ♾️ Infinite Iteration | Unbounded iterators |
| 29 | 🏗️ Custom Iterator | `__iter__`, `__next__` |
| 30 | 🧠 Iterator Protocol | Python iteration contract |
| 31 | 🔄 Iterable vs Iterator | Important distinction |
| 32 | 📋 Reusable vs One-Shot | Iteration behavior |
| 33 | 🧬 Generator Expressions | Lazy expressions |
| 34 | 🧰 `map()` / `filter()` | Iterator-producing tools |
| 35 | 🧮 `sum()` / `any()` / `all()` | Consumer functions |
| 36 | 📊 Performance | Streaming vs materialization |
| 37 | ⚠️ Common Mistakes | Iteration pitfalls |
| 38 | 🧪 Prediction Practice | Trace iteration |
| 39 | 🏗️ Production Patterns | Real-world iteration |
| 40 | 🏆 Iteration Mastery | Complete mental model |

---

# 🧠 01. Iteration Kya Hai?

**Iteration** ka matlab hai collection/sequence/stream se values ko one-by-one process karna.

Example:

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

Flow:

```text
📋 [10, 20, 30]
      ↓
   🔄 Iterate
      ↓
10 → 20 → 30
```

---

# 📦 02. Iterable Kya Hai?

**Iterable** koi aisa object hai jisse iterator obtain kiya ja sakta hai, typically `iter(obj)` ke through.

Examples:

```text
🔤 str
📋 list
📦 tuple
📚 dict
🔢 set
🔢 range
📁 file objects
```

Example:

```python
numbers = [1, 2, 3]

iterator = iter(numbers)
```

Mental model:

```text
📦 Iterable
   ↓
  iter()
   ↓
🌀 Iterator
```

---

# 🌀 03. Iterator Kya Hai?

**Iterator** object next values ko one-by-one provide karta hai.

Iterator typically:

```text
__iter__()
__next__()
```

implement karta hai.

Example:

```python
numbers = iter([10, 20, 30])

print(next(numbers))
print(next(numbers))
print(next(numbers))
```

Output:

```text
10
20
30
```

---

# `iter()` 04. Iterable → Iterator

```python
numbers = [10, 20, 30]

iterator = iter(numbers)
```

Now:

```python
print(type(numbers))
print(type(iterator))
```

Conceptually:

```text
list
 ↓
iter()
 ↓
list_iterator
```

---

# `next()` 05. Next Value

```python
iterator = iter([10, 20, 30])

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Output:

```text
10
20
30
```

Fourth call:

```python
next(iterator)
```

➡️ `StopIteration`

---

# 🛑 06. `StopIteration`

Iterator jab exhausted ho jata hai, `next()` generally `StopIteration` raise karta hai.

Example:

```python
iterator = iter([1, 2])

print(next(iterator))
print(next(iterator))

try:
    print(next(iterator))
except StopIteration:
    print("🛑 Iterator exhausted")
```

Mental model:

```text
🌀 Iterator
  ↓
1
  ↓
2
  ↓
🛑 StopIteration
```

---

# 🔄 07. `for` Loop Internals

Ye:

```python
for item in items:
    print(item)
```

Conceptually roughly:

```python
iterator = iter(items)

while True:
    try:
        item = next(iterator)
    except StopIteration:
        break

    print(item)
```

### 🧠 Core Idea

```text
for
 ↓
iter()
 ↓
next()
 ↓
body
 ↓
next()
 ↓
...
 ↓
StopIteration
 ↓
end
```

---

# 📝 08. Basic `for`

```python
skills = ["Python", "React", "SQL"]

for skill in skills:
    print(skill)
```

One element at a time process hota hai.

---

# 🔢 09. `range()`

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

`range()` ek range object return karta hai:

```python
numbers = range(5)

print(type(numbers))
```

➡️ `range`

---

# 🔤 10. String Iteration

String character-by-character iterable hai.

```python
for char in "Python":
    print(char)
```

Flow:

```text
P
y
t
h
o
n
```

---

# 📋 11. List Iteration

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

---

# 📦 12. Tuple Iteration

```python
point = (10, 20)

for value in point:
    print(value)
```

---

# 📚 13. Dictionary Iteration

By default:

```python
user = {
    "name": "Kaushik",
    "age": 25,
}

for key in user:
    print(key)
```

➡️ Keys.

Values:

```python
for value in user.values():
    print(value)
```

Key + value:

```python
for key, value in user.items():
    print(key, value)
```

Mental model:

```text
dict
 ├── keys()
 ├── values()
 └── items()
```

---

# 🔢 14. Set Iteration

```python
skills = {"Python", "React", "SQL"}

for skill in skills:
    print(skill)
```

Important:

```text
⚠️ Do not depend on set iteration order.
```

A set is membership-focused, not positional.

---

# 🧵 15. File Iteration

File objects can be iterated line-by-line.

```python
with open("data.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

Mental model:

```text
📁 File
 ↓
🧵 one line
 ↓
🧵 next line
 ↓
...
```

This is useful for large files because you don't need to load every line into a list first.

---

# 📦 16. `enumerate()`

Index + value together:

```python
skills = ["Python", "React", "SQL"]

for index, skill in enumerate(skills):
    print(index, skill)
```

Output:

```text
0 Python
1 React
2 SQL
```

Custom start:

```python
for index, skill in enumerate(skills, start=1):
    print(index, skill)
```

---

# 🔗 17. `zip()`

Multiple iterables parallel iterate:

```python
names = ["A", "B", "C"]
ages = [20, 25, 30]

for name, age in zip(names, ages):
    print(name, age)
```

Flow:

```text
A + 20
B + 25
C + 30
```

`zip()` normally stops when the shortest input is exhausted.

---

# 🔄 18. `reversed()`

Reverse iteration:

```python
numbers = [1, 2, 3, 4]

for number in reversed(numbers):
    print(number)
```

Output:

```text
4
3
2
1
```

`reversed()` returns an iterator-like object when the input supports the reverse protocol.

---

# 🪄 19. `sorted()`

`sorted()` new sorted list return karta hai.

```python
numbers = [3, 1, 2]

for number in sorted(numbers):
    print(number)
```

Original:

```python
print(numbers)
```

➡️ `[3, 1, 2]`

---

# 🎯 20. Conditions in Iteration

Filter inside loop:

```python
for number in range(10):
    if number % 2 == 0:
        print(number)
```

Flow:

```text
📦 value
 ↓
🎯 condition
 ├── ✅ process
 └── ❌ skip
```

---

# 🛑 21. `break`

Current loop immediately stop:

```python
for number in range(10):
    if number == 5:
        break

    print(number)
```

Output:

```text
0
1
2
3
4
```

---

# ⏭️ 22. `continue`

Current iteration skip:

```python
for number in range(5):
    if number == 2:
        continue

    print(number)
```

Output:

```text
0
1
3
4
```

---

# 📦 23. Loop `else`

Loop `else` normal completion without `break` par run hota hai.

```python
for number in range(3):
    print(number)
else:
    print("✅ Completed")
```

With break:

```python
for number in range(3):
    if number == 1:
        break
else:
    print("✅ Completed")
```

Here `else` does not run.

---

# 🧩 24. Nested Iteration

```python
matrix = [
    [1, 2],
    [3, 4],
]

for row in matrix:
    for value in row:
        print(value)
```

Flow:

```text
row 1
 ├── 1
 └── 2

row 2
 ├── 3
 └── 4
```

---

# 🌱 25. Generator

Generator function values lazily produce karti hai.

```python
def numbers():
    yield 1
    yield 2
    yield 3
```

Usage:

```python
for number in numbers():
    print(number)
```

Generator object:

```python
result = numbers()

print(type(result))
```

➡️ `generator`

---

# `yield` 26. One-at-a-Time Production

```python
def generate():
    yield "A"
    yield "B"
    yield "C"
```

Flow:

```text
generate()
   ↓
yield "A"
   ↓
⏸️ pause
   ↓
yield "B"
   ↓
⏸️ pause
   ↓
yield "C"
```

---

# ⚡ 27. Lazy Evaluation

List:

```python
numbers = [x * 2 for x in range(1_000_000)]
```

All results materialized.

Generator:

```python
numbers = (
    x * 2
    for x in range(1_000_000)
)
```

Values demand ke according produce ho sakti hain.

Mental model:

```text
📋 List
→ build now

🌱 Generator
→ produce when requested
```

---

# ♾️ 28. Infinite Iteration

Potentially unbounded iterator:

```python
import itertools

counter = itertools.count()

for value in counter:
    print(value)

    if value == 5:
        break
```

Mental model:

```text
0 → 1 → 2 → 3 → 4 → 5 → ...
```

Must have termination/limit when appropriate.

---

# 🏗️ 29. Custom Iterator

Custom class iterator protocol implement kar sakti hai:

```python
class CountUpTo:

    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current += 1

        return value
```

Use:

```python
for number in CountUpTo(3):
    print(number)
```

---

# 🧠 30. Iterator Protocol

Iterator generally:

```python
__iter__()
__next__()
```

provide karta hai.

`__next__()`:

```text
📤 next value
```

or:

```text
🛑 raise StopIteration
```

`__iter__()`:

```text
🌀 iterator itself / compatible iterator
```

---

# 🔄 31. Iterable vs Iterator

This distinction **extremely important**:

| Concept | Iterable | Iterator |
|---|---:|---:|
| `iter(obj)` works | ✅ | ✅ |
| `next(obj)` works directly | ❌ usually | ✅ |
| Maintains iteration state | Not necessarily | ✅ |
| Can often restart iteration | ✅ | Usually ❌ one-shot |

Example:

```python
numbers = [1, 2, 3]

print(iter(numbers))
```

List:

```text
📋 Iterable
```

Iterator:

```python
iterator = iter(numbers)
```

```text
🌀 Iterator
```

---

# 📋 32. Reusable vs One-Shot

List:

```python
numbers = [1, 2, 3]

print(list(numbers))
print(list(numbers))
```

Can iterate repeatedly.

Generator:

```python
numbers = (
    x
    for x in [1, 2, 3]
)

print(list(numbers))
print(list(numbers))
```

Second consumption empty ho sakta hai because generator exhausted.

Mental model:

```text
📋 list
→ reusable iterable

🌱 generator
→ one-shot iterator
```

---

# 🧬 33. Generator Expressions

```python
squares = (
    x ** 2
    for x in range(5)
)
```

Consume:

```python
for square in squares:
    print(square)
```

Or:

```python
total = sum(
    x ** 2
    for x in range(100)
)
```

---

# 🧰 34. `map()` and `filter()`

`map()` iterator-like object produce karta hai:

```python
numbers = [1, 2, 3]

doubled = map(
    lambda x: x * 2,
    numbers,
)

print(list(doubled))
```

`filter()`:

```python
evens = filter(
    lambda x: x % 2 == 0,
    numbers,
)

print(list(evens))
```

Both lazy-style iterator results provide karte hain.

---

# 🧮 35. `sum()`, `any()`, `all()`

Consumers iterable ko process karte hain.

```python
numbers = [1, 2, 3, 4]

print(sum(numbers))
print(any(number > 3 for number in numbers))
print(all(number > 0 for number in numbers))
```

These can consume generator expressions incrementally.

---

# 📊 36. Performance Intuition

Large data:

```python
values = (
    process(item)
    for item in source
)
```

Potential benefit:

```text
🌱 Lazy
↓
💾 Lower intermediate memory
↓
📤 Process incrementally
```

List:

```python
values = [
    process(item)
    for item in source
]
```

Useful when:

```text
📋 Need all results available
🔍 Need indexing
🔄 Need repeated iteration
```

Generator:

```text
🌱 Streaming / one-pass processing
💾 Avoid unnecessary materialization
```

> 💡 Performance depends on workload. Measure when optimization matters.

---

# 🧠 37. Iteration State

Iterator state maintain karta hai.

Example:

```python
iterator = iter(["A", "B", "C"])

print(next(iterator))
print(next(iterator))
```

State:

```text
Start:
[A, B, C]

after next:
[B, C]

after next:
[C]
```

Conceptually:

```text
🌀 iterator
   ↓
current position/state
```

---

# 🧩 38. Iterator Reuse Pitfall

```python
iterator = iter([1, 2, 3])

for x in iterator:
    print(x)

for x in iterator:
    print(x)
```

Second loop nothing print kar sakta hai because iterator exhausted hai.

If repeat needed:

```python
values = [1, 2, 3]

for x in values:
    print(x)

for x in values:
    print(x)
```

---

# 🧠 39. `for` Loop + Unpacking

Structured data:

```python
users = [
    ("Kaushik", 25),
    ("Alex", 30),
]

for name, age in users:
    print(name, age)
```

Dictionary:

```python
user = {
    "name": "Kaushik",
    "age": 25,
}

for key, value in user.items():
    print(key, value)
```

---

# 🧩 40. Nested Unpacking

```python
records = [
    ("Kaushik", (25, "India")),
    ("Alex", (30, "USA")),
]

for name, (age, country) in records:
    print(name, age, country)
```

---

# 🧠 41. Custom Iterator with `__iter__` / `__next__`

Complete:

```python
class Countdown:

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -= 1

        return value


for number in Countdown(3):
    print(number)
```

Output:

```text
3
2
1
```

---

# 🌱 42. Generator vs Custom Iterator

Generator:

```python
def countdown(start):
    while start > 0:
        yield start
        start -= 1
```

Custom iterator:

```python
class Countdown:
    ...
```

### 🧠 Difference

```text
🌱 Generator
→ simpler
→ Python manages iterator state

🏗️ Custom Iterator
→ explicit protocol implementation
→ useful for custom state/control
```

---

# 📦 43. File Streaming Pattern

Instead of:

```python
lines = file.readlines()
```

large files ke liye:

```python
for line in file:
    process(line)
```

Mental model:

```text
📁 Huge file
   ↓
🧵 line 1
   ↓
⚙️ process
   ↓
🧵 line 2
   ↓
⚙️ process
```

---

# 🔄 44. Iteration with `enumerate` + Conditions

```python
skills = [
    "Python",
    "React",
    "SQL",
    "AWS",
]

for index, skill in enumerate(skills, start=1):

    if skill == "SQL":
        continue

    print(f"{index}. {skill}")
```

Combines:

```text
📦 enumerate
🎯 if
⏭️ continue
```

---

# 🔗 45. Iteration with `zip` + Conditions

```python
names = ["A", "B", "C"]
scores = [90, 65, 80]

for name, score in zip(names, scores):
    if score >= 70:
        print(f"✅ {name}: {score}")
```

---

# 🔎 46. Search with Iteration

```python
numbers = [10, 20, 30, 40]
target = 30

for number in numbers:
    if number == target:
        print("🎯 Found")
        break
else:
    print("❌ Not found")
```

This is a clean `for` + `break` + `else` pattern.

---

# 🧠 47. Iteration vs Indexing

Bad habit:

```python
numbers = [10, 20, 30]

for index in range(len(numbers)):
    print(numbers[index])
```

Often clearer:

```python
for number in numbers:
    print(number)
```

Need index too?

```python
for index, number in enumerate(numbers):
    print(index, number)
```

### 🔥 Rule

```text
Need values only?
→ iterate values

Need index + value?
→ enumerate()

Need raw index manipulation?
→ range(len(...)) only when actually necessary
```

---

# ⚠️ 48. Common Iteration Mistakes

## ❌ Calling `next()` on a list

```python
numbers = [1, 2, 3]

next(numbers)
```

❌ List itself is iterable, not an iterator.

Correct:

```python
iterator = iter(numbers)
next(iterator)
```

---

## ❌ Reusing exhausted iterator

```python
iterator = iter([1, 2, 3])

list(iterator)
list(iterator)
```

Second result:

```text
[]
```

---

## ❌ Mutating collection while iterating

Risky:

```python
for item in items:
    items.remove(item)
```

Prefer safe patterns such as:

```python
items = [
    item
    for item in items
    if should_keep(item)
]
```

or iterate over a copy when appropriate.

---

## ❌ Depending on set order

```python
for item in {1, 2, 3}:
    ...
```

Don't assume positional ordering.

---

## ❌ Infinite loop without exit

```python
while True:
    ...
```

Ensure there is an intentional termination path where needed.

---

# 🧪 49. Iteration Prediction Practice

### Challenge 1

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
```

### Challenge 2

```python
iterator = iter([1, 2])

print(next(iterator))
print(next(iterator))

try:
    print(next(iterator))
except StopIteration:
    print("Done")
```

### Challenge 3

```python
for number in range(5):
    if number == 2:
        continue

    if number == 4:
        break

    print(number)
```

### Challenge 4

```python
values = (
    x * 2
    for x in range(3)
)

print(list(values))
print(list(values))
```

### Challenge 5

```python
names = ["A", "B"]
ages = [20, 30, 40]

print(list(zip(names, ages)))
```

---

# 🧪 50. Complete Iteration Practice

```python
numbers = [10, 20, 30, 40]

# 🌀 Iterator
iterator = iter(numbers)

while True:
    try:
        value = next(iterator)
        print(f"📤 {value}")
    except StopIteration:
        break


# 📦 enumerate
for index, value in enumerate(numbers, start=1):
    print(f"#{index} → {value}")


# 🔗 zip
names = ["A", "B", "C"]
scores = [90, 70, 85]

for name, score in zip(names, scores):
    print(f"{name}: {score}")


# 🌱 Generator
def squares(limit):
    for number in range(limit):
        yield number ** 2


for square in squares(5):
    print(f"🌱 {square}")


# 🧰 map
doubled = map(
    lambda x: x * 2,
    numbers,
)

print(list(doubled))


# 🧰 filter
evens = filter(
    lambda x: x % 2 == 0,
    numbers,
)

print(list(evens))
```

---

# 🏗️ 51. Production Example — Stream Processing

```python
def process_records(records):
    for record in records:
        if not record["active"]:
            continue

        yield {
            "id": record["id"],
            "name": record["name"].strip(),
        }


records = [
    {
        "id": 1,
        "name": " Kaushik ",
        "active": True,
    },
    {
        "id": 2,
        "name": " Alex ",
        "active": False,
    },
]

processed = process_records(records)

for record in processed:
    print(record)
```

Flow:

```text
📦 records
   ↓
🌱 generator
   ↓
🎯 active?
   ↓
⏭️ inactive → skip
   ↓
🧮 transform
   ↓
📤 yield
```

---

# 🏗️ 52. Production Example — Efficient Lookup

```python
def find_user(users, target_id):
    for user in users:
        if user["id"] == target_id:
            return user

    return None
```

Usage:

```python
user = find_user(
    users,
    target_id=42,
)
```

When there are many repeated lookups, consider building an index:

```python
user_by_id = {
    user["id"]: user
    for user in users
}
```

Then:

```python
user = user_by_id.get(42)
```

Iteration is not always the best final data-access strategy; choose the structure based on workload.

---

# 🧠 53. Iteration Architecture

```text
                        🔄 ITERATION
                             │
             ┌───────────────┼───────────────┐
             ▼               ▼               ▼
          📦 Iterable      🌀 Iterator      🌱 Generator
             │               │               │
          iter(obj)        next(obj)       yield
             │               │               │
             └───────────────┼───────────────┘
                             ▼
                        📤 One value
                             │
                        🔄 Repeat
                             │
                     🛑 StopIteration
```

---

# 🧠 54. `for` Internal Mental Model

```text
for item in iterable:
    body
```

Conceptually:

```text
iterable
   ↓
iter()
   ↓
🌀 iterator
   ↓
next()
   ↓
item
   ↓
body
   ↓
next()
   ↓
...
   ↓
StopIteration
   ↓
🏁 end
```

---

# 📊 55. Iteration Strategy Guide

```text
Need simple collection traversal?
        ↓
🔄 for

Need index + value?
        ↓
📦 enumerate

Need parallel iteration?
        ↓
🔗 zip

Need reverse traversal?
        ↓
🔄 reversed

Need sorted traversal?
        ↓
🪄 sorted

Need lazy transformation?
        ↓
🌱 generator expression

Need lazy custom pipeline?
        ↓
🌱 generator function

Need custom stateful protocol?
        ↓
🏗️ custom iterator

Need frequency / aggregation?
        ↓
🧮 consumer functions
```

---

# 🎯 56. Iteration Checklist

```text
☐ Explain iteration
☐ Explain iterable
☐ Explain iterator
☐ Use iter()
☐ Use next()
☐ Understand StopIteration
☐ Explain for-loop internals
☐ Iterate strings
☐ Iterate lists
☐ Iterate tuples
☐ Iterate dictionaries
☐ Iterate sets
☐ Iterate files
☐ Use range()
☐ Use enumerate()
☐ Use zip()
☐ Use reversed()
☐ Use sorted()
☐ Use break
☐ Use continue
☐ Understand loop else
☐ Nested iteration
☐ Generators
☐ yield
☐ Lazy evaluation
☐ Infinite iterators
☐ Custom iterators
☐ Iterator protocol
☐ Iterable vs iterator
☐ Reusable vs one-shot
☐ Generator expressions
☐ map()
☐ filter()
☐ sum()/any()/all()
☐ Streaming patterns
☐ Avoid mutation during iteration
☐ Avoid exhausted iterator bugs
☐ Trace iteration manually
☐ Design efficient iteration
```

---

# 🏆 57. Mastery Standard

Tumhe ye immediately explain karna aana chahiye:

```python
numbers = [1, 2, 3]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

And:

```text
📋 list
   ↓
iter()
   ↓
🌀 iterator
   ↓
next() → 1
next() → 2
next() → 3
next() → StopIteration
```

Also:

```python
values = (
    x * 2
    for x in range(3)
)
```

Understand:

```text
🌱 Generator expression
       ↓
⚡ lazy
       ↓
📤 one value at a time
       ↓
🛑 exhausted after consumption
```

And custom protocol:

```text
__iter__()
__next__()
    ↓
🌀 Iterator
```

---

# 🔥 Golden Rules

```text
1️⃣ 📦 Iterable → iterator produce kar sakta hai.

2️⃣ 🌀 Iterator → next value produce karta hai.

3️⃣ `iter(obj)` → iterator obtain karta hai.

4️⃣ `next(iterator)` → next value deta hai.

5️⃣ 🛑 Exhausted iterator `StopIteration` raise karta hai.

6️⃣ 🔄 `for` internally iteration protocol use karta hai.

7️⃣ 📋 List reusable iterable hai.

8️⃣ 🌱 Generator generally one-shot lazy iterator hota hai.

9️⃣ 📦 `enumerate()` → index + value.

🔟 🔗 `zip()` → parallel iteration.

1️⃣1️⃣ 🔄 `reversed()` → reverse traversal.

1️⃣2️⃣ 🪄 `sorted()` → new sorted list.

1️⃣3️⃣ 🛑 `break` → loop stop.

1️⃣4️⃣ ⏭️ `continue` → current iteration skip.

1️⃣5️⃣ 📦 Loop `else` → normal completion without `break`.

1️⃣6️⃣ 🧠 Avoid unnecessary `range(len(...))`.

1️⃣7️⃣ 🧬 Don't mutate a collection carelessly while iterating over it.

1️⃣8️⃣ ⚡ Use lazy iteration when streaming/materialization trade-off favors it.

1️⃣9️⃣ 🏗️ Use custom iterators only when explicit iteration state/protocol is useful.
```

---

# 🚀 Next

➡️ **15_🚨_Exceptions**

<div align="center">

### 🐍 Python Language Learning

**Iteration → Exceptions → File Handling → Modules → Decorators**

🔥 **Once iterable, iterator and `StopIteration` are clear, Python loops stop being magic.**

</div>
