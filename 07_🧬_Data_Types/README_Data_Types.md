# 🧬 Python Data Types

> 🎯 **Goal:** Python ke data types ko deeply understand karna — **type kya hai, objects aur types ka relationship, built-in types, mutability, numeric/text/collection types, `type()`, `isinstance()`, type conversion aur production-level type thinking**.

---

## 🗺️ Data Types Learning Map

| # | 🧬 Data Type Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Data Type kya hai | Type ka actual meaning |
| 02 | 📦 Object + Type | Every value as an object |
| 03 | 🔍 `type()` | Exact runtime type inspect karna |
| 04 | ✅ `isinstance()` | Type/category checking |
| 05 | 🔢 Numeric Types | Numbers |
| 06 | 🟢 `int` | Integers |
| 07 | 🔵 `float` | Floating-point |
| 08 | 🧪 `complex` | Complex numbers |
| 09 | 🟢 `bool` | Boolean values |
| 10 | 🚫 `NoneType` | `None` |
| 11 | 🔤 `str` | Text |
| 12 | 📋 `list` | Mutable sequence |
| 13 | 📦 `tuple` | Immutable sequence |
| 14 | 🔢 `range` | Integer sequence object |
| 15 | 📚 `dict` | Key-value mapping |
| 16 | 🔢 `set` | Unique unordered collection |
| 17 | 🧊 `frozenset` | Immutable set |
| 18 | 💾 `bytes` | Immutable binary data |
| 19 | 🛠️ `bytearray` | Mutable binary data |
| 20 | 🧩 `memoryview` | Buffer view |
| 21 | ⚙️ `function` | Callable object |
| 22 | 🧱 `class` / `type` | Type objects |
| 23 | 🌀 `iterator` | Iteration protocol objects |
| 24 | 🌱 `generator` | Lazy value production |
| 25 | 🧠 Mutability | Mutable vs immutable |
| 26 | 🆔 Identity | Object identity |
| 27 | 🧮 Equality | Value comparison |
| 28 | 🔄 Type Conversion | Explicit conversions |
| 29 | 🧬 Duck Typing | Behavior over nominal type |
| 30 | 🏷️ Type Hints | Static tooling vs runtime |
| 31 | ⚠️ Common Mistakes | Type-related pitfalls |
| 32 | 🧪 Type Prediction | Output tracing |
| 33 | 🏆 Data Type Mastery | Complete mental model |

---

# 🧠 01. Data Type Kya Hai?

**Data type** define karta hai ki ek object kis kind ka hai aur uske saath kaunse operations/protocols meaningful hain.

Example:

```python
age = 25
name = "Kaushik"
price = 99.99
```

Conceptually:

```text
age
 ↓
📦 25
 ↓
🧬 int

name
 ↓
📦 "Kaushik"
 ↓
🧬 str

price
 ↓
📦 99.99
 ↓
🧬 float
```

### 🔑 Mental Model

```text
🏷️ Name
   ↓
📦 Object
   ↓
🧬 Type
   ↓
⚙️ Supported behavior / operations
```

---

# 📦 02. Object + Type Relationship

Python mein values objects ke form mein exist karti hain.

```python
value = 100
```

Mental model:

```text
🏷️ value
   │
   ▼
📦 100
   │
   └── 🧬 int
```

String:

```python
value = "Python"
```

```text
🏷️ value
   │
   ▼
📦 "Python"
   │
   └── 🧬 str
```

---

# 🔍 03. `type()`

`type()` runtime object ka exact type inspect karne ke liye commonly use hota hai.

```python
print(type(10))
print(type(3.14))
print(type("Python"))
print(type(True))
```

Typical result:

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

### 🧠 Use

```text
🔍 type(value)
      ↓
🧬 Exact runtime type
```

---

# ✅ 04. `isinstance()`

`isinstance()` check karta hai ki object given type/class ka instance hai ya nahi.

```python
age = 25

print(isinstance(age, int))
```

➡️ `True`

Multiple candidate types:

```python
value = 25

print(isinstance(value, (int, float)))
```

➡️ `True`

### 🔑 `type()` vs `isinstance()`

