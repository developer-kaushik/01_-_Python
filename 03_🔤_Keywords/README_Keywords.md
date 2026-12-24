# 🔤 Python Keywords

> 🎯 **Goal:** Python ke reserved keywords ko deeply understand karna — unka purpose, syntax role, categories, usage aur common mistakes.

---

## 🗺️ Keywords Learning Map

| # | 🔤 Keyword | 🎯 Main Role |
|---:|---|---|
| 01 | `and` | 🔗 Logical AND |
| 02 | `as` | 🏷️ Alias / context binding |
| 03 | `assert` | 🧪 Debugging assumption |
| 04 | `async` | ⏳ Asynchronous definition |
| 05 | `await` | ⏸️ Await async result |
| 06 | `break` | 🛑 Exit loop |
| 07 | `case` | 🎯 Pattern matching branch |
| 08 | `class` | 🏛️ Define class |
| 09 | `continue` | 🔄 Next loop iteration |
| 10 | `def` | ⚙️ Define function |
| 11 | `del` | 🗑️ Delete binding/item |
| 12 | `elif` | 🔀 Additional condition |
| 13 | `else` | 📦 Fallback branch |
| 14 | `except` | 🚨 Handle exception |
| 15 | `False` | ❌ Boolean false |
| 16 | `finally` | 🧹 Always-run cleanup block |
| 17 | `for` | 🔄 Iterate |
| 18 | `from` | 📥 Import from module |
| 19 | `global` | 🌍 Bind global name |
| 20 | `if` | 🔀 Conditional execution |
| 21 | `import` | 📦 Import module |
| 22 | `in` | 🔎 Membership / iteration |
| 23 | `is` | 🧠 Identity comparison |
| 24 | `lambda` | ⚡ Anonymous function |
| 25 | `match` | 🎯 Structural pattern matching |
| 26 | `None` | 🚫 Null-like singleton |
| 27 | `nonlocal` | 🔗 Bind enclosing-scope name |
| 28 | `not` | 🔄 Logical NOT |
| 29 | `or` | 🔗 Logical OR |
| 30 | `pass` | ⏭️ Do nothing placeholder |
| 31 | `raise` | 🚨 Raise exception |
| 32 | `return` | 📤 Return from function |
| 33 | `True` | ✅ Boolean true |
| 34 | `try` | 🛡️ Exception handling block |
| 35 | `while` | 🔁 Conditional loop |
| 36 | `with` | 🔗 Context management |
| 37 | `yield` | 🌱 Produce generator value |

---

# 🧠 01. Keyword Kya Hai?

**Keyword** Python ka ek reserved word hai jiska language mein predefined meaning hota hai.

Example:

```python
if age >= 18:
    print("Adult")
```

Yahan:

```text
if
│
└── 🔤 Keyword
```

Tum `if` ko normal variable name ki tarah use nahi kar sakte.

```python
if = 10
```

❌ Invalid Python syntax.

### 🔑 Mental Model

```text
🔤 Keyword
   ↓
🐍 Python language ka reserved word
   ↓
🎯 Special syntactic / semantic role
```

---

# 🚫 02. Keywords ko Identifier ki Tarah Use Nahi Kar Sakte

Wrong:

```python
class = "Python"
```

Wrong:

```python
def = 100
```

Wrong:

```python
return = True
```

Correct:

```python
class_name = "Python"
function_name = 100
result = True
```

---

# 🧩 03. Keyword Categories

Python keywords ko conceptual categories mein samajhna easy hota hai:

```text
                 🔤 PYTHON KEYWORDS
                         │
     ┌───────────────────┼────────────────────┐
     ▼                   ▼                    ▼
 🔀 Control          ⚙️ Definitions        🚨 Errors
     │                   │                    │
 if / elif / else    def / class         try / except
 for / while         lambda              raise / finally
 break / continue    async                assert
 match / case        yield
     │
     ▼
 🧠 Logic / Identity
 and / or / not / in / is

     ┌───────────────────┼────────────────────┐
     ▼                   ▼                    ▼
 📦 Imports          🔗 Scope              🧰 Special
 import / from       global / nonlocal     pass / del
 as                  return / yield        with / await
```

---

# 🔀 04. Conditional Keywords

## `if`

Condition true ho to block execute hota hai.

```python
age = 25

if age >= 18:
    print("✅ Adult")
```

---

## `elif`

Additional condition check karta hai.

```python
score = 75

if score >= 90:
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"

print(grade)
```

---

## `else`

Fallback block:

```python
age = 15

if age >= 18:
    print("✅ Adult")
else:
    print("🧒 Minor")
```

### 🔄 Flow

```text
if
 ↓
✅ True → block
❌ False
 ↓
elif
 ↓
else
```

---

# 🔁 05. Loop Keywords

## `for`

Iterable par iterate karta hai.

```python
for number in [1, 2, 3]:
    print(number)
```

---

## `while`

Condition true rehne tak loop chalta hai.

```python
count = 0

while count < 3:
    print(count)
    count += 1
```

---

## `break`

Loop ko immediately terminate karta hai.

```python
for number in range(10):
    if number == 5:
        break

    print(number)
```

---

## `continue`

Current iteration skip karke next iteration par jata hai.

```python
for number in range(5):
    if number == 2:
        continue

    print(number)
```

### 🧠 Difference

```text
🛑 break
   ↓
Loop se bahar

🔄 continue
   ↓
Current iteration skip
   ↓
Next iteration
```

---

# ⚙️ 06. Function Keywords

## `def`

Function define karta hai.

```python
def greet(name):
    print(f"👋 Hello, {name}!")
```

---

## `return`

Function se value return karta hai.

```python
def add(a, b):
    return a + b


result = add(10, 20)
print(result)
```

Mental model:

```text
⚙️ def
 ↓
Function create
 ↓
📥 Arguments
 ↓
🧮 Body
 ↓
📤 return
```

---

## `lambda`

Small anonymous function create karta hai.

```python
double = lambda value: value * 2

print(double(5))
```

Equivalent concept:

```python
def double(value):
    return value * 2
```

> 💡 `lambda` ko short expressions ke liye use karna common hai; complex logic ke liye `def` zyada readable hota hai.

---

# 🏛️ 07. Class Keyword

## `class`

Class define karta hai.

```python
class User:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"👋 Hello, {self.name}")
```

Usage:

```python
user = User("Kaushik")
user.greet()
```

Flow:

```text
🏛️ class
 ↓
📐 Class definition
 ↓
👤 Object creation
 ↓
⚙️ Method call
```

---

# 🧪 08. Exception Keywords

## `try`

Risky code ko exception-handling structure mein rakhta hai.

```python
try:
    number = int("100")
    print(number)
except ValueError:
    print("❌ Invalid number")
```

---

## `except`

Exception handle karta hai.

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("🚨 Cannot divide by zero")
```

---

## `finally`

Cleanup ke liye use kiya jata hai; normal flow ya handled exception ke baad run hota hai.

```python
try:
    print("🔧 Working...")
finally:
    print("🧹 Cleanup")
```

---

## `raise`

Exception explicitly raise karta hai.

```python
age = -1

if age < 0:
    raise ValueError("❌ Age cannot be negative")
```

---

## `assert`

Assumption verify karta hai.

```python
age = 25

assert age >= 0, "Age cannot be negative"

print("✅ Assertion passed")
```

### 🚨 Exception Flow

```text
try
 ↓
⚙️ Code
 ├── ✅ Success → finally
 └── ❌ Exception
       ↓
    except
       ↓
    finally
```

---

# 📦 09. Import Keywords

## `import`

Module import karta hai.

```python
import math

print(math.sqrt(25))
```

---

## `from`

Specific object import karta hai.

```python
from math import sqrt

print(sqrt(25))
```

---

## `as`

Alias provide karta hai.

```python
import math as m

print(m.sqrt(25))
```

Combined:

```python
from datetime import datetime as dt

print(dt.now())
```

Mental model:

```text
📦 Module
  │
  ├── import
  ├── from
  └── as
```

---

# 🧠 10. Logical Keywords

## `and`

Dono conditions true honi chahiye.

```python
age = 25
has_id = True

if age >= 18 and has_id:
    print("✅ Allowed")
```

---

## `or`

At least one condition true ho.

```python
is_admin = False
is_owner = True

if is_admin or is_owner:
    print("✅ Access granted")
```

---

## `not`

Boolean result ko negate karta hai.

```python
is_active = False

if not is_active:
    print("⏸️ Account inactive")
```

---

# 🔎 11. `in`

Membership test ya iteration ke liye.

Membership:

```python
skills = ["Python", "React"]

print("Python" in skills)
```

Output:

```text
True
```

Loop:

```python
for skill in skills:
    print(skill)
```

---

# 🧠 12. `is`

`is` **identity** compare karta hai.

```python
a = None

if a is None:
    print("🚫 Value is None")
```

Important distinction:

```text
==  → equality
is  → identity
```

Example:

```python
a = [1, 2]
b = [1, 2]

