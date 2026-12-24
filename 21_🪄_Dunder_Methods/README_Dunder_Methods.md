# 🪄 Python Dunder Methods

> 🎯 **Goal:** Python ke **dunder (double-underscore) methods** ko deeply master karna — `__init__`, `__new__`, `__repr__`, `__str__`, comparisons, arithmetic, containers, iteration, context managers, attribute access, hashing, calling, async protocols aur production-level special method design.

---

# 🗺️ Dunder Methods Learning Map

| # | 🪄 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Dunder kya hai | Double-underscore special methods |
| 02 | 🐍 Python Data Model | Object protocol |
| 03 | `__new__` | Object creation |
| 04 | `__init__` | Object initialization |
| 05 | `__del__` | Finalization caveats |
| 06 | `__repr__` | Developer representation |
| 07 | `__str__` | User-facing string |
| 08 | `__format__` | Format protocol |
| 09 | `__bytes__` | Bytes conversion |
| 10 | `__bool__` | Truth-value testing |
| 11 | `__len__` | Size protocol |
| 12 | `__hash__` | Hash protocol |
| 13 | `__eq__` | Equality |
| 14 | `__ne__` | Inequality |
| 15 | `__lt__` | Less-than |
| 16 | `__le__` | Less-or-equal |
| 17 | `__gt__` | Greater-than |
| 18 | `__ge__` | Greater-or-equal |
| 19 | `__add__` | Addition |
| 20 | `__sub__` | Subtraction |
| 21 | `__mul__` | Multiplication |
| 22 | `__truediv__` | True division |
| 23 | `__floordiv__` | Floor division |
| 24 | `__mod__` | Modulo |
| 25 | `__pow__` | Power |
| 26 | `__neg__` | Unary minus |
| 27 | `__pos__` | Unary plus |
| 28 | `__abs__` | `abs()` |
| 29 | `__invert__` | `~` operator |
| 30 | `__radd__` etc. | Reflected operations |
| 31 | `__iadd__` etc. | In-place operators |
| 32 | `__getitem__` | Indexing |
| 33 | `__setitem__` | Item assignment |
| 34 | `__delitem__` | Item deletion |
| 35 | `__contains__` | `in` operator |
| 36 | `__iter__` | Iteration |
| 37 | `__next__` | Iterator protocol |
| 38 | `__reversed__` | Reverse iteration |
| 39 | `__missing__` | Dict subclass hook |
| 40 | `__call__` | Callable objects |
| 41 | `__enter__` | Context entry |
| 42 | `__exit__` | Context exit |
| 43 | `__aenter__` | Async context entry |
| 44 | `__aexit__` | Async context exit |
| 45 | `__getattr__` | Missing attribute hook |
| 46 | `__getattribute__` | Attribute access hook |
| 47 | `__setattr__` | Attribute assignment hook |
| 48 | `__delattr__` | Attribute deletion hook |
| 49 | `__dir__` | `dir()` customization |
| 50 | `__slots__` | Attribute layout |
| 51 | `__class__` | Runtime class reference |
| 52 | `__dict__` | Instance/class namespace |
| 53 | `__class_getitem__` | Class subscription |
| 54 | `__instancecheck__` | `isinstance()` customization |
| 55 | `__subclasscheck__` | `issubclass()` customization |
| 56 | `__mro__` | Method resolution |
| 57 | `__init_subclass__` | Subclass hook |
| 58 | `__set_name__` | Descriptor initialization |
| 59 | `__get__` | Descriptor protocol |
| 60 | `__set__` | Descriptor assignment |
| 61 | `__delete__` | Descriptor deletion |
| 62 | `__prepare__` | Metaclass namespace creation |
| 63 | `__enter__/__exit__` | Resource protocols |
| 64 | `__aiter__/__anext__` | Async iteration |
| 65 | `__await__` | Awaitable protocol |
| 66 | `__aenter__/__aexit__` | Async resource lifecycle |
| 67 | ⚠️ `__del__` pitfalls | GC/finalization |
| 68 | 🧠 `NotImplemented` | Binary operation protocol |
| 69 | 🔗 Protocol dispatch | How Python finds dunders |
| 70 | 🏗️ Production Design | Correct special methods |
| 71 | 🧪 Prediction Practice | Trace operator behavior |
| 72 | 🏆 Dunder Mastery | Complete mental model |