```text
type(x)
   ↓
Exact type inspect

isinstance(x, T)
   ↓
T ka instance / subclass relationship check
```

---

# 🔢 05. Numeric Data Types

Common built-in numeric types:

```text
🟢 int
🔵 float
🧪 complex
```

Also:

```text
✅ bool
```

`bool` is a subclass of `int` in Python.

Example:

```python
print(isinstance(True, int))
```

➡️ `True`

---

# 🟢 06. `int`

Integers:

```python
count = 100
negative = -50
binary = 0b1010
hex_number = 0xFF
```

Python integers arbitrary precision hote hain, subject to available memory.

```python
large_number = 10**100
print(large_number)
```

---

# 🔵 07. `float`

Floating-point numbers:

```python
price = 99.99
ratio = 0.75
scientific = 1.5e3
```

Important:

```text
⚠️ float binary floating-point representation use karta hai
```

Isliye:

```python
print(0.1 + 0.2)
```

exact decimal `0.3` ke instead representation-related result de sakta hai.

For exact decimal arithmetic in suitable use cases:

```python
from decimal import Decimal
```

---

# 🧪 08. `complex`

Complex numbers:

```python
z = 2 + 3j
```

Parts:

```python
print(z.real)
print(z.imag)
```

---

# 🟢 09. `bool`

Boolean values:

```python
is_active = True
is_deleted = False
```

Type:

```python
print(type(True))
```

➡️ `bool`

Important relationship:

```text
bool
  ↓
subclass of int
```

So:

```python
True == 1
False == 0
```

but type identity differs:

```python
type(True) is int
```

➡️ `False`

---

# 🚫 10. `NoneType`

`None` ka type:

```python
print(type(None))
```

➡️ `NoneType`

Variable:

```python
result = None
```

Check:

```python
if result is None:
    print("🚫 No result")
```

---

# 🔤 11. `str`

Text data:

```python
name = "Kaushik"
message = 'Hello Python'
```

String:

```text
🧵 Sequence of Unicode text
🧊 Immutable
```

Common operations:

```python
name.upper()
name.lower()
name.strip()
name.replace("K", "k")
```

Indexing:

```python
name[0]
```

Slicing:

```python
name[0:4]
```

---

# 📋 12. `list`

Lists ordered mutable collections hain.

```python
skills = ["Python", "React", "SQL"]
```

Mutation:

```python
skills.append("AWS")
```

Index:

```python
print(skills[0])
```

Properties:

```text
✅ Ordered
✅ Mutable
✅ Allows duplicates
✅ Indexed
```

---

# 📦 13. `tuple`

Tuple ordered immutable sequence hai.

```python
point = (10, 20)
```

Properties:

```text
✅ Ordered
🧊 Immutable
✅ Indexed
✅ Can contain duplicates
```

One-item tuple:

```python
single = (10,)
```

---

# 🔢 14. `range`

`range` integer sequence represent karne wala object hai, commonly loops mein use hota hai.

```python
numbers = range(5)

print(numbers)
print(list(numbers))
```

Range object memory-efficient way mein sequence represent karta hai.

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

---

# 📚 15. `dict`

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

Common properties:

```text
🔑 Key → Value
```

Dictionary keys hashable objects hone chahiye.

---

# 🔢 16. `set`

Set unique elements ka collection hai.

```python
skills = {"Python", "React", "SQL"}
```

Duplicates automatically collapse:

```python
numbers = {1, 2, 2, 3}
```

Conceptually:

```text
{1, 2, 3}
```

Properties:

```text
✅ Unique elements
✅ Mutable set
❌ No positional indexing
```

---

# 🧊 17. `frozenset`

`frozenset` set ka immutable version hai.

```python
permissions = frozenset(
    {"read", "write"}
)
```

Properties:

```text
✅ Unique elements
🧊 Immutable
✅ Hashable when its elements are hashable
```

---

# 💾 18. `bytes`

Immutable binary data:

```python
data = b"Python"
```

Properties:

```text
💾 Binary data
🧊 Immutable
```

Indexing:

```python
print(data[0])
```

Bytes indexing integer return karta hai.

---