print(a == b)  # ✅ True
print(a is b)  # ❌ False
```

Yahan values same hain, objects necessarily same nahi.

---

# 🚫 13. `None`

`None` Python ka singleton object hai jo absence of a value ko represent karne ke liye commonly use hota hai.

```python
result = None

if result is None:
    print("🚫 No result")
```

Best comparison:

```python
if result is None:
    ...
```

---

# 🌍 14. Scope Keywords

## `global`

Function ke andar module-level global name ko rebind karne ke liye.

```python
count = 0

def increment():
    global count
    count += 1


increment()
print(count)
```

---

## `nonlocal`

Nested function mein nearest enclosing function scope ka name rebind karta hai.

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner


counter = outer()

print(counter())
print(counter())
```

### 🧭 Scope Model

```text
🌍 Global Scope
     │
     ▼
⚙️ outer()
     │
     ▼
⚙️ inner()
```

```text
global   → 🌍 Module/global scope
nonlocal → 🔗 Enclosing function scope
```

---

# 🗑️ 15. `del`

Name binding, collection item, attribute etc. delete karne ke liye use ho sakta hai.

```python
numbers = [10, 20, 30]

del numbers[1]

print(numbers)
```

Result:

```text
[10, 30]
```

Name deletion:

```python
name = "Kaushik"
del name
```

---

# ⏭️ 16. `pass`

No-op placeholder.

```python
def future_feature():
    pass
```

Class:

```python
class Empty:
    pass
```

Mental model:

```text
🧱 Block required
      +
❌ Abhi implementation nahi
      ↓
⏭️ pass
```

---

# 🧹 17. `with`

Context manager ke saath resource management ke liye.

```python
with open("example.txt", "w") as file:
    file.write("Hello Python")
```

Mental model:

```text
🔗 with
 ↓
📂 Enter resource/context
 ↓
⚙️ Work
 ↓
🧹 Exit / cleanup
```

---

# ⏳ 18. `async`

Asynchronous function define karta hai.

```python
async def fetch_data():
    print("🌐 Fetching data...")
```

---

# ⏸️ 19. `await`

Awaitable operation complete hone ka wait karta hai inside an async function/context where allowed.

```python
async def process():
    result = await fetch_data()
    return result
```

Basic mental model:

```text
⏳ async
 ↓
⚙️ Coroutine
 ↓
⏸️ await
 ↓
📤 Result
```

---

# 🌱 20. `yield`

Generator function se value produce karta hai aur execution state preserve karta hai.

```python
def numbers():
    yield 1
    yield 2
    yield 3


for number in numbers():
    print(number)
```

Mental model:

```text
⚙️ Generator
   ↓
🌱 yield 1
   ↓
⏸️ pause
   ↓
🌱 yield 2
   ↓
⏸️ pause
   ↓
🌱 yield 3
```

---

# 🎯 21. `match` + `case`

Structural pattern matching ke liye.

```python
command = "start"

match command:
    case "start":
        print("🚀 Starting")
    case "stop":
        print("🛑 Stopping")
    case _:
        print("❓ Unknown command")
```

Flow:

```text
🎯 match value
      ↓
 ┌────┼────┐
 ▼    ▼    ▼
case case case
```

`_` commonly wildcard/fallback pattern ke roop mein use hota hai in pattern matching.

---

# ✅ 22. `True` and ❌ `False`

Boolean singleton values:

```python
is_active = True
is_deleted = False
```

Example:

```python
if is_active:
    print("✅ Active")
```

Mental model:

```text
✅ True
❌ False
```

---

# 🔤 23. Complete Keyword Groups

### 🔀 Control Flow

```text
if
elif
else
for
while
break
continue
match
case
```

### ⚙️ Definitions

```text
def
class
lambda
async
yield
```

### 🚨 Exceptions

```text
try
except
finally
raise
assert
```

### 📦 Imports

```text
import
from
as
```

### 🧠 Operators / Logic

```text
and
or
not
in
is
```

### 🧭 Scope

```text
global
nonlocal
```

### 🛠️ Special / Utility

```text
pass
del
return
with
await
```

### 📌 Constants / Special Values

```text
True
False
None
```

---

# 🔍 24. Keyword vs Identifier

Ye distinction extremely important hai.

### 🔤 Keyword

```python
if
for
def
class
return
```

Python language ke reserved words.

### 🏷️ Identifier

```python
user_name
age
calculate_total
User
```

Programmer-defined names.

