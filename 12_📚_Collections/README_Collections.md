# 📚 Python Collections

> 🎯 **Goal:** Python collections ko deeply master karna — **list, tuple, dict, set, range, mutability, indexing, slicing, copying, iteration, hashing, membership, unpacking, nested structures aur production-level collection design**.

---

# 🗺️ Collections Learning Map

| # | 📚 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Collection kya hai | Multiple values ko organize karna |
| 02 | 📦 Core Collections | `list`, `tuple`, `dict`, `set` |
| 03 | 📋 List | Ordered mutable sequence |
| 04 | 📦 Tuple | Ordered immutable sequence |
| 05 | 📚 Dictionary | Key-value mapping |
| 06 | 🔢 Set | Unique-element collection |
| 07 | 🔢 `range` | Arithmetic progression object |
| 08 | 🔤 Sequence vs Mapping | Collection categories |
| 09 | 🧬 Mutable vs Immutable | Collection behavior |
| 10 | 🔍 Indexing | Position-based access |
| 11 | ✂️ Slicing | Subsequence extraction |
| 12 | ➕ Concatenation | Combining sequences |
| 13 | 🔁 Repetition | `*` with sequences |
| 14 | 🔎 Membership | `in`, `not in` |
| 15 | 🔄 Iteration | `for` over collections |
| 16 | 🎁 Unpacking | Assigning collection values |
| 17 | ⭐ Extended Unpacking | `*rest` |
| 18 | 📋 List Methods | `append`, `extend`, etc. |
| 19 | 📦 Tuple Methods | `count`, `index` |
| 20 | 📚 Dict Methods | `get`, `keys`, `values`, etc. |
| 21 | 🔢 Set Methods | `add`, `union`, intersection |
| 22 | 🧬 Hashability | Dict/set key rules |
| 23 | 🔑 Dict Keys | Hashable key requirement |
| 24 | 🧠 Equality / Identity | `==` vs `is` |
| 25 | 📋 Copying | Shallow copy |
| 26 | 🧬 Deep Copy | `copy.deepcopy` |
| 27 | 📋 Aliasing | Shared object references |
| 28 | 🧩 Nested Collections | Collections inside collections |
| 29 | 📊 Sorting | `sorted`, `.sort()` |
| 30 | 🔍 Searching | `in`, `index`, `get`, etc. |
| 31 | 🧮 Aggregation | `sum`, `min`, `max`, etc. |
| 32 | 🧰 `collections` Module | Specialized containers |
| 33 | `Counter` | Frequency counting |
| 34 | `defaultdict` | Default values |
| 35 | `deque` | Efficient double-ended queue |
| 36 | `ChainMap` | Multiple mappings |
| 37 | `namedtuple` | Tuple-like records |
| 38 | 🧠 Collection Protocols | Iterable / Sized / Container |
| 39 | ⚠️ Common Mistakes | Collection pitfalls |
| 40 | 🧪 Prediction Practice | Trace collection behavior |
| 41 | 🏗️ Production Design | Choosing the right collection |
| 42 | 🏆 Collection Mastery | Complete mental model |

---

# 🧠 01. Collection Kya Hai?

Collection ek structure hai jo multiple values/elements ko organize aur access karne mein help karta hai.

Common built-in collections:

```text
📋 list
📦 tuple
📚 dict
🔢 set
🔢 range
```

Mental model:

```text
📚 COLLECTION
     │
     ├── 📋 Sequence
     ├── 📚 Mapping
     ├── 🔢 Set
     └── 🔢 Range
```

---

# 📦 02. Core Built-in Collections

Python ke most important collection types:

```text
📋 list
📦 tuple
📚 dict
🔢 set
```

Quick comparison:

| Type | Ordered | Mutable | Duplicates | Indexed |
|---|---:|---:|---:|---:|
| `list` | ✅ | ✅ | ✅ | ✅ |
| `tuple` | ✅ | ❌ | ✅ | ✅ |
| `dict` | ✅ insertion order | ✅ | Keys unique | Key-based |
| `set` | ❌ positional indexing | ✅ | ❌ | ❌ |
| `range` | ✅ logical sequence | ❌ | Can represent repeats | ✅ via indexing |

> 💡 Dictionary insertion order is guaranteed in modern Python. A set is not a positional sequence.

---

# 📋 03. List