# 🛠️ 19. `bytearray`

Mutable binary data:

```python
data = bytearray(b"Python")

data[0] = ord("p")

print(data)
```

Difference:

```text
bytes
 ↓
🧊 Immutable

bytearray
 ↓
🧬 Mutable
```

---

# 🧩 20. `memoryview`

`memoryview` object buffer-providing object ke data ka view provide karta hai without necessarily making a copy of the data.

Example:

```python
data = bytearray(b"Python")

view = memoryview(data)

print(view[0])
```

Common advanced use:

```text
⚡ Binary data processing
💾 Buffer-oriented operations
```

---

# ⚙️ 21. Functions Are Objects

Function:

```python
def greet():
    print("Hello")
```

Function itself ek object hai.

```python
print(type(greet))
```

➡️ `function`

You can bind it:

```python
say_hello = greet

say_hello()
```

Mental model:

```text
greet
  │
  ▼
📦 function object
```

---

# 🧱 22. Classes and `type`

Class definition:

```python
class User:
    pass
```

`User` itself ek class object hai:

```python
print(type(User))
```

➡️ usually `type`

Object instance:

```python
user = User()

print(type(user))
```

➡️ `User`

Mental model:

```text
🏛️ User
   │
   └── 🧬 type → type

👤 user
   │
   └── 🧬 type → User
```

---

# 🌀 23. Iterator

Iterator woh object hai jo iteration protocol implement karta hai.

Example:

```python
numbers = iter([1, 2, 3])

print(next(numbers))
print(next(numbers))
print(next(numbers))
```

Mental model:

```text
📦 Iterable
   ↓
iter()
   ↓
🌀 Iterator
   ↓
next()
   ↓
📤 Next value
```

---

# 🌱 24. Generator

Generator function `yield` use karke generator object produce karti hai.

```python
def numbers():
    yield 1
    yield 2
    yield 3
```

Calling:

```python
result = numbers()

print(type(result))
```

➡️ generator

Generators lazy hote hain:

```text
🌱 yield value
      ↓
⏸️ Pause
      ↓
🌱 Next value
```

---

# 🧠 25. Mutability

Mutability ka matlab hai object apni state ko in-place change kar sakta hai ya nahi.

### 🧬 Mutable

```text
📋 list
📚 dict
🔢 set
bytearray
```

Example:

```python
items = [1, 2]

items.append(3)

print(items)
```

### 🧊 Immutable

Common examples:

```text
🔢 int
🔵 float
🧪 complex
✅ bool
🔤 str
📦 tuple
🧊 frozenset
💾 bytes
🚫 NoneType
```

---

# 🔄 26. Mutation vs Rebinding

### 🧬 Mutation

```python
items = [1, 2]
items.append(3)
```

Same list object change hua.

### 🔄 Rebinding

```python
items = [1, 2]
items = [3, 4]
```

Name new list object se bind hua.

Mental model:

```text
🧬 Mutation
name ─────► same object ──► changed state

🔄 Rebinding
name ─────► old object
   ↓
name ─────► new object
```

---

# 🆔 27. Identity

Object identity inspect karne ke liye:

```python
x = []
y = x

print(x is y)
print(id(x))
print(id(y))
```

Result:

```text
True
```

Conceptually:

```text
x ─────┐
       ├────► 📦 same object
y ─────┘
```

---

# 🧮 28. Equality

`==` values compare karta hai.

```python
a = [1, 2]
b = [1, 2]

print(a == b)
```

➡️ `True`

But:

```python
print(a is b)
```

➡️ `False` in this example.

Remember:

```text
== → value/equality comparison
is → identity comparison
```

---

# 🔄 29. Type Conversion

Common conversions:

```python
int("25")
float("25.5")
str(100)
list("ABC")
tuple([1, 2])
set([1, 1, 2])
```

Example:

```python
age_text = "25"
age = int(age_text)
```

Flow:

```text
🔤 "25"
   ↓
int()
   ↓
🔢 25
```

---

# 🧬 30. Duck Typing

Python often behavior-oriented programming encourage karta hai.

Example:

```python
def print_length(value):
    print(len(value))
```