---

# 🧠 01. Dunder Kya Hai?

**Dunder** = **double underscore**.

Examples:

```python
__init__
__repr__
__str__
__len__
__eq__
__add__
```

These methods Python ke **data model protocols** ka part hote hain.

Mental model:

```text
🐍 Python Syntax
      ↓
🪄 Special Method
      ↓
📦 Object Protocol
      ↓
⚙️ Runtime Behavior
```

---

# 🐍 02. Python Data Model

Python objects language syntax ke saath protocols ke through integrate hote hain.

Example:

```python
len(obj)
```

Conceptually associated with:

```python
obj.__len__()
```

Similarly:

```python
obj + other
```

uses the relevant numeric protocol such as `__add__`.

> 💡 Exact dispatch can involve reflected methods, subclass precedence and `NotImplemented`, so a dunder is a protocol hook rather than always a literal one-to-one function call.

---

# 🏗️ 03. `__new__`

`__new__` object create karta hai.

```python
class User:

    def __new__(cls, name):
        print("🏗️ Creating object")
        return super().__new__(cls)

    def __init__(self, name):
        print("⚙️ Initializing object")
        self.name = name
```

Flow:

```text
Class(...)
  ↓
__new__()
  ↓
📦 object
  ↓
__init__()
  ↓
✅ initialized object
```

---

# ⚙️ 04. `__init__`

Object initialize karta hai.

```python
class User:

    def __init__(self, name):
        self.name = name
```

Important:

```text
__new__ → creation
__init__ → initialization
```

`__init__` object return nahi karta; normally it returns `None`.

---

# ⚠️ 05. `__del__`

Finalization hook:

```python
class Resource:

    def __del__(self):
        print("🧹 Finalizer called")
```

But:

```text
⚠️ Don't use __del__ as your primary resource-management mechanism.
```

Reasons:

```text
🌀 cyclic references
🧹 interpreter shutdown behavior
⏱️ timing not guaranteed
🧵 complicated lifecycle
```

For deterministic cleanup prefer:

```text
🔗 context managers
```

---

# 👀 06. `__repr__`

Developer-oriented representation:

```python
class User:

    def __repr__(self):
        return "User(name='Kaushik')"
```

Used by:

```python
repr(user)
```

and often interactive/debugging displays.

### 🔥 Goal

```text
🧪 Debugging
📝 Logging
🔎 Inspection
```

---

# 🖨️ 07. `__str__`

User-facing string:

```python
class User:

    def __str__(self):
        return "👤 Kaushik"
```

```python
print(user)
```

Generally:

```text
str(obj) → __str__
```

---

# 🔗 08. `__repr__` vs `__str__`

| Method | Purpose |
|---|---|
| `__repr__` | 🔎 Developer/debug representation |
| `__str__` | 🖨️ User-facing representation |

Fallback:

```text
str(obj)
 ↓
__str__ if defined
 ↓
otherwise often __repr__
```

---

# 🎨 09. `__format__`

Custom formatting:

```python
class Money:

    def __init__(self, amount):
        self.amount = amount

    def __format__(self, spec):
        return format(
            self.amount,
            spec,
        )
```

Usage:

```python
money = Money(1234.56)

print(f"{money:.2f}")
```

---

# 💾 10. `__bytes__`

`bytes(obj)` behavior customize:

```python
class Packet:

    def __bytes__(self):
        return b"PACKET"
```

```python
bytes(Packet())
```

---

# ✅ 11. `__bool__`

Truthiness:

```python
class Account:

    def __init__(self, active):
        self.active = active

    def __bool__(self):
        return self.active
```

Now:

```python
account = Account(True)

if account:
    print("🟢 Active")
```

---

# 📏 12. `__len__`

```python
class Team:

    def __init__(self, members):
        self.members = members

    def __len__(self):
        return len(self.members)
```

Then:

```python
len(team)
```

---