```text
🔤 Keyword
→ Python reserves the meaning

🏷️ Identifier
→ Programmer chooses the name
```

---

# ⚠️ 25. Common Keyword Mistakes

## ❌ Keyword as variable

```python
class = "User"
```

### ✅ Correct

```python
class_name = "User"
```

---

## ❌ `=` vs `==`

```python
if age = 18:
    ...
```

❌ Invalid.

Correct comparison:

```python
if age == 18:
    ...
```

---

## ❌ `is` for normal value equality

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

Use `is` primarily for identity checks such as:

```python
if value is None:
    ...
```

---

## ❌ `break` outside loop

```python
break
```

❌ Invalid usage.

`break` belongs to loop control.

---

## ❌ `continue` outside loop

```python
continue
```

❌ Invalid usage.

---

## ❌ `return` outside function

```python
return 100
```

❌ Invalid at module level.

---

# 🧠 26. Keyword Mental Model

```text
                         🔤 KEYWORDS
                              │
      ┌───────────────┬───────┼────────┬───────────────┐
      ▼               ▼       ▼        ▼               ▼
     🔀              ⚙️      🚨       📦              🧠
   Control         Define   Errors   Import          Logic
      │               │       │        │               │
 if/elif/else      def      try      import          and
 for/while         class    except   from            or
 break/continue    lambda   raise    as              not
 match/case        async    finally                   in
                   yield    assert                    is
```

---

# 🧪 27. All-Major-Keyword Practice Program

```python
import math as m


GLOBAL_COUNT = 0


def create_user(name, age):
    global GLOBAL_COUNT

    GLOBAL_COUNT += 1

    if age < 0:
        raise ValueError("Age cannot be negative")

    return {
        "name": name,
        "age": age,
    }


def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


def generate_numbers():
    yield 1
    yield 2
    yield 3


class User:
    def __init__(self, name):
        self.name = name

    async def display(self):
        print(f"👤 {self.name}")


def main():
    user = create_user("Kaushik", 25)

    assert user["age"] >= 0

    if user["age"] >= 18 and "name" in user:
        print("✅ Valid adult user")
    elif user["age"] > 0:
        print("🧒 Minor user")
    else:
        print("🚫 Invalid user")

    match user["age"]:
        case 25:
            print("🎯 Age is exactly 25")
        case _:
            print("🔎 Different age")

    if user.get("email") is None:
        print("📧 Email missing")

    for number in generate_numbers():
        if number == 2:
            continue

        print(f"🔢 {number}")

    for number in range(10):
        if number == 5:
            break

        print(f"🔄 Loop: {number}")

    with open("keyword_demo.txt", "w", encoding="utf-8") as file:
        file.write("🐍 Python Keywords")

    values = [1, 2, 3]

    del values[0]

    if not False or True:
        print("🧠 Logical keywords executed")

    print(f"🌍 Global count: {GLOBAL_COUNT}")
    print(f"🧮 Square root: {m.sqrt(16)}")


if __name__ == "__main__":
    main()
```

---

# 🎯 28. Keyword Checklist

```text
☐ Explain what a keyword is
☐ Distinguish keyword vs identifier
☐ Use if / elif / else
☐ Use for / while
☐ Understand break / continue
☐ Define functions with def
☐ Return values with return
☐ Understand lambda
☐ Define classes with class
☐ Handle exceptions with try / except
☐ Understand finally
☐ Raise exceptions with raise
☐ Use assert
☐ Import with import / from / as
☐ Understand and / or / not
☐ Understand in
☐ Understand is
☐ Understand None
☐ Understand global / nonlocal
☐ Use pass
☐ Understand del
☐ Understand with
☐ Understand async / await
☐ Understand yield
☐ Understand match / case
☐ Understand True / False
```

---

# 🏆 29. Mastery Questions

Before moving ahead, explain these without looking at notes:

```text
1️⃣ Keyword kya hota hai?

2️⃣ Keyword aur identifier mein difference kya hai?

3️⃣ break aur continue mein difference?

4️⃣ == aur is mein difference?

5️⃣ import, from aur as ka role?

6️⃣ global aur nonlocal ka difference?

7️⃣ return aur yield mein difference?

8️⃣ pass ka use kyun hota hai?

9️⃣ try / except / finally ka flow?

🔟 async aur await kya represent karte hain?
```

---

# 🚀 Next

➡️ **04_📦_Variables**

### 🐍 Python Language Learning

**Keywords → Variables → Data Types → Objects → Deep Python**

<div align="center">

🔥 **Don't memorize keywords. Understand why each keyword exists.**

</div>