Works with:

```python
print_length("Python")
print_length([1, 2, 3])
print_length((1, 2, 3))
```

Because required behavior:

```text
📏 supports len()
```

Mental model:

```text
❓ "What exact class is this?"
        ↓
sometimes less important

❓ "Does it support the operation I need?"
        ↓
often more useful
```

---

# 🏷️ 31. Type Hints

Python type hints readability aur static analysis mein help karte hain.

```python
def add(a: int, b: int) -> int:
    return a + b
```

Important:

```text
🏷️ Type hint
≠
🚨 Automatic runtime enforcement
```

Python normally runtime par function arguments ko automatically type-check nahi karta.

Type checkers such as static-analysis tools alag layer provide karte hain.

---

# 🔍 32. `type()` vs `isinstance()`

Example:

```python
class Animal:
    pass


class Dog(Animal):
    pass


dog = Dog()
```

Check:

```python
print(type(dog) is Dog)
```

➡️ `True`

And:

```python
print(isinstance(dog, Dog))
```

➡️ `True`

Also:

```python
print(isinstance(dog, Animal))
```

➡️ `True`

But:

```python
print(type(dog) is Animal)
```

➡️ `False`

### 🔑 Why?

```text
type()
   ↓
Exact runtime type

isinstance()
   ↓
Instance relationship including inheritance
```

---

# 🧩 33. Built-in Data Type Map

```text
                 🧬 PYTHON DATA TYPES
                          │
       ┌──────────────────┼──────────────────┐
       ▼                  ▼                  ▼
    🔢 Numeric          🔤 Text           📦 Collections
       │                  │                  │
   int                   str               list
   float                                   tuple
   complex                                 range
   bool                                    dict
                                           set
                                           frozenset

       ┌──────────────────┼──────────────────┐
       ▼                  ▼                  ▼
    💾 Binary           ⚙️ Callable        🌱 Iteration
       │                  │                  │
    bytes                function          iterator
    bytearray                               generator
    memoryview

                 🚫 Special
                    │
                  None
```

---

# 📊 34. Mutability Quick Table

| Type | 🧬 Mutable? | 📌 Example |
|---|---:|---|
| `int` | ❌ | `10` |
| `float` | ❌ | `3.14` |
| `complex` | ❌ | `2+3j` |
| `bool` | ❌ | `True` |
| `str` | ❌ | `"Python"` |
| `list` | ✅ | `[1, 2]` |
| `tuple` | ❌ | `(1, 2)` |
| `range` | ❌ | `range(5)` |
| `dict` | ✅ | `{"a": 1}` |
| `set` | ✅ | `{1, 2}` |
| `frozenset` | ❌ | `frozenset({1,2})` |
| `bytes` | ❌ | `b"abc"` |
| `bytearray` | ✅ | `bytearray(b"abc")` |
| `memoryview` | depends on viewed buffer | `memoryview(...)` |
| `NoneType` | ❌ | `None` |

> 💡 Mutability is a property of the object/type's behavior. `memoryview` is a view and can expose mutation of a writable underlying buffer.

---

# 🧪 35. Complete Data Type Practice

```python
# 🔢 Numeric
integer_value = 100
float_value = 3.14
complex_value = 2 + 3j
boolean_value = True

# 🚫 Special
none_value = None

# 🔤 Text
text_value = "Python"

# 📦 Collections
list_value = [1, 2, 3]
tuple_value = (1, 2, 3)
range_value = range(3)
dict_value = {"name": "Kaushik"}
set_value = {1, 2, 3}
frozenset_value = frozenset({1, 2, 3})

# 💾 Binary
bytes_value = b"Python"
bytearray_value = bytearray(b"Python")
memoryview_value = memoryview(bytearray_value)

values = [
    integer_value,
    float_value,
    complex_value,
    boolean_value,
    none_value,
    text_value,
    list_value,
    tuple_value,
    range_value,
    dict_value,
    set_value,
    frozenset_value,
    bytes_value,
    bytearray_value,
    memoryview_value,
]

for value in values:
    print(type(value).__name__)
```

---

# 🧪 36. Type Prediction Challenges

