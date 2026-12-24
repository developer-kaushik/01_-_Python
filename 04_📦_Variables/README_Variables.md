# 📦 Python Variables

> 🎯 **Goal:** Python variables ko deeply understand karna — **names, objects, references, assignment, rebinding, scope, mutability, unpacking, constants, naming conventions aur common mistakes** ke saath.

---

## 🗺️ Variables Learning Map

| # | 🧠 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 📦 Variable kya hai | Variable ka actual mental model |
| 02 | 🏷️ Name vs Variable | Python mein names ka role |
| 03 | 🧠 Object | Value kis form mein exist karti hai |
| 04 | 🔗 Reference | Name → Object relationship |
| 05 | `=` Assignment | Name binding |
| 06 | 🔄 Rebinding | Same name ko new object se bind karna |
| 07 | 🧬 Dynamic Typing | Runtime type association |
| 08 | 📝 Naming Rules | Valid variable names |
| 09 | 🐍 Naming Convention | `snake_case` |
| 10 | 🔡 Case Sensitivity | `age`, `Age`, `AGE` |
| 11 | 📦 Multiple Assignment | Multiple names at once |
| 12 | 🎁 Unpacking | Iterable values ko names mein unpack karna |
| 13 | `*` Extended Unpacking | Remaining values collect karna |
| 14 | 🔁 Swapping | Temporary variable ke bina swap |
| 15 | 🚫 `None` | No-value state |
| 16 | ✅ Constants | Constant naming convention |
| 17 | 🌍 Global Variables | Module-level names |
| 18 | ⚙️ Local Variables | Function-level names |
| 19 | 🔗 nonlocal | Enclosing scope binding |
| 20 | 🧬 Mutable Variables | Lists/dicts/sets ke effects |
| 21 | 🧊 Immutable Objects | Int/str/tuple etc. |
| 22 | 🧠 Identity | `is` |
| 23 | 🧮 Equality | `==` |
| 24 | 🔍 `id()` | Object identity inspection |
| 25 | 🗑️ `del` | Binding delete karna |
| 26 | 📋 Aliasing | Multiple names → same object |
| 27 | 📥 Input Variables | `input()` ke saath names |
| 28 | 🔄 Type Conversion | `int()`, `float()`, `str()` |
| 29 | 🧪 Variable Tracing | Name rebinding ko predict karna |
| 30 | 🏆 Variable Mastery | Complete mental model |

---

# 🧠 01. Variable Kya Hai?

Beginner books often say:

> "A variable is a box that stores a value."

Python mein is mental model ko thoda better banana zaroori hai.

Consider:

```python
age = 25
```

Useful mental model:

```text
🏷️ age
   │
   │ reference / binding
   ▼
📦 25
   │
   └── 🧬 int object
```

So Python mein:

```text
🏷️ name
   ↓
🔗 binding / reference
   ↓
📦 object
```

### 🔑 Core Idea

```text
❌ age ke andar directly 25 "box" hona
✅ age naam ka object se associated hona
```

Ye difference aage **objects, memory, mutability, functions aur OOP** mein bahut important hoga.

---

# 🏷️ 02. Name vs Variable

Python terminology ko samajhna important hai.

```python
age = 25
```

Yahan:

```text
age → name
25  → object
=   → binding / assignment operation
```

Isliye Python mein "variable" ko often practical shorthand ke roop mein use kiya jata hai, lekin internally **name binding** ka mental model zyada accurate hai.

---

# 📦 03. Object

Python values objects ke form mein represent hoti hain.

```python
age = 25
name = "Kaushik"
skills = ["Python", "JavaScript"]
```

Conceptually:

```text
age    ───► 📦 25
name   ───► 📦 "Kaushik"
skills ───► 📦 ["Python", "JavaScript"]
```

Har object ka type hota hai.

```python
print(type(age))
print(type(name))
print(type(skills))
```

Possible result:

```text
<class 'int'>
<class 'str'>
<class 'list'>
```

---

# 🔗 04. Reference / Binding

Example:

```python
x = 100
y = x
```

Conceptually:

```text
x ─────┐
       │
       ├────► 📦 100
       │
y ─────┘
```

Ab:

```python
print(x)
print(y)
```

Dono `100` show karenge.

Important:

```text
2 names
   ↓
1 object
```

---

# `=` 05. Assignment

Python mein `=` equality check nahi karta.

```python
age = 25
```

Meaning:

```text
🏷️ age
   ↓
🔗 bind
   ↓
📦 25
```

Comparison ke liye:

```python
age == 25
```

### 🔥 Remember

```text
=  → assignment
== → equality comparison
```

---

# 🔄 06. Rebinding

Same name ko new object se bind kar sakte ho.

