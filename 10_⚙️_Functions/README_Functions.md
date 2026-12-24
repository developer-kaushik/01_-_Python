# ⚙️ Python Functions

> 🎯 **Goal:** Python functions ko deeply understand karna — definition, calling, parameters, arguments, return values, scopes, first-class functions, higher-order functions, closures, recursion, generators, decorators connection, typing, errors aur production design.

---

# 🗺️ Functions Learning Map

| # | ⚙️ Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Function kya hai | Reusable behavior |
| 02 | `def` | Function definition |
| 03 | 📞 Function Call | Function execute karna |
| 04 | 📥 Parameters | Inputs define karna |
| 05 | 📤 Arguments | Inputs pass karna |
| 06 | 🎯 Positional Arguments | Position-based passing |
| 07 | 🏷️ Keyword Arguments | Name-based passing |
| 08 | ⭐ Default Parameters | Optional inputs |
| 09 | `*args` | Variable positional arguments |
| 10 | `**kwargs` | Variable keyword arguments |
| 11 | `/` Positional-only | API design |
| 12 | `*` Keyword-only | Explicit parameters |
| 13 | 📤 `return` | Function result |
| 14 | 🚫 Implicit `None` | No explicit return |
| 15 | 🔄 Multiple Return Values | Tuple packing/unpacking |
| 16 | 🧮 Expression Functions | Compact functions |
| 17 | 📝 Docstrings | Documentation |
| 18 | 🏷️ Type Hints | Function contracts |
| 19 | 🧠 Scope | LEGB connection |
| 20 | 🌍 Global Variables | Module-level names |
| 21 | ⚙️ Local Variables | Function scope |
| 22 | 🔗 `nonlocal` | Enclosing function scope |
| 23 | 🥇 First-Class Functions | Functions as values |
| 24 | 🧩 Higher-Order Functions | Functions taking/returning functions |
| 25 | ⚡ `lambda` | Anonymous functions |
| 26 | 🧠 Closures | Captured state |
| 27 | 🔄 Recursion | Function calling itself |
| 28 | 🌱 Generators | `yield` |
| 29 | 📞 Callback | Passing functions |
| 30 | 🧰 `map` / `filter` / `sorted` | Functional patterns |
| 31 | 🧠 Positional/Keyword Rules | Argument binding |
| 32 | ⚠️ Mutable Defaults | Common pitfall |
| 33 | ⚠️ Argument Evaluation | Default evaluation timing |
| 34 | 🧬 Function Metadata | `__name__`, `__doc__`, etc. |
| 35 | 🧠 Nested Functions | Functions inside functions |
| 36 | 🪄 Decorator Connection | Functions wrapping functions |
| 37 | 🧪 Function Tracing | Predict execution |
| 38 | ⚠️ Common Mistakes | Function bugs |
| 39 | 🏗️ Production Design | Clean function architecture |
| 40 | 🏆 Function Mastery | Complete mental model |

---

# 🧠 01. Function Kya Hai?

Function reusable behavior ka named block hota hai.

Example:

```python
def greet():
    print("👋 Hello Python")
```

Function ko call:

```python
greet()
```

Mental model:

```text
⚙️ Function Definition
       ↓
📦 Reusable Logic
       ↓
📞 Function Call
       ↓
📤 Result / Side Effect
```

---

# `def` 02. Function Definition

Basic syntax:

```python
def function_name():
    # function body
    ...
```

Example:

```python
def greet():
    print("👋 Hello")
```

Structure:

```text
def
 │
 ▼
🏷️ function_name
 │
 ▼
📥 parameters
 │
 ▼
:
 │
 ▼
📦 indented body
```

---

# 📞 03. Function Call

Definition automatically function body execute nahi karti.

```python
def greet():
    print("Hello")
```

Yahan tak:

```text
⚙️ Function created
❌ Body not executed yet
```

Call:

```python
greet()
```

Ab:

```text
📞 Call
 ↓
⚙️ Body executes
```

---

# 📥 04. Parameters

Function definition ke variables:

```python
def greet(name):
    print(f"Hello {name}")
```

`name` parameter hai.

```text
def greet(name):
          └── 🧩 parameter
```

---

# 📤 05. Arguments

Call ke time passed values:

```python
greet("Kaushik")
```

`"Kaushik"` argument hai.

```text
Parameter → name
Argument  → "Kaushik"
```

---

# 🎯 06. Positional Arguments

Position ke basis par bind:

```python
def add(a, b):
    return a + b


print(add(10, 20))
```

Mapping:

```text
a → 10
b → 20
```

---

# 🏷️ 07. Keyword Arguments

Parameter name explicitly:

```python
def create_user(name, age):
    return {
        "name": name,
        "age": age,
    }


user = create_user(
    name="Kaushik",
    age=25,
)
```

Mapping clear hai:

```text
name → "Kaushik"
age  → 25
```

---

# ⭐ 08. Default Parameters

Optional input:

```python
def greet(name="Guest"):
    print(f"👋 Hello {name}")
```

Calls:

```python
greet()
greet("Kaushik")
```

Results:

```text
Hello Guest
Hello Kaushik
```

---

# ⭐ Default Evaluation — Important

Default expressions function definition time par evaluate hote hain.

Example:

```python
def create():
    items = []
```

Actually above function mein local list each call par create hoti hai.

Problematic pattern:

```python
def add_item(item, items=[]):
    items.append(item)
    return items
```

Same default list calls ke beech reuse ho sakti hai.

### ✅ Safe Pattern

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

---

# `*args` 09. Variable Positional Arguments

Multiple positional arguments capture:

```python
def total(*numbers):
    return sum(numbers)


print(total(10, 20, 30))
```

Inside:

```text
numbers → tuple
```

Conceptually:

```python
total(10, 20, 30)

        ↓

numbers = (10, 20, 30)
```

---

# `**kwargs` 10. Variable Keyword Arguments

Multiple keyword arguments capture:

```python
def show_user(**details):
    print(details)


show_user(
    name="Kaushik",
    age=25,
    active=True,
)
```

Inside:

```text
details → dict
```

---

# `/` 11. Positional-Only Parameters

Python supports positional-only parameters using `/`.

```python
def greet(name, /, age):
    print(name, age)
```

Valid:

```python
greet("Kaushik", age=25)
```

Invalid:

```python
greet(name="Kaushik", age=25)
```

Why useful?

```text
🔒 API design
🎯 Prevent keyword coupling
```

---

# `*` 12. Keyword-Only Parameters

`*` ke baad parameters keyword-only hote hain.

```python
def create_user(name, *, age, active):
    return name, age, active
```

Valid:

```python
create_user(
    "Kaushik",
    age=25,
    active=True,
)
```

Invalid:

```python
create_user("Kaushik", 25, True)
```

### 🎯 API Clarity

```text
name → positional allowed
age → keyword required
active → keyword required
```

---

# 📤 13. `return`

Function result return karta hai:

```python
def add(a, b):
    return a + b
```

Call:

```python
result = add(10, 20)
```

Flow:

```text
📥 Inputs
 ↓
⚙️ Function
 ↓
🧮 Calculation
 ↓
📤 return
 ↓
🏷️ result
```

---

# 🚫 14. Implicit `None`

Function without explicit return:

```python
def greet():
    print("Hello")
```

Call:

```python
result = greet()
```

`result` gets:

```text
None
```

Because function reaches the end without returning a value.

---

# 🔄 15. Multiple Return Values

Example:

```python
def get_user():
    return "Kaushik", 25
```

Python tuple packing:

```text
return
 ↓
("Kaushik", 25)
```

Unpack:

```python
name, age = get_user()
```

---

# 🧮 16. Expression-Style Functions

Simple function:

```python
def square(x):
    return x * x
```

Very short functions can be expressed with `lambda` too:

```python
square = lambda x: x * x
```

Use `def` when readability or complexity grows.

---

# 📝 17. Docstrings

Documentation string:

```python
def add(a, b):
    """➕ Return the sum of a and b."""
    return a + b
```

Inspect:

```python
print(add.__doc__)
```

Docstrings can describe:

```text
🎯 Purpose
📥 Inputs
📤 Output
⚠️ Exceptions
📌 Important behavior
```

---

# 🏷️ 18. Type Hints

```python
def add(a: int, b: int) -> int:
    return a + b
```

Meaning:

```text
a → expected int
b → expected int
return → expected int
```

Important:

```text
🏷️ Type hints
≠
🚨 Automatic runtime validation
```

Static analysis tools can use these annotations.

---

# 🧠 19. Function Scope

Function ke andar created names normally local scope mein hote hain.

```python
def calculate():
    total = 100
    return total
```

`total` local name hai.

Mental model:

```text
🌍 Module Scope
   │
   └── ⚙️ calculate()
          │
          └── 🏷️ total
```

---

# 🌍 20. Global Variables

Module-level name:

```python
count = 0


def increment():
    global count
    count += 1
```

`global` function ke andar module-level binding ko rebind karne deta hai.

---

# ⚙️ 21. Local Variables

```python
def show():
    message = "Hello"
    print(message)
```

`message` local scope mein hai.

Outside:

```python
print(message)
```

❌ Name may not exist in that scope.

---

# 🔗 22. `nonlocal`

Nested function ke enclosing function scope ke name ko rebind:

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner
```

Usage:

```python
counter = outer()

print(counter())
print(counter())
```

---

# 🥇 23. First-Class Functions

Python functions objects hain.

Isliye:

```python
def greet():
    print("Hello")


say_hello = greet

say_hello()
```

Mental model:

```text
greet
  │
  ▼
📦 function object
  │
  ▼
say_hello
```

Function can be:

```text
📦 Stored
📥 Passed
📤 Returned
```

---

# 🧩 24. Higher-Order Functions

Function jo function ko accept ya return kare.

Accept:

```python
def execute(function):
    return function()


def greet():
    return "👋 Hello"


print(execute(greet))
```

Return:

```python
def make_greeter():
    def greet():
        return "👋 Hello"

    return greet
```

---

# ⚡ 25. `lambda`

Anonymous function:

```python
square = lambda x: x * x
```

Use:

```python
print(square(5))
```

Common with:

```python
sorted()
map()
filter()
```

Example:

```python
users = [
    {"name": "B", "age": 30},
    {"name": "A", "age": 20},
]

sorted_users = sorted(
    users,
    key=lambda user: user["age"],
)
```

---

# 🧠 26. Closures

Nested function enclosing scope ke values remember kar sakti hai.

```python
def make_multiplier(factor):

    def multiply(value):
        return value * factor

    return multiply
```

Usage:

```python
double = make_multiplier(2)
triple = make_multiplier(3)

print(double(10))
print(triple(10))
```

Mental model:

```text
make_multiplier(2)
        ↓
🧠 closure remembers factor=2
        ↓
double(10)
        ↓
20
```

---

# 🔄 27. Recursion

Function khud ko call kare:

```python
def countdown(number):

    if number == 0:
        return

    print(number)

    countdown(number - 1)
```

Flow:

```text
countdown(3)
  ↓
countdown(2)
  ↓
countdown(1)
  ↓
countdown(0)
  ↓
🛑 Base case
```

### 🔑 Recursion needs:

```text
1️⃣ Base case
2️⃣ Progress toward base case
3️⃣ Recursive call
```

---

# 🌱 28. Generators + Functions

Function `yield` use kare to generator function ban sakti hai.

```python
def numbers():
    yield 1
    yield 2
    yield 3
```

Call:

```python
result = numbers()
```

Immediately all values compute nahi hoti.

```text
🌱 generator
  ↓
yield 1
  ↓
pause
  ↓
yield 2
  ↓
pause
  ↓
yield 3
```

---

# 📞 29. Callback Functions

Function ko another function mein pass karna:

```python
def process(value, callback):
    return callback(value)


def double(value):
    return value * 2


