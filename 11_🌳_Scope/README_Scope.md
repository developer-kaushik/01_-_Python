# 🌳 Python Scope

> 🎯 **Goal:** Python scope ko deeply understand karna — **LEGB rule, namespaces, local/global/enclosing/built-in scope, name resolution, shadowing, `global`, `nonlocal`, closures, comprehensions, class scope aur common scope bugs**.

---

# 🗺️ Scope Learning Map

| # | 🌳 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Scope kya hai | Name visibility / lookup region |
| 02 | 🗃️ Namespace | Names → objects mapping |
| 03 | 🌍 Global Scope | Module-level names |
| 04 | ⚙️ Local Scope | Function-level names |
| 05 | 🔗 Enclosing Scope | Nested function scope |
| 06 | 🐍 Built-in Scope | Python built-ins |
| 07 | 🧠 LEGB Rule | Name lookup order |
| 08 | 🔍 Name Resolution | Python name search |
| 09 | 🏷️ Binding | Name create/rebind |
| 10 | 🌑 Shadowing | Outer name hide karna |
| 11 | `global` | Global binding reassign |
| 12 | `nonlocal` | Enclosing binding reassign |
| 13 | 🧩 Nested Functions | Scope nesting |
| 14 | 🧠 Closures | Captured enclosing state |
| 15 | 📦 Function Locals | Local namespace |
| 16 | 🏛️ Class Scope | Class body namespace |
| 17 | 🎭 Method Scope | Method execution scope |
| 18 | 🔄 Comprehension Scope | List/set/dict comprehensions |
| 19 | `for` Variable Scope | Loop target behavior |
| 20 | `try` Variables | Exception binding |
| 21 | `del` + Scope | Binding removal |
| 22 | ⚠️ `UnboundLocalError` | Local binding trap |
| 23 | 🚨 `NameError` | Name not found |
| 24 | 🔎 `locals()` | Local namespace inspection |
| 25 | 🌍 `globals()` | Global namespace inspection |
| 26 | 🧬 `__builtins__` | Built-in namespace connection |
| 27 | 🧩 `global` vs `nonlocal` | Important distinction |
| 28 | 🧠 Scope vs Lifetime | Visibility vs object lifetime |
| 29 | 🧪 Scope Tracing | Predict lookups |
| 30 | 🏗️ Production Design | Avoid scope complexity |
| 31 | 🏆 Scope Mastery | Complete mental model |

---

# 🧠 01. Scope Kya Hai?

**Scope** batata hai ki kisi name ko code ke kis region se directly resolve/access kiya ja sakta hai.

Example:

```python
x = 10


def show():
    y = 20
    print(x)
    print(y)
```

Yahan:

```text
🌍 x → global scope
⚙️ y → local scope of show()
```

Mental model:

```text
🌳 Scope
   ↓
👀 Where a name can be resolved
```

---

# 🗃️ 02. Namespace

Namespace names aur objects ke beech mapping maintain karta hai.

Conceptually:

```text
🏷️ name
   ↓
📦 object
```

Example:

```python
age = 25
```

Conceptually:

```text
Global Namespace
┌─────────────────┐
│ age ───────► 25 │
└─────────────────┘
```

Function ke andar:

```python
def test():
    value = 100
```

A separate local namespace is created for the function execution.

---

# 🌳 03. Four Main LEGB Scopes

Python name lookup commonly follows:

```text
L → Local
E → Enclosing
G → Global
B → Built-in
```

Full:

```text
                    🌳 LEGB
                      │
      ┌───────────────┼───────────────┐
      ▼               ▼               ▼
   ⚙️ Local       🔗 Enclosing     🌍 Global
                                          │
                                          ▼
                                     🐍 Built-in
```

Lookup generally starts nearest and moves outward.

---

# ⚙️ 04. Local Scope

Function execution ke andar assigned names normally local hote hain.

```python
def calculate():
    total = 100
    print(total)
```

`total` is local to `calculate()`.

Mental model:

```text
🌍 Module
   │
   └── ⚙️ calculate()
          │
          └── 🏷️ total
```

---

# 🔗 05. Enclosing Scope

Nested function ke outer function ka scope **enclosing scope** hota hai.

```python
def outer():
    x = 10

    def inner():
        print(x)

    inner()
```