```python
x = 10
x = 20
x = "Python"
```

Conceptually:

```text
Step 1:
x ───► 📦 10

Step 2:
x ───► 📦 20

Step 3:
x ───► 📦 "Python"
```

Important:

```text
🏷️ Name same
📦 Object different
```

---

# 🧬 07. Dynamic Typing

Python dynamically typed hai.

```python
value = 10
print(type(value))
```

➡️ `int`

Then:

```python
value = "Hello"
print(type(value))
```

➡️ `str`

Then:

```python
value = [1, 2, 3]
print(type(value))
```

➡️ `list`

Mental model:

```text
🏷️ value
  │
  ├──► 📦 int
  │
  ├──► 📦 str
  │
  └──► 📦 list
```

Same name different times par different objects refer kar sakta hai.

---

# 📝 08. Variable Naming Rules

Valid identifier rules:

```text
✅ Letters
✅ Digits (first character nahi)
✅ Underscore _
❌ Space
❌ Special symbols
❌ Keyword as name
```

Valid:

```python
user_name = "Kaushik"
age2 = 25
_private_value = 100
```

Invalid:

```python
2age = 25
```

❌ Digit se start nahi kar sakte.

```python
user-name = "Kaushik"
```

❌ `-` valid identifier character nahi hai.

```python
user name = "Kaushik"
```

❌ Space allowed nahi.

---

# 🐍 09. Naming Convention

Python mein normal variable names ke liye **snake_case** common convention hai.

Good:

```python
user_name = "Kaushik"
total_price = 999
profile_image_url = "..."
```

Avoid:

```python
usernamevalue = "Kaushik"
```

Better:

```python
user_name = "Kaushik"
```

---

# 🔡 10. Case Sensitivity

Python case-sensitive hai.

```python
age = 25
Age = 30
AGE = 40
```

Ye teen different names hain:

```text
age ≠ Age ≠ AGE
```

---

# 📦 11. Multiple Assignment

Ek line mein multiple names assign kar sakte ho.

```python
x, y = 10, 20
```

Conceptually:

```text
x ───► 10
y ───► 20
```

Another:

```python
name, age, active = "Kaushik", 25, True
```

---

# 🎁 12. Unpacking

Iterable ke values ko multiple names mein unpack kar sakte ho.

```python
numbers = [10, 20, 30]

a, b, c = numbers
```

Result:

```text
a → 10
b → 20
c → 30
```

String unpacking bhi:

```python
x, y, z = "ABC"
```

Result:

```text
x → "A"
y → "B"
z → "C"
```

---

# `*` 13. Extended Unpacking

Remaining values collect karne ke liye `*` use kar sakte ho.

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

Another:

```python
first, *rest = [10, 20, 30, 40]

print(first)
print(rest)
```

---

# 🔁 14. Variable Swapping

Python ka elegant feature:

```python
a = 10
b = 20

a, b = b, a
```

Result:

```text
a → 20
b → 10
```

Without manually creating:

```python
temp = ...
```

Mental model:

```text
Before:
a → 10
b → 20

After:
a → 20
b → 10
```

---

# 🚫 15. `None`

`None` absence/no-value state represent karne ke liye commonly use hota hai.

```python
result = None
```

Check:

```python
if result is None:
    print("🚫 No result")
```

Prefer:

```python
result is None
```

rather than comparing identity-like special values with `==`.

---

# ✅ 16. Constants

Python language normal variables ko truly immutable constant declare karne ka special keyword provide nahi karti.

Convention:

```python
MAX_RETRIES = 3
API_TIMEOUT = 30
PI_APPROX = 3.14159
```

Uppercase naming signal karta hai:

```text
⚠️ "Treat this as a constant."
```

Ye mostly developer convention hai.

---

# 🌍 17. Global Variables

Module-level name:

```python
app_name = "DuoDive"


def show_app():
    print(app_name)


show_app()
```

Function global name ko read kar sakta hai.

Rebind karna ho:

```python
counter = 0


def increment():
    global counter
    counter += 1
```

> 💡 `global` ko carefully use karo; explicit data passing often easier to reason about hota hai.

---

# ⚙️ 18. Local Variables

Function ke andar assignment se local name create ho sakta hai.

```python
def calculate():
    total = 100
    print(total)


calculate()
```

Yahan:

```text
🌍 Module
   │
   └── ⚙️ calculate()
          │
          └── 🏷️ total
```

`total` function ke local scope mein hai.

---

# 🔗 19. `nonlocal`

Nested functions mein enclosing function ke name ko rebind karne ke liye.

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner
```

Mental model:

```text
🌍 Global
   │
   └── ⚙️ outer()
         │
         └── ⚙️ inner()
               │
               └── count