# 🔢 13. `__hash__`

Hash protocol:

```python
class User:

    def __init__(self, user_id):
        self.user_id = user_id

    def __hash__(self):
        return hash(self.user_id)
```

Used by:

```text
🔢 set
📚 dict keys
```

### ⚠️ Equality contract

If:

```python
a == b
```

then hashable objects used in sets/dicts must have matching hashes:

```python
hash(a) == hash(b)
```

Also their hash must remain stable while stored in those hash-based collections.

---

# ⚖️ 14. `__eq__`

Equality:

```python
class Point:

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented

        return (
            self.x == other.x
            and self.y == other.y
        )
```

Use:

```python
p1 == p2
```

---

# 🚫 15. `__ne__`

Not equal:

```python
def __ne__(self, other):
    return not self == other
```

For modern classes, explicit `__ne__` is often unnecessary because Python can derive inequality from equality in common cases.

---

# 📊 16. Rich Comparison Methods

```text
__lt__ → <
__le__ → <=
__eq__ → ==
__ne__ → !=
__gt__ → >
__ge__ → >=
```

Example:

```python
class Score:

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value < other.value
```

---

# ➕ 17. `__add__`

```python
class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            self.x + other.x,
            self.y + other.y,
        )
```

Now:

```python
a + b
```

---

# ➖ 18. Arithmetic Dunders

Common:

```text
__add__       +
__sub__       -
__mul__       *
__truediv__   /
__floordiv__  //
__mod__       %
__pow__       **
```

---

# ➕➖ 19. Unary Operators

```text
__neg__     -obj
__pos__     +obj
__abs__     abs(obj)
__invert__  ~obj
```

Example:

```python
class Number:

    def __init__(self, value):
        self.value = value

    def __neg__(self):
        return Number(
            -self.value
        )

    def __abs__(self):
        return abs(self.value)
```

---

# 🔁 20. Reflected Arithmetic

If left operand can't handle operation, Python may try reflected method on right operand.

```text
__add__
__radd__

__sub__
__rsub__

__mul__
__rmul__
```

Example:

```python
class Money:

    def __radd__(self, other):
        return other + self.amount
```

Important:

```python
5 + money
```

may invoke reflected protocol.

---

# 🧩 21. `NotImplemented`

Binary operations ke liye important:

```python
def __add__(self, other):
    if not isinstance(other, Vector):
        return NotImplemented

    ...
```

`NotImplemented` means:

```text
🧠 "I don't know how to handle this operand."
```

Then Python may try another implementation/protocol path.

Don't confuse:

```text
NotImplemented
≠
NotImplementedError
```

---

# 🔄 22. In-Place Operators

```text
__iadd__      +=
__isub__      -=
__imul__      *=
__itruediv__  /=
```

Example:

```python
class Counter:

    def __iadd__(self, value):
        self.value += value
        return self
```

Then:

```python
counter += 1
```

---

# 📦 23. `__getitem__`

Indexing/subscription:

```python
class UserList:

    def __init__(self, users):
        self.users = users

    def __getitem__(self, index):
        return self.users[index]
```

Now:

```python
users[0]
```

works.

---

# 📝 24. `__setitem__`

```python
class Config:

    def __init__(self):
        self.data = {}

    def __setitem__(self, key, value):
        self.data[key] = value
```

Then:

```python
config["debug"] = True
```

---

# 🗑️ 25. `__delitem__`

```python
def __delitem__(self, key):
    del self.data[key]
```

Now:

```python
del config["debug"]
```

---

# 🔎 26. `__contains__`

Membership:

```python
class PermissionSet:

    def __init__(self, permissions):
        self.permissions = set(
            permissions
        )

    def __contains__(self, permission):
        return permission in self.permissions
```

Then:

```python
"read" in permissions
```

---

# 🔄 27. `__iter__`

Iterable protocol:

```python
class Numbers:

    def __init__(self):
        self.values = [1, 2, 3]

    def __iter__(self):
        return iter(self.values)
```

Then:

```python
for value in Numbers():
    print(value)
```

---

# 🌀 28. `__next__`

Iterator protocol:

```python
class Counter:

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

---

# 🔄 29. `__reversed__`

Customize:

```python
reversed(obj)
```

Example:

```python
class Numbers:

    def __reversed__(self):
        return iter(
            [3, 2, 1]
        )
```

---

# 🔑 30. `__missing__`

Dictionary subclass hook:

```python
class DefaultDict(dict):

    def __missing__(self, key):
        return "Guest"
```

Then:

```python
data = DefaultDict()

print(data["name"])
```

Important:

```text
__missing__
→ specifically associated with dict subclass lookup for missing keys
```

---

# 📞 31. `__call__`

Object ko function ki tarah callable banana:

```python
class Multiplier:

    def __init__(self, factor):
        self.factor = factor

    def __call__(self, value):
        return value * self.factor
```

Use:

```python
double = Multiplier(2)

print(double(10))
```

Mental model:

```text
📦 Object
   +
📞 __call__
   =
⚙️ Callable Object
```

---

# 🔗 32. `__enter__`

Context manager:

```python
class Resource:

    def __enter__(self):
        print("🔓 Acquire")
        return self
```

---

# 🧹 33. `__exit__`

```python
class Resource:

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🧹 Release")
        return False
```

Usage:

```python
with Resource():
    print("⚙️ Work")
```

---

# ⚡ 34. Async `__aenter__`

```python
class AsyncResource:

    async def __aenter__(self):
        print("🔓 Async acquire")
        return self
```

---

# ⚡ 35. Async `__aexit__`

```python
async def __aexit__(
    self,
    exc_type,
    exc_value,
    traceback,
):
    print("🧹 Async release")
    return False
```

Use:

```python
async with AsyncResource():
    ...
```

---

# 🧠 36. `__getattr__`

Only missing attributes ke liye call hota hai.

```python
class Config:

    def __getattr__(self, name):
        return f"⚙️ Missing: {name}"
```

Example:

```python
config.timeout
```

---

# 🔬 37. `__getattribute__`

Almost every attribute access intercept kar sakta hai.

```python
class Traced:

    def __getattribute__(self, name):
        print(
            f"🔎 Accessing {name}"
        )

        return object.__getattribute__(
            self,
            name,
        )
```

### ⚠️ Infinite Recursion

Inside:

```python
self.name
```

can trigger `__getattribute__` again.

Usually use:

```python
object.__getattribute__(
    self,
    name,
)
```

---

# 📝 38. `__setattr__`

Attribute assignment intercept:

```python
class User:

    def __setattr__(self, name, value):
        print(
            f"🏷️ {name} = {value}"
        )

        object.__setattr__(
            self,
            name,
            value,
        )
```

---

# 🗑️ 39. `__delattr__`

Attribute deletion:

```python
class User:

    def __delattr__(self, name):
        print(
            f"🗑️ Deleting {name}"
        )

        object.__delattr__(
            self,
            name,
        )
```

---

# 🔍 40. `__dir__`

Customize `dir(obj)`:

```python
class API:

    def __dir__(self):
        return [
            "get",
            "post",
            "delete",
        ]
```

Useful for carefully-designed dynamic APIs, but don't hide useful information accidentally.

---

# 📦 41. `__slots__`

`__slots__` controls which attributes instances can have and can remove the per-instance `__dict__` in common layouts.

```python
class Point:

    __slots__ = (
        "x",
        "y",
    )

    def __init__(self, x, y):
        self.x = x
        self.y = y
```

Benefits can include:

```text
💾 Lower per-instance memory overhead
🛡️ Restrict arbitrary new attributes
```

Trade-offs:

```text
⚠️ Inheritance interactions
⚠️ Weak-reference considerations
⚠️ Less flexible dynamic attributes
```

---

# 🧬 42. `__class__`

Instance ka runtime class:

```python
user.__class__
```

Equivalent conceptual:

```python
type(user)
```

---

# 🗃️ 43. `__dict__`

Object namespace:

```python
class User:

    def __init__(self):
        self.name = "Kaushik"


user = User()