Yahan:

```text
inner()
  │
  └── x lookup
        ↓
   🔗 enclosing scope
```

---

# 🌍 06. Global Scope

Module-level names global scope mein hote hain.

```python
app_name = "DuoDive"


def show():
    print(app_name)
```

`show()` name lookup ke time global scope tak ja sakta hai.

---

# 🐍 07. Built-in Scope

Python built-in names last lookup level par available hote hain.

Examples:

```python
print()
len()
sum()
type()
isinstance()
str()
int()
list()
```

Conceptually:

```text
B → 🐍 Built-in Namespace
```

Example:

```python
value = [1, 2, 3]

print(len(value))
```

Agar `len` local/enclosing/global mein nahi mila, built-in namespace mein lookup ho sakta hai.

---

# 🧠 08. LEGB Rule

Example:

```python
x = "global"


def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()


outer()
```

Output:

```text
local
```

Lookup:

```text
L → "local" ✅
```

Local na ho:

```text
L ❌
E → "enclosing" ✅
```

Dono na ho:

```text
L ❌
E ❌
G → "global" ✅
```

Finally:

```text
B → built-in
```

---

# 🔍 09. Name Resolution

Python jab kisi name ko evaluate karta hai:

```python
print(x)
```

Toh appropriate namespaces mein search karta hai.

Mental model:

```text
🔎 Find x
  ↓
⚙️ Local?
  ↓ no
🔗 Enclosing?
  ↓ no
🌍 Global?
  ↓ no
🐍 Built-in?
  ↓ no
🚨 NameError
```

---

# 🏷️ 10. Name Binding

Assignment usually name binding create/rebind karta hai.

```python
x = 10
```

Now:

```text
x → 10
```

Rebinding:

```python
x = 20
```

Now:

```text
x → 20
```

Scope decides **which namespace** receives the binding.

---

# 🌑 11. Shadowing

Inner scope mein same name outer name ko hide kar sakta hai.

```python
x = "global"


def show():
    x = "local"
    print(x)


show()
print(x)
```

Output:

```text
local
global
```

Mental model:

```text
🌍 x → "global"

⚙️ show()
   └── x → "local"

Inner x shadows outer x.
```

---

# 🧩 12. Nested Functions

```python
def outer():
    message = "Hello"

    def inner():
        print(message)

    inner()


outer()
```

`inner()` enclosing scope se `message` access kar raha hai.

---

# 🔗 13. `global`

Function ke andar assignment normally local binding create karta hai.

Example:

```python
count = 0


def increment():
    count = count + 1
```

❌ Error, because `count` is treated as local due to assignment, but the local value hasn't been initialized.

Use:

```python
count = 0


def increment():
    global count
    count += 1
```

Now function module-level `count` ko rebind karta hai.

---

# 🧠 14. Why `global` Changes Scope

```python
count = 0


def increment():
    global count
    count += 1
```

Mental model:

```text
Without global:
increment()
   ↓
⚙️ local count

With global:
increment()
   ↓
🌍 global count
```

---

# 🔗 15. `nonlocal`

`nonlocal` enclosing function scope ke existing binding ko rebind karta hai.

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    print(count)


outer()
```

Output:

```text
1
```

---

# 🧩 16. `global` vs `nonlocal`

| Keyword | Target |
|---|---|
| `global` | 🌍 Module/global scope |
| `nonlocal` | 🔗 Nearest enclosing function scope |

Diagram:

```text
🌍 Global
   │
   └── ⚙️ outer()
         │
         └── ⚙️ inner()
```

`inner()`:

```text
global   → 🌍 global namespace
nonlocal → 🔗 outer() namespace
```

---

# 🧠 17. Closures

Closure tab banta hai jab nested function enclosing scope ke values ko retain/use karta hai.

```python
def make_multiplier(factor):

    def multiply(value):
        return value * factor

    return multiply
```

Use:

```python
double = make_multiplier(2)

print(double(10))
```

Mental model:

```text
make_multiplier(2)
       ↓
factor = 2
       ↓
┌───────────────────┐
│ multiply closure  │
│ remembers factor  │
└───────────────────┘
       ↓
double(10)
       ↓