```

---

# 🧬 20. Mutable Objects

Mutable objects modify ho sakte hain.

Common examples:

```text
📋 list
📚 dict
🔢 set
```

Example:

```python
numbers = [1, 2, 3]
numbers.append(4)

print(numbers)
```

Output:

```text
[1, 2, 3, 4]
```

Same object ko modify kiya ja sakta hai.

---

# 🧊 21. Immutable Objects

Common immutable examples:

```text
🔢 int
🔢 float
🔤 str
📦 tuple
✅ bool
🚫 None
```

Example:

```python
x = 10
x += 1
```

Yeh object ko in-place mutate karne ke bajay name ko new result se rebind karta hai.

Conceptually:

```text
Before:
x ───► 📦 10

After:
x ───► 📦 11
```

---

# 📋 22. Aliasing

Do names same mutable object ko refer kar sakte hain.

```python
a = [1, 2, 3]
b = a
```

Conceptually:

```text
a ─────┐
       ├────► 📦 [1, 2, 3]
b ─────┘
```

Now:

```python
b.append(4)

print(a)
```

Output:

```text
[1, 2, 3, 4]
```

Why?

```text
a aur b
   ↓
same list object
```

---

# 🧠 23. Equality vs Identity

## `==`

Values compare karta hai.

```python
a = [1, 2]
b = [1, 2]

print(a == b)
```

➡️ `True`

## `is`

Object identity compare karta hai.

```python
print(a is b)
```

➡️ Usually `False`

Mental model:

```text
== → 📊 Same value?
is → 🧠 Same object?
```

---

# 🔍 24. `id()`

`id()` object ki identity ko inspect karne ka built-in function hai.

```python
x = 100

print(id(x))
```

Aliasing:

```python
a = []
b = a

print(id(a))
print(id(b))
print(a is b)
```

Conceptually:

```text
id(a) == id(b)
       ↓
same object identity
```

> 💡 Exact numeric `id()` value ko rely/meaningful fixed identifier ki tarah treat mat karo; object identity inspect karne ke liye use karo.

---

# 🗑️ 25. `del`

`del` name binding ya collection item ko remove kar sakta hai.

```python
name = "Kaushik"

del name
```

Ab:

```python
print(name)
```

❌ `NameError`

List item:

```python
numbers = [10, 20, 30]

del numbers[1]

print(numbers)
```

Result:

```text
[10, 30]
```

---

# 📥 26. Variables + `input()`

`input()` normally string return karta hai.

```python
name = input("Enter your name: ")
```

Therefore:

```python
age = input("Enter your age: ")
```

`age` initially string hai.

Numeric calculation ke liye:

```python
age = int(input("Enter your age: "))
```

Now:

```text
📥 input()
   ↓
🔤 str
   ↓
🔄 int()
   ↓
🔢 int
```

---

# 🔄 27. Type Conversion

Common constructors:

```python
int("25")
float("25.5")
str(100)
bool(1)
```

Example:

```python
age = int("25")
price = float("99.99")
message = str(100)
```

Be careful:

```python
int("hello")
```

❌ `ValueError`

---

# 🧪 28. Variable Tracing

Is code ko mentally trace karo:

```python
x = 10
y = x

x = 20
```

Step-by-step:

```text
Step 1:
x ───► 10

Step 2:
x ───┐
     ├──► 10
y ───┘

Step 3:
x ───► 20
y ───► 10
```

So:

```python
print(x)
print(y)
```

Output:

```text
20
10
```

---

# 🧪 29. Mutable Tracing

Important example:

```python
a = [1, 2]
b = a

a.append(3)

print(a)
print(b)
```

Mental model:

```text
a ─────┐
       ├────► 📦 [1, 2]
b ─────┘

a.append(3)

a ─────┐
       ├────► 📦 [1, 2, 3]
b ─────┘
```

Output:

```text
[1, 2, 3]
[1, 2, 3]
```

---

# 🧪 30. Rebinding vs Mutation

This distinction **must** be clear.

## 🔄 Rebinding

```python
x = [1, 2]
x = [3, 4]
```

Name new object se bind hua.

```text
x ───► [1, 2]

x ───► [3, 4]
```

## 🧬 Mutation

```python
x = [1, 2]
x.append(3)
```

Same list object modify hua:

```text
x ───► [1, 2]
        ↓ mutation
x ───► [1, 2, 3]
```

### 🔥 Key Difference

```text
🔄 Rebinding → name changes what it refers to
🧬 Mutation  → object itself changes
```

---

# 🧠 31. Variable Mental Model

```text
                      🐍 PYTHON
                          │
                          ▼
                     🏷️ NAME
                          │
                    🔗 binding
                          │
                          ▼
                       📦 OBJECT
                          │
            ┌─────────────┼─────────────┐
            ▼             ▼             ▼
          🧬 type       💾 state      🧠 identity