List ordered mutable sequence hai.

```python
skills = ["Python", "React", "SQL"]
```

Properties:

```text
✅ Ordered
✅ Mutable
✅ Duplicates allowed
✅ Indexing
✅ Slicing
```

---

# 🔧 04. List Modification

### `append()`

One element add:

```python
skills.append("AWS")
```

### `extend()`

Multiple elements add:

```python
skills.extend(["Docker", "Linux"])
```

### `insert()`

Specific position:

```python
skills.insert(0, "Git")
```

### `remove()`

First matching value remove:

```python
skills.remove("SQL")
```

### `pop()`

Element remove + return:

```python
last = skills.pop()
```

### `clear()`

All elements remove:

```python
skills.clear()
```

---

# 📦 05. Tuple

Tuple ordered immutable sequence hai.

```python
point = (10, 20)
```

Properties:

```text
✅ Ordered
🧊 Immutable
✅ Indexed
✅ Duplicates allowed
```

One-item tuple:

```python
single = (10,)
```

---

# 🧠 06. Tuple Use Cases

Tuple useful hai jab data structure ka shape/value set change nahi karna.

```python
rgb = (255, 128, 0)
```

Function return:

```python
def get_coordinates():
    return 10, 20
```

Unpacking:

```python
x, y = get_coordinates()
```

---

# 📚 07. Dictionary

Dictionary key-value mapping hai.

```python
user = {
    "name": "Kaushik",
    "age": 25,
}
```

Access:

```python
print(user["name"])
```

Safe access:

```python
print(user.get("email"))
```

Structure:

```text
🔑 key → 📦 value
```

---

# 🔑 08. Dictionary Keys

Keys hashable hone chahiye.

Valid examples:

```python
user = {
    "name": "Kaushik",
    1: "One",
    (10, 20): "Point",
}
```

Invalid:

```python
{
    [1, 2]: "List"
}
```

❌ Lists hashable nahi hoti.

---

# 🔢 09. Set

Set unique elements ka collection hai.

```python
skills = {"Python", "React", "SQL"}
```

Duplicates collapse:

```python
numbers = {1, 2, 2, 3}
```

Result conceptually:

```text
{1, 2, 3}
```

Properties:

```text
✅ Unique elements
✅ Mutable
❌ Positional indexing nahi
```

---

# 🔢 10. `range`

`range` arithmetic progression represent karta hai.

```python
numbers = range(5)
```

Forms:

```python
range(stop)
range(start, stop)
range(start, stop, step)
```

Example:

```python
range(2, 10, 2)
```

Logical values:

```text
2, 4, 6, 8
```

Range object lazy-style representation use karta hai; values ko iteration/indexing ke through access kiya ja sakta hai without first constructing a full list.

---

# 🔤 11. Sequence vs Mapping vs Set

### 📐 Sequence

Elements position/order ke through organized:

```text
📋 list
📦 tuple
🔤 str
🔢 range
```

Typical operations:

```python
sequence[0]
sequence[1:4]
```

### 📚 Mapping

Key se lookup:

```text
📚 dict
```

```python
mapping["key"]
```

### 🔢 Set

Unique membership-focused collection:

```python
"value" in my_set
```

---

# 🧬 12. Mutable vs Immutable Collections

Mutable:

```text
📋 list
📚 dict
🔢 set
```

Immutable:

```text
📦 tuple
🔢 range
```

String bhi immutable sequence hai:

```text
🔤 str → immutable
```

---

# 🔍 13. Indexing

List:

```python
skills = ["Python", "React", "SQL"]

print(skills[0])
print(skills[-1])
```

Output:

```text
Python
SQL
```

Mental model:

```text
index:
 0      1       2
 ↓      ↓       ↓
Python React   SQL
```

---

# ✂️ 14. Slicing

Syntax:

```python
sequence[start:stop:step]
```

Example:

```python
numbers = [0, 1, 2, 3, 4, 5]

print(numbers[1:4])
```

➡️ `[1, 2, 3]`

Reverse:

```python
numbers[::-1]
```

➡️ reversed copy of the sequence.

---

# ➕ 15. Concatenation

Lists:

```python
a = [1, 2]
b = [3, 4]

result = a + b
```

➡️ `[1, 2, 3, 4]`

Tuples:

```python
(1, 2) + (3, 4)
```

➡️ `(1, 2, 3, 4)`