print(user.__dict__)
```

Possible:

```text
{"name": "Kaushik"}
```

Objects using `__slots__` may not have a normal instance `__dict__`.

---

# 🏷️ 44. `__class_getitem__`

Class subscription:

```python
class Box:
    @classmethod
    def __class_getitem__(cls, item):
        return f"Box[{item}]"
```

Then:

```python
Box[int]
```

This protocol is important for generic/type-oriented syntax.

---

# 🧪 45. `__instancecheck__`

Metaclass customization can affect:

```python
isinstance(obj, SomeClass)
```

Example concept:

```python
class Meta(type):

    def __instancecheck__(
        cls,
        instance,
    ):
        return True
```

> 💡 This is metaclass-level advanced behavior, not normal class-level code.

---

# 🧪 46. `__subclasscheck__`

Similarly:

```python
issubclass(A, B)
```

can involve metaclass customization through:

```python
__subclasscheck__
```

Used in advanced virtual-subclass/ABC designs.

---

# 🧭 47. `__mro__`

Class method-resolution-order:

```python
class A:
    pass


class B(A):
    pass


print(B.__mro__)
```

Mental model:

```text
B
 ↓
A
 ↓
object
```

This connects directly to:

```text
🧭 MRO
super()
multiple inheritance
```

---

# 🏗️ 48. `__init_subclass__`

Subclass creation hook:

```python
class Base:

    def __init_subclass__(
        cls,
        **kwargs,
    ):
        super().__init_subclass__(
            **kwargs
        )

        print(
            f"🧩 Registered subclass: "
            f"{cls.__name__}"
        )
```

Then:

```python
class Child(Base):
    pass
```

---

# 🏷️ 49. `__set_name__`

Descriptor ko owner/class attribute ka name automatically receive karne ka hook:

```python
class Descriptor:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name
```

Used during class creation.

---

# 🔗 50. `__get__`

Descriptor protocol:

```python
class Descriptor:

    def __get__(
        self,
        instance,
        owner,
    ):
        ...
```

Used when descriptor-backed attribute is accessed.

---

# 📝 51. `__set__`

Data descriptor assignment:

```python
class Descriptor:

    def __set__(
        self,
        instance,
        value,
    ):
        ...
```

---

# 🗑️ 52. `__delete__`

Descriptor deletion:

```python
class Descriptor:

    def __delete__(
        self,
        instance,
    ):
        ...
```

Together:

```text
__get__
__set__
__delete__
```

form key descriptor hooks.

---

# 🏗️ 53. `__prepare__`

Metaclass hook that can provide the namespace used to execute a class body:

```python
class Meta(type):

    @classmethod
    def __prepare__(
        mcls,
        name,
        bases,
        **kwargs,
    ):
        return {}
```

Advanced metaprogramming.

---

# 🔄 54. `__aiter__`

Async iteration:

```python
class AsyncNumbers:

    def __aiter__(self):
        return self
```

Modern async iterator protocol uses:

```text
__aiter__
__anext__
```

---

# 🔄 55. `__anext__`

```python
class AsyncCounter:

    def __init__(self, limit):
        self.current = 0
        self.limit = limit

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.current >= self.limit:
            raise StopAsyncIteration

        self.current += 1

        return self.current
```

Usage:

```python
async for value in AsyncCounter(3):
    print(value)
```

---

# ⏳ 56. `__await__`

Object ko `await`-able banana:

```python
class Awaitable:

    def __await__(self):
        ...
```

Advanced async protocol.

Mental model:

```text
await obj
   ↓
__await__()
   ↓
iterator/coroutine protocol
```

---

# 🧠 57. Dunder Dispatch

Suppose:

```python
a + b
```

High-level:

```text
a + b
 ↓
🧠 numeric protocol dispatch
 ↓
__add__
 ↓
maybe reflected path __radd__
 ↓
📤 result
```

For:

```python
len(a)
```

```text
len(a)
 ↓
__len__
 ↓
📏 integer
```

For:

```python
a[0]
```

```text
a[0]
 ↓
__getitem__
 ↓