### Challenge 1

```python
print(type(True))
print(isinstance(True, int))
```

### Challenge 2

```python
a = [1, 2]
b = [1, 2]

print(a == b)
print(a is b)
```

### Challenge 3

```python
value = range(5)

print(type(value))
print(list(value))
```

### Challenge 4

```python
data = b"Python"

print(type(data))
print(data[0])
```

### Challenge 5

```python
def greet():
    pass

print(type(greet))
```

---

# ⚠️ 37. Common Mistakes

## ❌ Treating `input()` as numeric

```python
age = input("Age: ")
```

`age` is a `str`.

Use:

```python
age = int(input("Age: "))
```

---

## ❌ Using `is` for normal value equality

Avoid:

```python
if name is "Kaushik":
    ...
```

Prefer:

```python
if name == "Kaushik":
    ...
```

For singleton `None`:

```python
if value is None:
    ...
```

---

## ❌ Assuming type hints enforce runtime types

```python
def add(a: int, b: int) -> int:
    return a + b
```

Annotations help humans and tools, but they are not by themselves runtime validation.

---

## ❌ Assuming every sequence is mutable

```text
list  → ✅ mutable
tuple → 🧊 immutable
str   → 🧊 immutable
```

---

## ❌ Confusing `bool` and `int`

```python
isinstance(True, int)
```

➡️ `True`

Because `bool` is a subclass of `int`.

---

# 🧠 38. Data Type Master Mental Model

```text
                         📦 OBJECT
                            │
                            ▼
                         🧬 TYPE
                            │
          ┌─────────────────┼─────────────────┐
          ▼                 ▼                 ▼
       🔢 Value         ⚙️ Behavior        🧠 Protocols
          │                 │                 │
          ▼                 ▼                 ▼
      int / str         methods          iterable?
      list / dict       operations        callable?
      etc.                                sized?
```

---

# 🏆 39. Data Type Mastery

Tumhe ye code instantly explain karna chahiye:

```python
a = 10
b = 10.0
c = "10"
d = True
e = None

f = [1, 2, 3]
g = (1, 2, 3)
h = {"a": 1}
i = {1, 2, 3}
j = b"abc"
```

For each:

```text
🔢 What is the type?
🧬 Mutable or immutable?
🧮 What operations are natural?
🔍 How would you inspect it?
✅ How would you test compatibility?
```

---

# 🎯 40. Checklist

```text
☐ Explain data type
☐ Explain object + type relationship
☐ Use type()
☐ Use isinstance()
☐ Understand int
☐ Understand float
☐ Understand complex
☐ Understand bool
☐ Understand NoneType
☐ Understand str
☐ Understand list
☐ Understand tuple
☐ Understand range
☐ Understand dict
☐ Understand set
☐ Understand frozenset
☐ Understand bytes
☐ Understand bytearray
☐ Understand memoryview
☐ Understand function objects
☐ Understand class/type objects
☐ Understand iterators
☐ Understand generators
☐ Understand mutability
☐ Distinguish mutation vs rebinding
☐ Understand identity
☐ Understand equality
☐ Convert between common types
☐ Understand duck typing
☐ Understand type hints
☐ Distinguish type() vs isinstance()
☐ Predict runtime types
```

---

# 🔥 Golden Rules

```text
1️⃣ 🧠 Python values are objects.

2️⃣ 🧬 Every object has a type.

3️⃣ 🔍 type(x) inspects the runtime type.

4️⃣ ✅ isinstance(x, T) checks instance relationships.

5️⃣ 🧊 Immutable ≠ mutable.

6️⃣ 🧬 Mutation changes an object.

7️⃣ 🔄 Rebinding changes what a name refers to.

8️⃣ 🧮 == checks equality.

9️⃣ 🆔 is checks identity.

🔟 🏷️ Type hints help tools/readability; they are not automatic runtime enforcement.
```

---

# 🚀 Next

➡️ **08_➕_Operators**

<div align="center">

### 🐍 Python Language Learning

**Data Types → Operators → Collections → Functions → OOP → Deep Python**

🔥 **Know the type. Know its behavior. Then write the code.**

</div>