Strings:

```python
"Hello" + " Python"
```

➡️ `"Hello Python"`

---

# 🔁 16. Repetition

```python
[1, 2] * 3
```

➡️

```text
[1, 2, 1, 2, 1, 2]
```

String:

```python
"Hi " * 3
```

➡️ `"Hi Hi Hi "`

### ⚠️ Nested Mutable Pitfall

Avoid:

```python
matrix = [[0] * 3] * 3
```

Rows can alias the same inner list.

Safer:

```python
matrix = [[0] * 3 for _ in range(3)]
```

---

# 🔎 17. Membership

```python
skills = ["Python", "React"]

print("Python" in skills)
print("Go" not in skills)
```

Sets often provide efficient average-case membership testing:

```python
skills = {"Python", "React"}

print("Python" in skills)
```

Dictionary membership checks keys:

```python
user = {"name": "Kaushik"}

print("name" in user)
```

---

# 🔄 18. Iteration

Collections generally iterable ho sakti hain.

```python
for skill in skills:
    print(skill)
```

Dictionary:

```python
for key, value in user.items():
    print(key, value)
```

Set:

```python
for item in {1, 2, 3}:
    print(item)
```

---

# 🎁 19. Unpacking

List:

```python
numbers = [10, 20, 30]

a, b, c = numbers
```

Tuple:

```python
x, y = (100, 200)
```

Dictionary keys:

```python
a, b = {"first": 1, "second": 2}
```

Unpacking depends on iterating the object.

---

# ⭐ 20. Extended Unpacking

```python
numbers = [1, 2, 3, 4, 5]

first, *middle, last = numbers
```

Result:

```text
first  → 1
middle → [2, 3, 4]
last   → 5
```

---

# 📋 21. Important List Methods

```text
append()
extend()
insert()
remove()
pop()
clear()
index()
count()
sort()
reverse()
copy()
```

Example:

```python
numbers = [3, 1, 2]

numbers.sort()

print(numbers)
```

➡️ `[1, 2, 3]`

---

# 📦 22. Tuple Methods

Tuples intentionally have fewer mutation methods.

```text
count()
index()
```

Example:

```python
values = (10, 20, 10, 30)

print(values.count(10))
print(values.index(20))
```

---

# 📚 23. Dictionary Methods

Important:

```text
get()
keys()
values()
items()
update()
setdefault()
pop()
popitem()
clear()
copy()
```

Example:

```python
user = {
    "name": "Kaushik",
    "age": 25,
}

print(user.get("email"))
print(user.keys())
print(user.values())
print(user.items())
```

---

# 🔢 24. Set Operations

Core methods/operations:

```text
add()
remove()
discard()
pop()
clear()
union()
intersection()
difference()
symmetric_difference()
```

Example:

```python
python_skills = {"Python", "SQL", "Git"}
web_skills = {"React", "JavaScript", "Git"}

print(python_skills | web_skills)
print(python_skills & web_skills)
print(python_skills - web_skills)
```

Symbols:

```text
| → union
& → intersection
- → difference
^ → symmetric difference
```

---

# 🧬 25. Hashability

Hashable object ka hash value stable rehni chahiye during its lifetime and it must support equality consistently with that hash.

Common hashable types:

```text
🔤 str
🔢 int
🔵 float
✅ bool
📦 tuple (when all elements are hashable)
🧊 frozenset
```

Common unhashable:

```text
📋 list
📚 dict
🔢 set
```

Why important?

```text
📚 dict keys
🔢 set members
```

Hashability required hoti hai.

---

# 🧠 26. `==` vs `is` with Collections

```python
a = [1, 2]
b = [1, 2]
c = a
```

Values:

```python
a == b
```

➡️ `True`

Identity:

```python
a is b
```

➡️ `False`

Shared reference:

```python
a is c
```

➡️ `True`

---

# 📋 27. Shallow Copy

```python
original = [1, 2, 3]

copy_list = original.copy()
```

Now:

```text
original ───► 📋 object A
copy_list ──► 📋 object B
```

Different outer list.

Also:

```python
copy_list = original[:]
```

or:

```python
copy_list = list(original)
```

---

# 🧬 28. Deep Copy

Nested objects ke independent recursive copy ke liye:

```python
import copy

original = [
    [1, 2],
    [3, 4],
]

deep = copy.deepcopy(original)
```