📦 result
```

---

# 🧠 58. Don't Call Dunders Directly Everywhere

Prefer:

```python
len(obj)
```

instead of:

```python
obj.__len__()
```

Prefer:

```python
str(obj)
```

instead of:

```python
obj.__str__()
```

Prefer:

```python
obj + other
```

instead of:

```python
obj.__add__(other)
```

Why?

```text
✅ Uses Python's protocol dispatch
✅ Handles reflected operations
✅ More idiomatic
✅ Better abstraction
```

Direct calls can still be useful for introspection/testing when intentional.

---

# 🧠 59. Dunder vs Normal Method

Normal:

```python
user.login()
```

Explicit application API.

Dunder:

```python
len(user)
```

Language-integrated behavior.

Mental model:

```text
🧩 Normal method
→ application API

🪄 Dunder
→ Python language protocol
```

---

# 🧠 60. Dunder Categories

```text
🏗️ Creation
   __new__
   __init__

👀 Representation
   __repr__
   __str__
   __format__

🧮 Numeric
   __add__
   __sub__
   __mul__
   ...

📊 Comparison
   __eq__
   __lt__
   ...

📦 Container
   __getitem__
   __setitem__
   __contains__

🔄 Iteration
   __iter__
   __next__

📞 Callable
   __call__

🔗 Context
   __enter__
   __exit__

⚡ Async
   __aenter__
   __aexit__
   __aiter__
   __anext__
   __await__

🔬 Attribute
   __getattr__
   __getattribute__
   __setattr__
   __delattr__

🧩 Class/Meta
   __init_subclass__
   __class_getitem__
   __prepare__

🏷️ Descriptor
   __get__
   __set__
   __delete__
   __set_name__
```

---

# 🧪 61. Prediction Practice

### Challenge 1

```python
class Number:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(
            self.value + other.value
        )


a = Number(10)
b = Number(20)

print((a + b).value)
```

---

### Challenge 2

```python
class Box:

    def __len__(self):
        return 5


box = Box()

print(len(box))
```

---

### Challenge 3

```python
class CallableObject:

    def __call__(self, value):
        return value * 2


fn = CallableObject()

print(fn(10))
```

---

### Challenge 4

```python
class Context:

    def __enter__(self):
        print("A")
        return self

    def __exit__(
        self,
        *args,
    ):
        print("B")


with Context():
    print("C")
```

---

### Challenge 5

```python
class Demo:

    def __repr__(self):
        return "REPR"

    def __str__(self):
        return "STR"


obj = Demo()

print(obj)
print(repr(obj))
```

---

# 🧪 62. Complete Dunder Practice

```python
class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return (
            f"Vector(x={self.x}, y={self.y})"
        )

    def __str__(self):
        return (
            f"🧭 ({self.x}, {self.y})"
        )

    def __add__(self, other):

        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            self.x + other.x,
            self.y + other.y,
        )

    def __eq__(self, other):

        if not isinstance(other, Vector):
            return NotImplemented

        return (
            self.x == other.x
            and self.y == other.y
        )

    def __len__(self):
        return 2

    def __getitem__(self, index):
        return (
            self.x,
            self.y,
        )[index]

    def __iter__(self):
        return iter(
            (
                self.x,
                self.y,
            )
        )

    def __call__(self):
        return (
            self.x,
            self.y,
        )


a = Vector(10, 20)
b = Vector(5, 15)

print(a)
print(repr(a))
print(a + b)
print(a == b)
print(len(a))
print(a[0])

for value in a:
    print(value)

print(a())
```

---

# 🏗️ 63. Production Design Example

```python
class Money:

    __slots__ = (
        "amount",
        "currency",
    )

    def __init__(
        self,
        amount: float,
        currency: str,
    ):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return (
            f"Money("
            f"amount={self.amount!r}, "
            f"currency={self.currency!r}"
            f")"
        )

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return (
            self.amount == other.amount
            and self.currency == other.currency
        )

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError(
                "Currency mismatch"
            )

        return Money(
            self.amount + other.amount,
            self.currency,
        )
```

Design:

```text
✅ Clear representation
✅ Equality semantics
✅ Type compatibility
✅ `NotImplemented`
✅ Domain validation
✅ Controlled attributes
```

---

# ⚠️ 64. Common Dunder Mistakes

## ❌ Wrong `__init__` return

```python
def __init__(self):
    return self