print(process(10, double))
```

Mental model:

```text
📥 value
📥 callback
   ↓
⚙️ process()
   ↓
📞 callback(value)
```

---

# 🧰 30. `map`, `filter`, `sorted`

### `map`

```python
numbers = [1, 2, 3]

result = map(
    lambda x: x * 2,
    numbers,
)

print(list(result))
```

### `filter`

```python
result = filter(
    lambda x: x % 2 == 0,
    numbers,
)

print(list(result))
```

### `sorted`

```python
users = [
    {"name": "A", "age": 30},
    {"name": "B", "age": 20},
]

result = sorted(
    users,
    key=lambda user: user["age"],
)

print(result)
```

---

# 🧠 31. Argument Binding Rules

Important example:

```python
def function(a, b, c=30):
    ...
```

Valid:

```python
function(10, 20)
function(10, b=20)
function(a=10, b=20)
```

Python function call mein positional arguments generally keyword arguments se pehle aate hain:

```python
function(10, 20, c=30)
```

Invalid:

```python
function(a=10, 20)
```

❌ Positional argument after keyword argument.

---

# ⚠️ 32. Mutable Default Argument Pitfall

Problem:

```python
def add_item(item, items=[]):
    items.append(item)
    return items
```

Calls:

```python
print(add_item("A"))
print(add_item("B"))
```

Unexpected shared state ho sakta hai:

```text
["A"]
["A", "B"]
```

### ✅ Safe

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

---

# ⏱️ 33. Default Arguments Evaluation Timing

Default values function call par nahi, definition time par evaluate hote hain.

Example:

```python
def greet(name="Guest"):
    return name
```

Default `"Guest"` function definition ke time established hota hai.

For dynamic values, calculate inside the function:

```python
def timestamp(value=None):
    if value is None:
        value = current_time()
```

---

# 🧬 34. Function Metadata

Functions have useful attributes.

```python
def greet():
    """Say hello."""
    return "Hello"
```

Inspect:

```python
print(greet.__name__)
print(greet.__doc__)
print(greet.__module__)
```

Common metadata:

```text
__name__
__doc__
__module__
__annotations__
```

Advanced functions can also expose closure-related metadata such as `__closure__`.

---

# 🧠 35. Nested Functions

Function inside function:

```python
def outer():

    def inner():
        return "Hello"

    return inner()
```

Nested functions useful for:

```text
🔒 Encapsulation
🧠 Closures
🧩 Helper logic
🪄 Decorators
```

---

# 🪄 36. Functions → Decorators Connection

Decorator function ko wrap karta hai.

Basic example:

```python
def logger(function):

    def wrapper():
        print("🚀 Before")
        result = function()
        print("🏁 After")
        return result

    return wrapper
```

Usage:

```python
@logger
def greet():
    print("👋 Hello")


greet()
```

Flow:

```text
greet
 ↓
🪄 decorator
 ↓
wrapper
 ↓
📞 original function
```

> 💡 Decorators ko deep dive mein next-level topic ke roop mein separately study karna best hai.

---

# 🧠 37. Function Execution Model

Function call:

```python
result = add(10, 20)
```

Conceptually:

```text
📞 Call
  ↓
📥 Bind arguments
  ↓
🧱 Create execution frame
  ↓
⚙️ Execute body
  ↓
📤 return value
  ↓
🧹 Function frame exits
```

Advanced understanding ke liye:

```text
Frame
locals
globals
closure
```

important concepts hain.

---

# 🧪 38. Function Tracing

Code:

```python
def outer(x):
    y = x + 1

    def inner():
        return y * 2

    return inner


function = outer(10)
print(function())
```

Trace:

```text
outer(10)
   ↓
x = 10
   ↓
y = 11
   ↓
inner closure captures y
   ↓
return inner
   ↓
function()
   ↓
22
```

---

# ⚠️ 39. Common Function Mistakes

## ❌ Forgetting `()`

```python
greet
```

This references function object.

```python
greet()
```

This calls it.

---

## ❌ Missing return

```python
def add(a, b):
    a + b