20
```

---

# 🧠 18. Closure Inspection

Function ke closure-related information:

```python
def outer():
    value = 10

    def inner():
        return value

    return inner


fn = outer()

print(fn.__closure__)
```

Cells inspect karna:

```python
for cell in fn.__closure__ or ():
    print(cell.cell_contents)
```

> 💡 Closures aur cells ko advanced Python object model ke saath later deeper study kiya ja sakta hai.

---

# 🏛️ 19. Class Scope

Class body ek namespace mein execute hoti hai.

```python
class User:
    role = "member"

    def show(self):
        print(self.role)
```

Class namespace contains:

```text
role
show
__module__
__dict__
...
```

Important:

```text
🏛️ Class scope
≠
⚙️ Method local scope
```

---

# 🎭 20. Method Scope

```python
class User:
    role = "member"

    def show(self):
        message = "Hello"
        print(message)
```

Inside `show()`:

```text
⚙️ message → local to method call
```

Class attribute:

```text
🏛️ User.role
```

Access through instance:

```text
👤 self.role
```

---

# 🔄 21. Comprehension Scope

Modern Python list comprehensions have their own implicit scope for the iteration variable.

```python
numbers = [number * 2 for number in range(3)]

print(numbers)
```

The comprehension's `number` does not normally leak into the surrounding scope.

Contrast with a normal `for` loop:

```python
for number in range(3):
    pass

print(number)
```

Here `number` remains bound in the surrounding scope of the loop.

### 🧠 Important

```text
📋 Comprehension
→ own implicit scope for its iteration variable

🔄 Normal for loop
→ loop target remains in surrounding scope
```

---

# 🔄 22. `for` Loop Variable Scope

Example:

```python
for item in ["A", "B", "C"]:
    pass

print(item)
```

Output:

```text
C
```

The loop does not create a new lexical scope merely because it is a loop.

---

# 🚨 23. Exception Variable Scope

Example:

```python
try:
    1 / 0
except ZeroDivisionError as error:
    print(error)
```

The exception target has special cleanup behavior after the `except` block; it should not be treated like an ordinary persistent loop variable.

For robust code, use it where needed inside the handler and don't rely on it remaining available afterward.

---

# 🧠 24. `UnboundLocalError`

Classic scope trap:

```python
count = 10


def test():
    print(count)
    count = 20
```

❌ `UnboundLocalError`

Why?

Python sees:

```python
count = 20
```

inside function and therefore treats `count` as local for the whole function body.

Then:

```text
print(count)
     ↓
local count?
     ↓
not initialized yet
     ↓
💥 UnboundLocalError
```

---

# ✅ 25. Fixing `UnboundLocalError`

### Option 1 — Use parameter

```python
def test(count):
    print(count)
    count = 20
```

### Option 2 — Use global intentionally

```python
count = 10


def test():
    global count

    print(count)
    count = 20
```

### Option 3 — Better design

Often pass data into functions and return updated values rather than depending on global mutable state.

---

# 🚨 26. `NameError`

Name lookup fail ho:

```python
print(username)
```

If no matching binding exists:

```text
L ❌
E ❌
G ❌
B ❌
↓
🚨 NameError
```

---

# 🗑️ 27. `del` and Scope

`del` binding remove kar sakta hai.

```python
x = 100

print(x)

del x
```

After deletion:

```python
print(x)
```

➡️ `NameError`

Inside function:

```python
def test():
    value = 10
    del value
```

The local binding is removed.

---

# 🔎 28. `locals()`

`locals()` current local namespace ka mapping-like view provide karta hai.

Example:

```python
def inspect_locals():
    name = "Kaushik"
    age = 25

    print(locals())


inspect_locals()
```

Possible result:

```text
{
    'name': 'Kaushik',
    'age': 25
}
```

> 💡 `locals()` ka returned mapping modify karna function locals ko reliably change karne ka supported mechanism nahi hai.

---

# 🌍 29. `globals()`

`globals()` current module ke global namespace ka dictionary return karta hai.

```python
app_name = "DuoDive"