```

❌ `__init__` must return `None`.

---

## ❌ Returning `False` from comparison instead of `NotImplemented`

Bad for unsupported operand type:

```python
def __eq__(self, other):
    return False
```

Often better:

```python
if not isinstance(other, MyType):
    return NotImplemented
```

when the other type isn't supported.

---

## ❌ Broken `__hash__`

If equality changes but hash semantics don't match:

```text
🚨 set/dict bugs
```

Hash/equality contract must be preserved.

---

## ❌ Recursive `__getattribute__`

Bad:

```python
def __getattribute__(self, name):
    return self.__dict__[name]
```

Can recurse.

Use:

```python
object.__getattribute__(
    self,
    "__dict__",
)
```

when necessary.

---

## ❌ Using `__del__` for critical cleanup

Prefer:

```text
with
context manager
explicit close
```

---

## ❌ Overengineering every class

Don't implement:

```text
50 dunders
```

just because you can.

Implement protocols that make the object naturally integrate with Python.

---

# 🏗️ 65. When to Implement a Dunder?

Ask:

```text
❓ Should my object behave like a...
```

```text
📦 container?
→ __getitem__, __contains__, __len__

🔄 iterable?
→ __iter__

🌀 iterator?
→ __iter__, __next__

📞 callable?
→ __call__

🧮 numeric object?
→ arithmetic dunders

📊 comparable value?
→ comparison dunders

🔗 managed resource?
→ __enter__, __exit__

⚡ async resource?
→ __aenter__, __aexit__

📝 meaningful representation?
→ __repr__, __str__
```

---

# 🧠 66. Dunder Protocol Philosophy

Good:

```python
len(user_collection)
```

Natural Python behavior:

```text
📚 Collection
   ↓
len()
   ↓
__len__()
```

Bad:

```python
user_collection.get_length_value_for_python()
```

when the object is semantically a collection.

### 🔥 Rule

> Dunder methods should make objects behave naturally according to the semantics of the object.

---

# 🧠 67. Object Protocol Architecture

```text
                       📦 PYTHON OBJECT
                              │
      ┌───────────────────────┼────────────────────────┐
      ▼                       ▼                        ▼
   📝 Representation       🧮 Operators             📚 Container
      │                       │                        │
 __repr__/str            __add__/eq/etc.       __getitem__/len
      │                       │                        │
      └───────────────────────┼────────────────────────┘
                              ▼
                         🔄 Protocols
                              │
           ┌──────────────────┼──────────────────┐
           ▼                  ▼                  ▼
        Iteration          Context             Async
        __iter__           __enter__            __aiter__
        __next__           __exit__             __aenter__
```

---

# 🧠 68. Special Method Lookup

One advanced point:

> Python often looks up special methods on the **type**, not by ordinary instance attribute lookup.

That's one reason:

```python
obj.__len__ = ...
```

doesn't necessarily change what:

```python
len(obj)
```

does.

Mental model:

```text
len(obj)
   ↓
🧠 special-method protocol
   ↓
type(obj).__len__
   ↓
result
```

This is also why implementing special methods on the class is the normal pattern.

---

# 🏆 69. Dunder Mastery Standard

Tumhe instantly explain karna chahiye:

```python
class User:

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return (
            f"User(name={self.name!r})"
        )

    def __str__(self):
        return f"👤 {self.name}"
```

Then:

```python
user = User("Kaushik")

print(user)
print(repr(user))
```

Flow:

```text
print(user)
   ↓
str(user)
   ↓
__str__

repr(user)
   ↓