Mental model:

```text
Shallow copy
outer → ✅ new
inner → 🔗 shared

Deep copy
outer → ✅ new
inner → ✅ new
```

Use only when necessary because deep copying can be expensive and object graphs may have special behavior.

---

# 📋 29. Aliasing

```python
a = [1, 2, 3]
b = a
```

No copy created.

```text
a ─────┐
       ├────► 📋 same object
b ─────┘
```

Mutation through either name affects the same list.

---

# 🧩 30. Nested Collections

Real applications often use nested structures:

```python
users = [
    {
        "name": "Kaushik",
        "skills": ["Python", "React"],
        "roles": {"admin"},
    },
    {
        "name": "Alex",
        "skills": ["Go", "SQL"],
        "roles": {"editor"},
    },
]
```

Structure:

```text
📋 List
 ├── 📚 Dict
 │    ├── 🔤 str
 │    ├── 📋 List
 │    └── 🔢 Set
 │
 └── 📚 Dict
      ├── 🔤 str
      ├── 📋 List
      └── 🔢 Set
```

---

# 📊 31. Sorting

Built-in `sorted()` returns a new list:

```python
numbers = [3, 1, 2]

result = sorted(numbers)

print(result)
```

Original remains unchanged.

List `.sort()` sorts in place:

```python
numbers.sort()
```

### 🎯 Custom Key

```python
users = [
    {"name": "A", "age": 30},
    {"name": "B", "age": 20},
]

result = sorted(
    users,
    key=lambda user: user["age"],
)
```

---

# 🔍 32. Searching

List:

```python
"Python" in skills
```

Index:

```python
skills.index("Python")
```

Dictionary:

```python
user.get("name")
```

Set:

```python
"Python" in skill_set
```

Choose based on desired operation, not habit.

---

# 🧮 33. Aggregation

Common built-ins:

```text
len()
sum()
min()
max()
any()
all()
```

Examples:

```python
numbers = [10, 20, 30]

print(len(numbers))
print(sum(numbers))
print(min(numbers))
print(max(numbers))
print(any(numbers))
print(all(numbers))
```

---

# 🧰 34. `collections` Module

Python standard library provides specialized containers.

```python
from collections import Counter, defaultdict, deque
```

Important:

```text
🔢 Counter
📚 defaultdict
🚪 deque
🗺️ ChainMap
📦 namedtuple
```

---

# 🔢 35. `Counter`

Frequency counting:

```python
from collections import Counter

words = ["python", "react", "python", "sql"]

counts = Counter(words)

print(counts)
print(counts["python"])
```

Useful:

```text
📊 Frequency
🏆 Most common items
```

---

# 📚 36. `defaultdict`

Missing key ke liye default factory:

```python
from collections import defaultdict

groups = defaultdict(list)

groups["python"].append("Kaushik")
groups["python"].append("Alex")

print(groups)
```

Common pattern:

```text
🔑 key
 ↓
📋 automatic default collection
```

---

# 🚪 37. `deque`

Double-ended queue:

```python
from collections import deque

queue = deque()

queue.append("A")
queue.append("B")

print(queue.popleft())
print(queue)
```

Efficient operations at both ends:

```text
append()
appendleft()
pop()
popleft()
```

---

# 🗺️ 38. `ChainMap`

Multiple mappings ko single lookup view ki tarah combine kar sakta hai.

```python
from collections import ChainMap

defaults = {"theme": "dark", "timeout": 30}
user_config = {"theme": "light"}

config = ChainMap(user_config, defaults)

print(config["theme"])
print(config["timeout"])
```

Lookup first mapping se start hota hai.

---

# 📦 39. `namedtuple`

Tuple-like record with named fields:

```python
from collections import namedtuple

Point = namedtuple(
    "Point",
    ["x", "y"],
)

point = Point(10, 20)

print(point.x)
print(point.y)
```

For new code, `dataclasses` are often a more flexible option when mutable records, defaults, validation methods, or richer behavior are needed.

---

# 🧠 40. Collection Protocols

Collections ko sirf concrete types se nahi, behavior se bhi samjho.

Important protocols/concepts:

```text
Iterable
Iterator
Sized
Container
Sequence
Mapping
Set
```

Examples:

```python
from collections.abc import Iterable, Sequence, Mapping
```

Check:

```python
print(isinstance([1, 2], Iterable))
print(isinstance((1, 2), Sequence))
print(isinstance({"a": 1}, Mapping))
```

---

# 🧩 41. Choosing the Right Collection

```text
Need ordered + mutable?
        ↓
📋 list

Need ordered + immutable?
        ↓
📦 tuple

Need key → value lookup?
        ↓
📚 dict

Need unique membership?
        ↓
🔢 set

Need immutable unique membership?
        ↓
🧊 frozenset

Need efficient both-end queue?
        ↓
🚪 deque

Need frequency counting?
        ↓
🔢 Counter
```

---

# 📊 42. Collection Decision Table

| Requirement | Best Starting Choice |
|---|---|
| Ordered mutable values | 📋 `list` |
| Fixed/immutable record-like sequence | 📦 `tuple` |
| Key-value lookup | 📚 `dict` |
| Unique membership / set math | 🔢 `set` |
| Immutable set | 🧊 `frozenset` |
| Integer progression | 🔢 `range` |
| Queue/deque operations | 🚪 `deque` |
| Frequency counting | 🔢 `Counter` |
| Grouping with defaults | 📚 `defaultdict` |
| Layered mappings | 🗺️ `ChainMap` |

---

# ⚠️ 43. Common Collection Mistakes

## ❌ List aliasing

```python
a = [1, 2]
b = a
```

This is not a copy.

---

## ❌ Nested repetition aliasing

```python
matrix = [[0] * 3] * 3
```

Rows reference the same inner list.

Prefer:

```python
matrix = [[0] * 3 for _ in range(3)]
```

---

## ❌ Mutating while iterating

Risky:

```python
for item in items:
    if should_remove(item):
        items.remove(item)
```

Safer patterns often include:

```python
items = [
    item
    for item in items
    if not should_remove(item)
]
```

or iterate over a copy when appropriate.

---

## ❌ Using mutable object as dict key

```python
data = {
    [1, 2]: "value"
}
```

❌ List is unhashable.

Use:

```python
data = {
    (1, 2): "value"
}
```

---

## ❌ Assuming set order

```python
items = {"A", "B", "C"}
```

Don't write logic that depends on positional order.

---

## ❌ Confusing `dict` membership

```python
"name" in user
```

Checks keys, not values.

For values:

```python
"Kaushik" in user.values()
```

---

# 🧪 44. Prediction Practice

### Challenge 1

```python
a = [1, 2]
b = a

b.append(3)

print(a)
```

### Challenge 2

```python
a = [1, 2]
b = a.copy()

b.append(3)

print(a)
print(b)
```

### Challenge 3

```python
matrix = [[0] * 2] * 2

matrix[0][0] = 1

print(matrix)
```

### Challenge 4

```python
data = {
    "name": "Kaushik",
    "age": 25,
}

print("name" in data)
print("Kaushik" in data)
```

### Challenge 5

```python
a = [1, 2, 3]

first, *middle, last = a

print(first)
print(middle)
print(last)
```

---

# 🧪 45. Complete Collections Practice

```python
from collections import Counter, defaultdict, deque


# 📋 list
skills = ["Python", "React", "SQL"]
skills.append("AWS")

# 📦 tuple
point = (10, 20)

# 📚 dict
user = {
    "name": "Kaushik",
    "age": 25,
}

# 🔢 set
unique_skills = {"Python", "React", "Python"}

# 🔢 range
numbers = range(5)

print("📋", skills)
print("📦", point)
print("📚", user)
print("🔢", unique_skills)
print("🔢", list(numbers))


# 🔎 Membership
print("Python" in skills)
print("name" in user)
print("React" in unique_skills)


# ✂️ Slicing
print(skills[0:2])


# 🎁 Unpacking
first, *middle, last = skills

print(first)
print(middle)
print(last)


# 🔢 Counter
counter = Counter(
    ["Python", "Python", "React", "SQL"]
)

print(counter)


# 📚 defaultdict
groups = defaultdict(list)

groups["python"].append("Kaushik")
groups["python"].append("Alex")

print(groups)


# 🚪 deque
queue = deque(["A", "B"])

queue.append("C")
queue.appendleft("START")

print(queue)
print(queue.popleft())
```

---

# 🏗️ 46. Production Collection Example