print(globals()["app_name"])
```

Can inspect:

```python
print(globals().keys())
```

Use carefully; direct namespace mutation can reduce readability.

---

# 🐍 30. Built-in Namespace

Built-in names:

```python
print
len
sum
min
max
type
id
str
int
list
dict
set
```

Agar tum built-in name shadow kar do:

```python
len = 100
```

Then:

```python
len([1, 2, 3])
```

❌ Error because `len` now resolves to your global integer.

Restore by avoiding the shadowing name; restarting the module/session is often simplest.

---

# 🌑 31. Built-in Shadowing

Bad:

```python
list = [1, 2, 3]
str = "Hello"
id = 100
```

Now:

```python
list("abc")
```

may fail because `list` no longer refers to the built-in type in that scope.

### ✅ Better

```python
items = [1, 2, 3]
text = "Hello"
object_id = 100
```

---

# 🧬 32. Scope vs Lifetime

Important distinction:

```text
🌳 Scope
→ Where a name can be resolved

⏳ Lifetime
→ How long an object/resource exists
```

They are not the same thing.

Example closure:

```python
def outer():
    x = 10

    def inner():
        return x

    return inner
```

`outer()` call finishes, but the value needed by `inner()` can remain alive through the closure.

Mental model:

```text
Scope ended
      ≠
Object necessarily immediately gone
```

---

# 🧠 33. Scope vs Namespace vs Object

Three concepts separate rakho:

```text
🌳 Scope
→ Name lookup visibility

🗃️ Namespace
→ Name → object mapping

📦 Object
→ Actual runtime entity/value
```

Example:

```python
x = [1, 2, 3]
```

```text
🌳 scope
   ↓
🗃️ namespace
   ↓
🏷️ x ─────► 📦 list object
```

---

# 🧩 34. Function Scope Example

```python
x = "global"


def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()


outer()

print(x)
```

Output:

```text
local
global
```

Because:

```text
inner local x
   ↓
shadows enclosing x

outer enclosing x
   ↓
shadows global x inside outer

global x
   ↓
unchanged
```

---

# 🧪 35. LEGB Trace

Code:

```python
name = "GLOBAL"


def outer():
    name = "ENCLOSING"

    def inner():
        print(name)

    inner()


outer()
```

Trace:

```text
inner asks for name
       ↓
L → not found
       ↓
E → "ENCLOSING" ✅
       ↓
print
```

Global `"GLOBAL"` is not reached.

---

# 🧪 36. `nonlocal` Trace

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner
```

Trace:

```text
outer()
 ↓
count = 0

return inner
 ↓
closure captures count

inner()
 ↓
nonlocal count
 ↓
count = 1
 ↓
return 1
```

---

# 🧪 37. Scope Prediction Challenge

### Challenge 1

```python
x = 10

def test():
    x = 20
    print(x)

test()
print(x)
```

### Challenge 2

```python
x = "global"

def outer():
    x = "outer"

    def inner():
        print(x)

    inner()

outer()
```

### Challenge 3

```python
count = 0

def increment():
    global count
    count += 1

increment()

print(count)
```

### Challenge 4

```python
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20

    inner()
    return x

print(outer())
```

### Challenge 5

```python
numbers = [x * 2 for x in range(3)]

print(numbers)

try:
    print(x)
except NameError:
    print("❌ x is not available here")
```

---

# 🧪 38. Complete Scope Practice

```python
global_value = "🌍 GLOBAL"


def outer():
    enclosing_value = "🔗 ENCLOSING"

    def inner():
        local_value = "⚙️ LOCAL"

        print(local_value)
        print(enclosing_value)
        print(global_value)
        print(len("Python"))

    inner()


outer()
```

Lookup:

```text
local_value
     ↓
L ✅

enclosing_value
     ↓
L ❌
E ✅

global_value
     ↓
L ❌
E ❌
G ✅

len
     ↓
L ❌
E ❌
G ❌
B ✅
```

---

# 🏗️ 39. Production Scope Design

Prefer:

```python
def calculate_total(
    price,
    tax_rate,
):
    tax = price * tax_rate
    return price + tax
```

Over unnecessary global state:

```python
price = 100
tax_rate = 0.18
total = 0


def calculate():
    global total
    total = price + (price * tax_rate)
```

Why?

```text
✅ Explicit inputs
✅ Easier testing
✅ Fewer hidden dependencies
✅ Easier reasoning
```

---

# 🧠 40. Scope Design Rules