```

No explicit return.

Result:

```text
None
```

Correct:

```python
def add(a, b):
    return a + b
```

---

## ❌ Mutable default

```python
def add_item(item, items=[]):
    ...
```

Prefer `None` sentinel pattern.

---

## ❌ Too many arguments

```python
def add(a, b):
    return a + b

add(1, 2, 3)
```

❌ `TypeError`

---

## ❌ Positional after keyword

```python
add(a=10, 20)
```

❌

---

## ❌ Confusing parameter and argument

```text
parameter → function definition
argument  → function call
```

---

## ❌ Overusing recursion

Recursive solutions can hit Python's recursion limit and may be less suitable than iteration for many tasks.

---

# 🏗️ 40. Production Function Design

Good function:

```python
def calculate_order_total(
    subtotal: float,
    tax_rate: float,
    discount: float = 0.0,
) -> float:
    """💰 Calculate final order total."""

    tax = subtotal * tax_rate
    total = subtotal + tax - discount

    return total
```

Characteristics:

```text
✅ Clear name
✅ Small responsibility
✅ Explicit inputs
✅ Sensible defaults
✅ Type hints
✅ Docstring
✅ Return value
✅ Easy to test
```

---

# 🧪 41. Complete Production Example

```python
from typing import Iterable


def calculate_total(
    prices: Iterable[float],
    *,
    tax_rate: float = 0.18,
) -> float:
    """💰 Calculate total including tax."""

    subtotal = sum(prices)
    tax = subtotal * tax_rate

    return subtotal + tax


prices = [100.0, 200.0, 50.0]

total = calculate_total(
    prices,
    tax_rate=0.18,
)

print(f"💰 Total: {total}")
```

Flow:

```text
📥 prices
📥 tax_rate
      ↓
⚙️ calculate_total()
      ↓
🧮 subtotal
      ↓
🧮 tax
      ↓
📤 total
```

---

# 🧩 42. Function Categories

```text
                        ⚙️ FUNCTIONS
                             │
      ┌──────────────────────┼──────────────────────┐
      ▼                      ▼                      ▼
   📝 Definition          📞 Call                📤 Return
      │                      │                      │
     def                  args                  value/None
      │
      ├── 📥 parameters
      ├── ⭐ defaults
      ├── *args
      ├── **kwargs
      ├── / positional-only
      └── * keyword-only

Advanced:
🥇 First-class
🧩 Higher-order
🧠 Closure
🔄 Recursion
🌱 Generator
🪄 Decorator
```

---

# 🧠 43. Function Mental Model

```text
                         ⚙️ FUNCTION
                              │
             ┌────────────────┼────────────────┐
             ▼                ▼                ▼
          📥 Input         🧮 Logic          📤 Output
             │                │                │
      parameters/args       body            return
             │
             ▼
          🧠 Scope
             │
      ┌──────┼──────┐
      ▼      ▼      ▼
    local  global  closure
```

---

# 🧪 44. Function Prediction Challenge

### Challenge 1

```python
def greet(name="Guest"):
    return f"Hello {name}"

print(greet())
print(greet("Kaushik"))
```

### Challenge 2

```python
def add(a, b):
    print(a + b)

result = add(10, 20)

print(result)
```

### Challenge 3

```python
def outer():
    x = 10

    def inner():
        return x + 5

    return inner


fn = outer()

print(fn())
```

### Challenge 4

```python
def values():
    return 10, 20

a, b = values()

print(a, b)
```

### Challenge 5

```python
def test(items=[]):
    items.append(1)
    return items

print(test())
print(test())
```

---

# 🧪 45. Complete Functions Practice

```python
from typing import Callable


# ⚙️ Basic function
def greet(name: str = "Guest") -> str:
    """👋 Return a greeting."""
    return f"Hello, {name}!"


# 📤 Return
def add(a: int, b: int) -> int:
    return a + b


# *args
def total(*numbers: int) -> int:
    return sum(numbers)


# **kwargs
def describe_user(**details: object) -> dict:
    return details