__repr__
```

Also:

```python
len(obj)
```

→ `__len__`

```python
obj[i]
```

→ `__getitem__`

```python
x in obj
```

→ `__contains__` when implemented, otherwise Python may use iteration-related fallback behavior.

```python
for x in obj
```

→ iteration protocol

```python
obj()
```

→ `__call__`

```python
with obj
```

→ `__enter__` / `__exit__`

```python
async with obj
```

→ `__aenter__` / `__aexit__`

---

# 🎯 70. Dunder Checklist

```text
☐ Explain dunder methods
☐ Python Data Model
☐ __new__
☐ __init__
☐ __del__
☐ __repr__
☐ __str__
☐ __format__
☐ __bytes__
☐ __bool__
☐ __len__
☐ __hash__
☐ __eq__
☐ __ne__
☐ __lt__
☐ __le__
☐ __gt__
☐ __ge__
☐ __add__
☐ __sub__
☐ __mul__
☐ __truediv__
☐ __floordiv__
☐ __mod__
☐ __pow__
☐ __neg__
☐ __pos__
☐ __abs__
☐ __invert__
☐ reflected operations
☐ in-place operations
☐ __getitem__
☐ __setitem__
☐ __delitem__
☐ __contains__
☐ __iter__
☐ __next__
☐ __reversed__
☐ __missing__
☐ __call__
☐ __enter__
☐ __exit__
☐ __aenter__
☐ __aexit__
☐ __getattr__
☐ __getattribute__
☐ __setattr__
☐ __delattr__
☐ __dir__
☐ __slots__
☐ __dict__
☐ __class_getitem__
☐ __instancecheck__
☐ __subclasscheck__
☐ __mro__
☐ __init_subclass__
☐ __set_name__
☐ __get__
☐ __set__
☐ __delete__
☐ __prepare__
☐ __aiter__
☐ __anext__
☐ __await__
☐ NotImplemented
☐ Special method lookup
☐ Protocol dispatch
☐ Production design
☐ Prediction practice
```

---

# 🔥 Golden Rules

```text
1️⃣ 🪄 Dunder = Python special method implementing a language/data-model protocol.

2️⃣ 🏗️ __new__ creates the object; __init__ initializes it.

3️⃣ ⚠️ __del__ deterministic resource management ka replacement nahi hai.

4️⃣ 👀 __repr__ developer/debug representation ke liye.

5️⃣ 🖨️ __str__ user-facing representation ke liye.

6️⃣ 📏 __len__ → len(obj).

7️⃣ ✅ __bool__ → truth-value testing.

8️⃣ 🔢 __hash__ → hash-based collections; equality/hash contract preserve karo.

9️⃣ ⚖️ Comparison dunders should return NotImplemented for unsupported operand types when appropriate.

🔟 🧮 Arithmetic dunders objects ko natural operator behavior dete hain.

1️⃣1️⃣ 🔁 Reflected dunders (`__radd__`, etc.) mixed-type binary operations mein important hain.

1️⃣2️⃣ 🔄 In-place dunders (`__iadd__`, etc.) `+=` family customize karte hain.

1️⃣3️⃣ 📦 __getitem__ / __setitem__ / __delitem__ container syntax integrate karte hain.

1️⃣4️⃣ 🔄 __iter__ / __next__ iterator protocol implement karte hain.

1️⃣5️⃣ 📞 __call__ object ko callable banata hai.

1️⃣6️⃣ 🔗 __enter__ / __exit__ synchronous context protocol.

1️⃣7️⃣ ⚡ __aenter__ / __aexit__ asynchronous context protocol.

1️⃣8️⃣ 🔬 __getattribute__ powerful but recursion-prone hai.

1️⃣9️⃣ 🧩 Descriptors rely on __get__, __set__, __delete__, __set_name__.

2️⃣0️⃣ 🧠 Special-method lookup type-level protocol rules follow karta hai.

2️⃣1️⃣ 🧩 `NotImplemented` aur `NotImplementedError` different concepts hain.

2️⃣2️⃣ 🏗️ Har dunder implement mat karo; semantically useful protocol hi implement karo.

2️⃣3️⃣ 📖 Dunder ka goal magic create karna nahi, Python semantics ke saath natural integration hai.
```

---

# 🚀 Next

➡️ **22_🧠_Object_Model**

<div align="center">

### 🐍 Python Language Learning

**Dunder Methods → Object Model → Metaprogramming → Descriptors → Type Hints**

🔥 **Master the Data Model, and Python's syntax becomes a set of object protocols rather than magic.**

</div>