```text
🏷️ Keep names close to where they are used.

📥 Prefer function parameters over hidden globals.

📤 Return results rather than mutating global state.

🔗 Use closures when captured state is intentional.

🌍 Use global sparingly.

🔗 Use nonlocal only when closure state genuinely needs rebinding.

⚠️ Avoid shadowing important built-ins.

📖 Keep nesting understandable.
```

---

# 🧩 41. Scope Categories — One View

```text
                         🌳 SCOPE
                            │
              ┌─────────────┼─────────────┐
              ▼             ▼             ▼
           ⚙️ Local      🔗 Enclosing    🌍 Global
              │             │             │
          function        outer fn      module
              │             │             │
              └─────────────┼─────────────┘
                            ▼
                       🐍 Built-in
```

Lookup:

```text
L → E → G → B
```

---

# 🔥 42. LEGB Master Diagram

```text
                    🔎 NAME LOOKUP
                          │
                          ▼
                    ⚙️ LOCAL (L)
                          │
                     not found?
                          ▼
                 🔗 ENCLOSING (E)
                          │
                     not found?
                          ▼
                    🌍 GLOBAL (G)
                          │
                     not found?
                          ▼
                   🐍 BUILTIN (B)
                          │
                     not found?
                          ▼
                    🚨 NameError
```

---

# 🎯 43. Scope Checklist

```text
☐ Explain scope
☐ Explain namespace
☐ Understand local scope
☐ Understand enclosing scope
☐ Understand global scope
☐ Understand built-in scope
☐ Explain LEGB
☐ Understand name resolution
☐ Understand name binding
☐ Understand rebinding
☐ Understand shadowing
☐ Use global
☐ Use nonlocal
☐ Understand nested functions
☐ Understand closures
☐ Understand class scope
☐ Understand method scope
☐ Understand comprehension scope
☐ Understand for-loop variable behavior
☐ Understand exception variable behavior
☐ Understand del
☐ Understand UnboundLocalError
☐ Understand NameError
☐ Use locals()
☐ Use globals()
☐ Understand built-in shadowing
☐ Distinguish scope vs lifetime
☐ Distinguish scope vs namespace
☐ Trace LEGB manually
☐ Design functions with explicit dependencies
```

---

# 🏆 44. Mastery Standard

Tumhe ye code instantly trace karna aana chahiye:

```python
x = "GLOBAL"


def outer():
    x = "ENCLOSING"

    def inner():
        x = "LOCAL"
        print(x)

    inner()


outer()
print(x)
```

Result:

```text
LOCAL
GLOBAL
```

And this:

```python
def outer():
    x = 10

    def inner():
        nonlocal x
        x += 5
        return x

    return inner


fn = outer()

print(fn())
print(fn())
```

Result:

```text
15
20
```

Because the closure retains the enclosing state.

---

# 🔥 Golden Rules

```text
1️⃣ 🌳 Scope = where a name can be resolved.

2️⃣ 🗃️ Namespace = mapping of names to objects.

3️⃣ 🧠 Python name lookup follows LEGB:
   Local → Enclosing → Global → Built-in.

4️⃣ 🏷️ Assignment determines where a binding is created/rebound based on scope rules.

5️⃣ 🌑 Inner names can shadow outer names.

6️⃣ `global` → module/global binding.

7️⃣ `nonlocal` → nearest enclosing function binding.

8️⃣ 🧠 Function assignment usually makes that name local unless declared global/nonlocal.

9️⃣ 🚨 Reading such a local name before it gets a value can raise UnboundLocalError.

🔟 🌍 Missing name in LEGB → NameError.

1️⃣1️⃣ 🧩 Comprehension iteration variables have their own implicit scope.

1️⃣2️⃣ 🔄 A normal for-loop does not create a new lexical scope.

1️⃣3️⃣ 🏛️ Class body scope and method local scope are different.

1️⃣4️⃣ 🧠 Closure can preserve access to enclosing state.

1️⃣5️⃣ 🏗️ Prefer explicit inputs/outputs over unnecessary global state.
```

---

# 🚀 Next

➡️ **12_📚_Collections**

<div align="center">

### 🐍 Python Language Learning

**Scope → Collections → Comprehensions → Iteration → Exceptions**

🔥 **Master LEGB, and Python name-resolution becomes predictable.**

</div>