```python
users = [
    {
        "id": 1,
        "name": "Kaushik",
        "roles": {"admin", "developer"},
        "skills": ["Python", "React"],
    },
    {
        "id": 2,
        "name": "Alex",
        "roles": {"developer"},
        "skills": ["Go", "SQL"],
    },
]
```

Operations:

```python
user_by_id = {
    user["id"]: user
    for user in users
}
```

Now:

```python
print(user_by_id[1])
```

Why?

```text
📋 Original collection
       ↓
🔎 Frequent ID lookup?
       ↓
📚 Build dict index
```

This pattern improves clarity and can avoid repeated linear scans when many lookups are needed.

---

# 🧠 47. Collection Performance Intuition

Typical average-case expectations:

| Operation | `list` | `set` | `dict` |
|---|---:|---:|---:|
| Membership | O(n) | O(1) avg. | O(1) avg. key lookup |
| Append | O(1) amortized | — | — |
| Key lookup | — | — | O(1) avg. |
| Index access | O(1) | ❌ | — |
| Insert/delete middle | O(n) | O(1) avg. | O(1) avg. |
| Sort | O(n log n) | — | — |

> 💡 These are typical complexity expectations, not guarantees for every operation or adversarial case.

---

# 🧠 48. Collection Mental Model

```text
                         📚 COLLECTIONS
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
       📐 Sequence          📚 Mapping            🔢 Set
          │                    │                    │
      list / tuple            dict            set/frozenset
      str / range
          │
          ▼
   🔍 index / slice

Advanced:
🔢 Counter
📚 defaultdict
🚪 deque
🗺️ ChainMap
📦 namedtuple
```

---

# 🔥 49. Collection Master Mental Model

```text
❓ What do I need?

Need ORDER + MUTATION
        ↓
      📋 list

Need ORDER + IMMUTABILITY
        ↓
      📦 tuple

Need KEY → VALUE
        ↓
      📚 dict

Need UNIQUE MEMBERSHIP / SET MATH
        ↓
      🔢 set

Need IMMUTABLE UNIQUE SET
        ↓
      🧊 frozenset

Need DOUBLE-ENDED QUEUE
        ↓
      🚪 deque

Need FREQUENCIES
        ↓
      🔢 Counter

Need GROUPING WITH DEFAULT
        ↓
      📚 defaultdict
```

---

# 🎯 50. Collections Checklist

```text
☐ Explain collection
☐ list
☐ tuple
☐ dict
☐ set
☐ frozenset
☐ range
☐ Sequence
☐ Mapping
☐ Set
☐ Mutable vs immutable
☐ Indexing
☐ Slicing
☐ Concatenation
☐ Repetition
☐ Membership
☐ Iteration
☐ Unpacking
☐ Extended unpacking
☐ List methods
☐ Tuple methods
☐ Dict methods
☐ Set operations
☐ Hashability
☐ Dict key rules
☐ Equality vs identity
☐ Aliasing
☐ Shallow copy
☐ Deep copy
☐ Nested collections
☐ Sorting
☐ Searching
☐ Aggregation
☐ Counter
☐ defaultdict
☐ deque
☐ ChainMap
☐ namedtuple
☐ Collection protocols
☐ Choosing the right collection
☐ Collection performance intuition
☐ Trace collection behavior
☐ Production collection design
```

---

# 🏆 51. Mastery Standard

Tumhe immediately decide karna aana chahiye:

```text
👤 User records
→ 📋 list

🔎 User by ID
→ 📚 dict

🎯 Unique permissions
→ 🔢 set

📍 Fixed coordinate
→ 📦 tuple

📊 Word frequency
→ 🔢 Counter

🚪 Task queue
→ 🚪 deque

⚙️ Group values by key
→ 📚 defaultdict
```

And explain:

```python
a = [1, 2]
b = a
c = a.copy()

a.append(3)
```

```text
a ─────┐
       ├────► 📋 [1, 2, 3]
b ─────┘

c ─────► 📋 [1, 2]
```

### 🔥 Golden Rule

> **Choose a collection based on the operations your program needs, not just the shape of the data.**

---

# 🚀 Next

➡️ **13_🏗️_Comprehensions**

<div align="center">

### 🐍 Python Language Learning

**Collections → Comprehensions → Iteration → Exceptions → Files → Modules**

🔥 **Know the data structure, know its operations, then choose it intentionally.**

</div>