```

Multiple names can point to one object:

```text
a ─────┐
       │
b ─────┼────► 📦 OBJECT
       │
c ─────┘
```

---

# 🧩 32. Complete Variable Example

```python
user_name = "Kaushik"
age = 25
skills = ["Python", "JavaScript"]

# 📦 Names → Objects
print(user_name)
print(age)
print(skills)

# 🔄 Rebinding
age = 26

# 🧬 Mutation
skills.append("SQL")

# 🔎 Identity
skills_copy_reference = skills

print(age)
print(skills)
print(skills is skills_copy_reference)

# 🎁 Unpacking
first_skill, *other_skills = skills

print(first_skill)
print(other_skills)
```

---

# 🏗️ 33. Production-Style Example

```python
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30


def create_profile(name: str, age: int, skills: list[str]):
    profile = {
        "name": name,
        "age": age,
        "skills": skills,
    }

    return profile


user_name = "Kaushik"
user_age = 25
user_skills = ["Python", "React", "SQL"]

profile = create_profile(
    user_name,
    user_age,
    user_skills,
)

print(profile)
```

Concepts:

```text
📌 Constants
🏷️ Names
🔤 Strings
🔢 Integers
📋 Lists
📚 Dictionary
⚙️ Function arguments
📤 Return value
🔗 References
```

---

# ⚠️ 34. Common Variable Mistakes

## ❌ Using keyword as variable

```python
class = "User"
```

✅

```python
class_name = "User"
```

---

## ❌ Confusing `=` and `==`

```python
if age = 25:
    ...
```

❌

Correct:

```python
if age == 25:
    ...
```

---

## ❌ Unexpected aliasing

```python
a = [1, 2, 3]
b = a
```

`b` independent list nahi hai.

Copy chahiye:

```python
b = a.copy()
```

Now:

```text
a ───► 📦 [1, 2, 3]
b ───► 📦 [1, 2, 3]
```

Different objects.

---

## ❌ Assuming `input()` returns number

```python
age = input("Age: ")

print(age + 1)
```

❌ `age` string hai.

Correct:

```python
age = int(input("Age: "))

print(age + 1)
```

---

## ❌ Overusing global variables

Global state:

```text
🌍 global
  ↓
many functions
  ↓
hidden dependencies
```

Often better:

```text
📥 arguments
   ↓
⚙️ function
   ↓
📤 return
```

---

# 🧪 35. Variable Prediction Challenge

Predict output before running:

### Challenge 1

```python
x = 10
y = x
x = 20

print(x)
print(y)
```

### Challenge 2

```python
a = [1, 2]
b = a

b.append(3)

print(a)
print(b)
```

### Challenge 3

```python
a, b = 10, 20
a, b = b, a

print(a, b)
```

### Challenge 4

```python
first, *middle, last = [1, 2, 3, 4, 5]

print(first)
print(middle)
print(last)
```

### Challenge 5

```python
value = 100
print(type(value))

value = "100"
print(type(value))
```

---

# 🎯 36. Variables Checklist

```text
☐ Explain variable vs name
☐ Explain object
☐ Explain reference/binding
☐ Understand =
☐ Understand ==
☐ Understand rebinding
☐ Understand dynamic typing
☐ Follow naming rules
☐ Use snake_case
☐ Understand case sensitivity
☐ Use multiple assignment
☐ Use unpacking
☐ Use extended unpacking
☐ Swap values
☐ Understand None
☐ Understand constant naming conventions
☐ Understand global names
☐ Understand local names
☐ Understand nonlocal
☐ Distinguish mutable vs immutable
☐ Understand aliasing
☐ Distinguish == vs is
☐ Use id() for identity inspection
☐ Understand del
☐ Convert input values
☐ Trace rebinding
☐ Trace mutation
☐ Explain mutation vs rebinding
```

---

# 🏆 37. Mastery Standard

Tumhe confidently ye diagram explain karna aana chahiye:

```text
              🏷️ name
                 │
                 │ binding
                 ▼
              📦 object
             /    |    \
            /     |     \
           ▼      ▼      ▼
        🧬 type  💾 state  🧠 identity
```

Aur ye difference:

```text
🔄 REBINDING
x = [1, 2]
x = [3, 4]

🧬 MUTATION
x = [1, 2]
x.append(3)
```

Finally:

```text
== → same/equal value?
is → same object?
```

---

# 🚀 Next

➡️ **05_🏷️_Identifiers**

### 🐍 Python Language Learning

**Names → Objects → References → Variables → Deep Python**

<div align="center">

🔥 **Don't think only "variable stores a value". Think "name binds to an object".**

</div>