# 🧩 Higher-order function
def execute(
    operation: Callable[[int, int], int],
    a: int,
    b: int,
) -> int:
    return operation(a, b)


# ⚡ lambda
multiply = lambda a, b: a * b


# 🧠 Closure
def make_multiplier(factor: int):
    def multiply_by_factor(value: int) -> int:
        return value * factor

    return multiply_by_factor


# 🌱 Generator
def count_up_to(limit: int):
    number = 1

    while number <= limit:
        yield number
        number += 1


print(greet())
print(greet("Kaushik"))

print(add(10, 20))
print(total(10, 20, 30, 40))

print(
    describe_user(
        name="Kaushik",
        age=25,
        active=True,
    )
)

print(execute(add, 10, 20))
print(multiply(10, 20))

double = make_multiplier(2)

print(double(10))

for number in count_up_to(3):
    print(number)
```

---

# 🏆 46. Function Mastery Checklist

```text
☐ Explain function
☐ Define with def
☐ Call function
☐ Understand parameters
☐ Understand arguments
☐ Positional arguments
☐ Keyword arguments
☐ Default parameters
☐ *args
☐ **kwargs
☐ Positional-only /
☐ Keyword-only *
☐ return
☐ Implicit None
☐ Multiple return values
☐ Docstrings
☐ Type hints
☐ Local scope
☐ Global scope
☐ nonlocal
☐ First-class functions
☐ Higher-order functions
☐ lambda
☐ Closures
☐ Recursion
☐ Generators
☐ Callbacks
☐ map/filter/sorted
☐ Argument binding rules
☐ Mutable default pitfall
☐ Default evaluation timing
☐ Function metadata
☐ Nested functions
☐ Decorator connection
☐ Function execution frame
☐ Function tracing
☐ Production function design
```

---

# 🏆 47. Mastery Standard

Tumhe ye code completely explain karna aana chahiye:

```python
def create_multiplier(
    factor: int,
) -> callable:

    def multiply(
        value: int,
    ) -> int:
        return value * factor

    return multiply


double = create_multiplier(2)

print(double(10))
```

Breakdown:

```text
1️⃣ `create_multiplier` → outer function
2️⃣ `factor` → parameter
3️⃣ `multiply` → nested function
4️⃣ `factor` → enclosing scope value
5️⃣ Closure captures `factor`
6️⃣ `return multiply` → function object returned
7️⃣ `double` → function reference
8️⃣ `double(10)` → function call
9️⃣ Result → 20
```

---

# 🔥 Golden Rules

```text
1️⃣ ⚙️ Function = reusable behavior.

2️⃣ `def` definition banata hai; call execution trigger karta hai.

3️⃣ 📥 Parameter definition mein hota hai; argument call mein.

4️⃣ 📤 `return` function se value bahar deta hai.

5️⃣ 🚫 No explicit return → None.

6️⃣ ⭐ Default arguments definition time par evaluate hote hain.

7️⃣ ⚠️ Mutable defaults carefully handle karo.

8️⃣ 🥇 Functions Python mein first-class objects hain.

9️⃣ 🧩 Functions pass aur return kiye ja sakte hain.

🔟 🧠 Closures enclosing scope values remember kar sakti hain.

1️⃣1️⃣ 🌱 `yield` generator behavior create karta hai.

1️⃣2️⃣ 🔗 `global` module-level binding ko rebind kar sakta hai.

1️⃣3️⃣ 🔗 `nonlocal` enclosing function binding ko rebind karta hai.

1️⃣4️⃣ 🏷️ Type hints helpful hain, automatic runtime enforcement nahi.

1️⃣5️⃣ 🏗️ Good production functions small, focused, testable aur explicit hote hain.
```

---

# 🚀 Next

➡️ **11_🌳_Scope**

<div align="center">

### 🐍 Python Language Learning

**Functions → Scope → Collections → Comprehensions → OOP → Deep Python**

🔥 **Write functions that are easy to call, easy to test, and easy to understand.**

</div>
