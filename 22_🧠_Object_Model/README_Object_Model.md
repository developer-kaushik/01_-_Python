# 🧠 Python Object Model

> 🎯 **Goal:** Python ke object model ko deeply samajhna — **everything is an object, identity, type, value, references, names, namespaces, mutability, object lifecycle, attribute lookup, inheritance, MRO, descriptors, slots, metaclasses, garbage collection aur Python runtime architecture**.

---

# 🗺️ Object Model Learning Map

| # | 🧠 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🌍 Everything Is an Object | Python ka core model |
| 02 | 📦 Object | Runtime entity |
| 03 | 🆔 Identity | Object uniqueness |
| 04 | 🧬 Type | Object ka type |
| 05 | 💎 Value | Object data/state |
| 06 | 🔗 Name vs Object | Binding model |
| 07 | 🏷️ Variable Name | References |
| 08 | 🗃️ Namespace | Name → object mapping |
| 09 | `id()` | Identity inspection |
| 10 | `type()` | Type inspection |
| 11 | `is` | Identity comparison |
| 12 | `==` | Equality |
| 13 | 🔗 Aliasing | Multiple names, one object |
| 14 | 📋 Assignment | Binding, not copying |
| 15 | 🧬 Mutability | Mutable vs immutable |
| 16 | 📋 Immutable Objects | `int`, `str`, `tuple` |
| 17 | 🧩 Mutable Objects | `list`, `dict`, `set` |
| 18 | 🧠 Reference Semantics | Object references |
| 19 | 📦 Containers Hold References | Nested objects |
| 20 | 🏗️ Object Creation | `__new__` |
| 21 | ⚙️ Initialization | `__init__` |
| 22 | 🗑️ Object Lifetime | Reachability |
| 23 | ♻️ Garbage Collection | Memory reclamation |
| 24 | 🔢 Reference Counting | CPython detail |
| 25 | 🔄 Cyclic References | Reference cycles |
| 26 | 🧹 `gc` Module | GC inspection/control |
| 27 | 🧩 Class | Class object |
| 28 | 👤 Instance | Instance object |
| 29 | 🏛️ Class as Object | Classes are instances of metaclasses |
| 30 | 🧬 `type` | Default metaclass |
| 31 | 🧭 MRO | Method resolution |
| 32 | 🔍 Attribute Lookup | Object attribute resolution |
| 33 | 📚 Instance Namespace | `__dict__` |
| 34 | 🏛️ Class Namespace | Class attributes |
| 35 | 🔗 Inheritance | Reusing behavior |
| 36 | 🧬 Override | Attribute/method replacement |
| 37 | 🪄 Descriptors | Attribute protocol |
| 38 | `__get__` | Descriptor read |
| 39 | `__set__` | Descriptor write |
| 40 | `__delete__` | Descriptor delete |
| 41 | `__set_name__` | Descriptor class setup |
| 42 | 🏷️ Data Descriptors | Lookup precedence |
| 43 | 🧩 Non-Data Descriptors | Method binding |
| 44 | 📞 Bound Methods | `self` binding |
| 45 | `function` as Descriptor | Method creation |
| 46 | `property` | Descriptor example |
| 47 | 📦 `__slots__` | Instance layout |
| 48 | `__class__` | Runtime class |
| 49 | `__dict__` | Namespace mapping |
| 50 | 🔎 `__getattribute__` | Attribute interception |
| 51 | 🛠️ `__getattr__` | Missing attribute hook |
| 52 | 📝 `__setattr__` | Assignment interception |
| 53 | 🗑️ `__delattr__` | Deletion interception |
| 54 | 🏗️ Class Creation | Class body execution |
| 55 | `__prepare__` | Metaclass namespace |
| 56 | `__new__` of Metaclass | Class creation |
| 57 | `__init__` of Metaclass | Class initialization |
| 58 | 🧬 Metaclass | Class factory |
| 59 | `__init_subclass__` | Subclass hook |
| 60 | `__class_getitem__` | Generic syntax |
| 61 | 🏷️ `isinstance()` | Type relationship |
| 62 | 🏷️ `issubclass()` | Inheritance relationship |
| 63 | 🧪 `__instancecheck__` | Custom instance checks |
| 64 | 🧪 `__subclasscheck__` | Custom subclass checks |
| 65 | 🧠 Protocols | Behavior-oriented model |
| 66 | 🔄 Iteration Protocol | Iterable/iterator objects |
| 67 | 🔗 Context Protocol | `with` |
| 68 | ⚡ Async Protocols | Async objects |
| 69 | 🧮 Numeric Protocol | Operators |
| 70 | 📦 Container Protocol | Subscription/membership |
| 71 | 🔢 Hashing | Hash-based collections |
| 72 | 🧠 Equality/Hash Contract | Dict/set correctness |
| 73 | ♻️ Interning | Implementation optimization |
| 74 | 🧠 Small Integer Caching | CPython detail |
| 75 | 🔤 String Interning | Identity caveats |
| 76 | 🧠 `None` Singleton | One `None` object |
| 77 | 🧱 `NotImplemented` | Protocol negotiation |
| 78 | 🧪 `Ellipsis` | Special singleton object |
| 79 | 💾 Memory Model | Conceptual runtime view |
| 80 | 🧠 Object Graph | References between objects |
| 81 | 🔍 Object Introspection | Runtime inspection |
| 82 | 🧰 `inspect` Module | Runtime metadata |
| 83 | 🧪 Weak References | Non-owning references |
| 84 | 📦 `weakref` | Cache/lifetime patterns |
| 85 | 🏗️ Production Design | Object architecture |
| 86 | ⚠️ Common Mistakes | Object-model bugs |
| 87 | 🧪 Prediction Practice | Trace references |
| 88 | 🏆 Object Model Mastery | Complete mental model |

---

# 🌍 01. Everything Is an Object

Python mein almost every runtime value object hai:

```python
number = 10
name = "Python"
items = [1, 2]
function = len
```

Conceptually:

```text
10        → 📦 object
"Python"  → 📦 object
[1, 2]    → 📦 object
len       → 📦 function object
```

Even classes themselves are objects.

---

# 📦 02. Object Kya Hai?

Object ek runtime entity hai jiske paas:

```text
🆔 Identity
🧬 Type
💎 Value/state
```

Mental model:

```text
            📦 OBJECT
          ┌────┼────┐
          ▼    ▼    ▼
         🆔   🧬   💎
      Identity Type Value
```

---

# 🆔 03. Identity

Identity uniquely distinguishes an object during its lifetime.

```python
x = []
print(id(x))
```

`id()` implementation-dependent identity representation deta hai.

CPython mein `id()` commonly memory address se correspond karta hai, but code ko is assumption par depend nahi karna chahiye.

---

# 🧬 04. Type

```python
x = 10

print(type(x))
```

Result:

```text
<class 'int'>
```

Type determines available behavior/protocols and class-level attributes.

---

# 💎 05. Value

```python
x = [1, 2, 3]
```

Conceptually:

```text
🆔 identity → specific list object
🧬 type     → list
💎 value    → [1, 2, 3]
```

---

# 🔗 06. Name vs Object

```python
x = [1, 2, 3]
```

Conceptual:

```text
name x
   │
   ▼
📦 list object
```

`x` namespace mein ek binding hai; object alag runtime entity hai.

---

# 🏷️ 07. Variable Name

```python
x = 10
```

Mental model:

```text
namespace
└── x ─────► 📦 int(10)
```

---

# 🗃️ 08. Namespace

Namespace roughly:

```text
🔑 name → 📦 object
```

Examples:

```text
🌍 Global/module namespace
🏠 Function local namespace
🏛️ Class namespace
```

---

# 🆔 09. `id()`

```python
x = []
y = x
z = []

print(id(x) == id(y))
print(id(x) == id(z))
```

Conceptually:

```text
x, y → same object
z    → different object
```

---

# 🧬 10. `type()`

```python
values = [10, "Python", [], {}]

for value in values:
    print(type(value).__name__)
```

---

# 🧠 11. `is`

Identity check:

```python
a = []
b = a
c = []

print(a is b)
print(a is c)
```

Use `is` primarily for identity checks such as:

```python
value is None
```

---

# ⚖️ 12. `==`

Equality:

```python
a = [1, 2]
b = [1, 2]

print(a == b)
print(a is b)
```

Concept:

```text
is
→ same object?

==
→ equal according to object semantics?
```

---

# 🔗 13. Aliasing

```python
a = [1, 2]
b = a
```

Mental model:

```text
a ─────┐
       ▼
     📋 same list
       ▲
b ─────┘
```

Mutation:

```python
b.append(3)
```

Changes the same list seen through `a`.

---

# 📋 14. Assignment

Assignment generally rebinds a name:

```python
a = [1, 2]
b = a
```

It does not automatically copy the list.

Separate copy:

```python
b = a.copy()
```

---

# 🧬 15. Mutability

Mutable:

```text
📋 list
📚 dict
🔢 set
```

Immutable examples:

```text
🔢 int
🔤 str
📦 tuple
🧊 frozenset
```

Mutability is a property of the object, not the name.

---

# 📋 16. Immutable Example

```python
x = 10

x = x + 1
```

Mental model:

```text
x ──► int(10)

x = x + 1

x ──► int(11)
```

The original integer is not modified in place.

---

# 🧩 17. Mutable Example

```python
items = [1, 2]

items.append(3)
```

Same list object, changed state.

---

# 🧠 18. Reference Semantics

```python
def add_item(items):
    items.append(3)


values = [1, 2]

add_item(values)
```

The function receives access to the same list object.

A useful description is **call-by-sharing**.

---

# 📦 19. Containers Hold References

```python
matrix = [
    [1, 2],
    [3, 4],
]
```

Mental model:

```text
matrix
  ↓
📋 outer list
 ├──► 📋 inner [1, 2]
 └──► 📋 inner [3, 4]
```

---

# 🏗️ 20. Object Creation — `__new__`

```python
class User:

    def __new__(cls, name):
        instance = super().__new__(cls)
        return instance
```

Flow:

```text
User(...)
  ↓
__new__()
  ↓
📦 instance
```

---

# ⚙️ 21. Initialization — `__init__`

```python
class User:

    def __init__(self, name):
        self.name = name
```

Flow:

```text
__new__
  ↓
instance
  ↓
__init__
  ↓
initialized object
```

---

# 🗑️ 22. Object Lifetime

Object generally remains alive while it is reachable.

```text
references
   ↓
📦 object
   ↓
reachable
```

When it becomes unreachable, it becomes eligible for reclamation.

Exact timing depends on Python implementation.

---

# ♻️ 23. Garbage Collection

CPython commonly uses:

```text
🔢 Reference counting
+
♻️ Cyclic garbage collector
```

Other Python implementations can use different memory-management strategies.

---

# 🔢 24. Reference Counting — CPython Detail

Conceptual:

```text
a ──┐
b ──┼──► 📦 object
c ──┘
```

CPython maintains reference counts and can often deallocate objects immediately when their reference count reaches zero.

This is a CPython implementation detail.

---

# 🔄 25. Cyclic References

```python
a = []
b = []

a.append(b)
b.append(a)
```

Graph:

```text
a ──► 📋
       │
       ▼
       b 📋
       │
       └────► a
```

Reference counting alone cannot handle unreachable cycles; cyclic GC can detect/reclaim them in CPython.

---

# 🧹 26. `gc` Module

```python
import gc

print(gc.isenabled())
print(gc.get_count())
```

Useful for:

```text
🔬 Experiments
🧪 Debugging
🧠 Understanding cycles
```

---

# 🧩 27. Class

```python
class User:
    pass
```

A class is itself an object.

It also provides the structure/behavior used to create instances.

---

# 👤 28. Instance

```python
user = User()
```

Mental model:

```text
🏛️ User class
      ↓
👤 user instance
```

---

# 🏛️ 29. Class as Object

```python
class User:
    pass

print(type(User))
```

Usually:

```text
<class 'type'>
```

So the class object is itself an instance of a metaclass.

---

# 🧬 30. `type`

For ordinary classes:

```python
type(User)
```

is usually:

```text
type
```

Interesting:

```python
type(type)
```

is also:

```text
type
```

This is one part of Python's self-referential object model.

---

# 🧭 31. MRO

```python
class A:
    pass


class B(A):
    pass
```

Inspect:

```python
print(B.__mro__)
```

Typical:

```text
B
↓
A
↓
object
```

Multiple inheritance uses a C3-based MRO.

---

# 🔍 32. Attribute Lookup

For:

```python
obj.attr
```

a simplified learning model:

```text
obj.attr
   ↓
🔍 class/MRO descriptor lookup
   ↓
🏷️ data descriptor?
   ↓
📚 instance namespace?
   ↓
🧩 non-data descriptor/class attr?
   ↓
🛠️ __getattr__ fallback
```

Descriptors can change precedence, so it is not simply `obj.__dict__["attr"]`.

---

# 📚 33. Instance Namespace

```python
class User:

    def __init__(self):
        self.name = "Kaushik"
        self.age = 25


user = User()

print(user.__dict__)
```

Possible:

```text
{
    "name": "Kaushik",
    "age": 25
}
```

---

# 🏛️ 34. Class Namespace

```python
class User:
    role = "developer"
```

Then:

```python
print(User.__dict__)
```

`User.__dict__` is exposed as a read-only mapping proxy.

---

# 🔗 35. Inheritance

```python
class Animal:

    def speak(self):
        return "sound"


class Dog(Animal):
    pass
```

Then:

```python
dog = Dog()
print(dog.speak())
```

Lookup travels through MRO.

---

# 🧬 36. Override

```python
class Dog(Animal):

    def speak(self):
        return "woof"
```

Now:

```text
Dog.speak
   ↓
wins before Animal.speak
```

---

# 🪄 37. Descriptors

Descriptor object attribute access customize kar sakta hai.

Core hooks:

```text
__get__
__set__
__delete__
__set_name__
```

---

# 🔎 38. `__get__`

```python
class Descriptor:

    def __get__(
        self,
        instance,
        owner,
    ):
        return "📦 value"
```

---

# 📝 39. `__set__`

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

# 🗑️ 40. `__delete__`

```python
class Descriptor:

    def __delete__(
        self,
        instance,
    ):
        ...
```

---

# 🏷️ 41. `__set_name__`

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name
```

Python class creation ke time descriptor ko assigned attribute name provide kar sakta hai.

---

# 🏷️ 42. Data Descriptors

A descriptor implementing `__set__` or `__delete__` is a data descriptor.

Simplified precedence:

```text
data descriptor
      ↓
instance __dict__
      ↓
non-data descriptor / class attribute
```

This is why `property` can strongly control access.

---

# 🧩 43. Non-Data Descriptors

Descriptor with only `__get__` is generally non-data.

Functions defined on classes are a major example.

---

# 📞 44. Bound Methods

```python
class User:

    def greet(self):
        return "Hello"


user = User()

method = user.greet
```

Conceptually:

```text
function
+
instance
↓
bound method
```

Then:

```python
method()
```

uses `user` as `self`.

---

# 🧩 45. Function as Descriptor

Class function:

```text
User.greet
   ↓
function descriptor
   ↓
user.greet
   ↓
bound method
```

This is why:

```python
user.greet()
```

automatically supplies `self`.

---

# 🪄 46. `property`

```python
class User:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name
```

`property` is a descriptor.

---

# 📦 47. `__slots__`

```python
class Point:

    __slots__ = (
        "x",
        "y",
    )
```

Can provide:

```text
💾 Lower per-instance memory overhead in suitable cases
🛡️ Restricted instance attributes
```

Trade-offs depend on inheritance and object requirements.

---

# 🧠 48. `__class__`

```python
user.__class__
```

Usually same class object as:

```python
type(user)
```

---

# 🗃️ 49. `__dict__`

```python
user.__dict__
```

shows a normal instance's namespace.

Slot-only instances may not have a normal instance `__dict__`.

---

# 🔎 50. `__getattribute__`

```python
class Traced:

    def __getattribute__(
        self,
        name,
    ):
        print(f"🔎 {name}")

        return object.__getattribute__(
            self,
            name,
        )
```

This hook is very powerful and recursion-prone.

---

# 🛠️ 51. `__getattr__`

Runs when normal attribute lookup fails:

```python
class Config:

    def __getattr__(self, name):
        return f"Missing: {name}"
```

---

# 📝 52. `__setattr__`

```python
class User:

    def __setattr__(
        self,
        name,
        value,
    ):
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

# 🗑️ 53. `__delattr__`

```python
class User:

    def __delattr__(self, name):
        object.__delattr__(
            self,
            name,
        )
```

---

# 🏗️ 54. Class Creation

Conceptually:

```text
class User(Base):
    ...
       ↓
🏗️ Choose metaclass
       ↓
🧰 prepare namespace
       ↓
⚙️ execute class body
       ↓
🏷️ descriptor setup
       ↓
🏛️ construct class object
       ↓
🔗 bind User
```

Exact construction includes additional hooks and details.

---

# 🧰 55. `__prepare__`

Metaclass can customize class-body namespace:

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

---

# 🏗️ 56. Metaclass `__new__`

Metaclass creates class objects:

```python
class Meta(type):

    def __new__(
        mcls,
        name,
        bases,
        namespace,
    ):
        return super().__new__(
            mcls,
            name,
            bases,
            namespace,
        )
```

---

# ⚙️ 57. Metaclass `__init__`

```python
class Meta(type):

    def __init__(
        cls,
        name,
        bases,
        namespace,
    ):
        super().__init__(
            name,
            bases,
            namespace,
        )
```

---

# 🧬 58. Metaclass

Metaclass = class whose instances are classes.

```text
👤 user
  is instance of
      ↓
🏛️ User
  is instance of
      ↓
🧬 type
```

For ordinary classes:

```python
isinstance(User, type)
```

is true.

---

# 🏗️ 59. `__init_subclass__`

```python
class PluginBase:

    def __init_subclass__(
        cls,
        **kwargs,
    ):
        super().__init_subclass__(
            **kwargs
        )

        print(
            f"🧩 Subclass: {cls.__name__}"
        )
```

Useful when subclass registration/setup doesn't require a full metaclass.

---

# 🏷️ 60. `__class_getitem__`

```python
class Box:

    @classmethod
    def __class_getitem__(
        cls,
        item,
    ):
        return (
            f"Box[{item.__name__}]"
        )
```

Then:

```python
Box[int]
```

---

# 🏷️ 61. `isinstance()`

```python
class User:
    pass


user = User()

print(
    isinstance(user, User)
)
```

Can involve:

```text
🧬 type relationship
🧭 inheritance/MRO
🧩 ABC machinery
```

---

# 🏷️ 62. `issubclass()`

```python
class Animal:
    pass


class Dog(Animal):
    pass


print(
    issubclass(Dog, Animal)
)
```

---

# 🧪 63. `__instancecheck__`

Advanced metaclass customization:

```python
class Meta(type):

    def __instancecheck__(
        cls,
        instance,
    ):
        return getattr(
            instance,
            "special",
            False,
        )
```

---

# 🧪 64. `__subclasscheck__`

Similarly:

```python
class Meta(type):

    def __subclasscheck__(
        cls,
        subclass,
    ):
        return getattr(
            subclass,
            "special_class",
            False,
        )
```

---

# 🧠 65. Protocols

Python object model behavior-oriented hai.

Examples:

```text
🔄 Iterable
📦 Mapping
🧩 Sequence
🔗 Context manager
🧮 Number-like
⚡ Async iterable
```

Object protocol implement karta hai to language syntax uske saath naturally integrate ho sakta hai.

---

# 🔄 66. Iteration Protocol

Iterable:

```python
__iter__()
```

Iterator:

```python
__iter__()
__next__()
```

Used by:

```python
for value in obj:
    ...
```

---

# 🔗 67. Context Protocol

```text
__enter__
__exit__
```

Used by:

```python
with obj:
    ...
```

---

# ⚡ 68. Async Protocols

```text
__aenter__
__aexit__
__aiter__
__anext__
__await__
```

Used by:

```python
async with ...
async for ...
await ...
```

---

# 🧮 69. Numeric Protocol

Examples:

```text
__add__
__sub__
__mul__
__truediv__
__pow__
__neg__
```

Therefore:

```python
a + b
```

object numeric protocol use kar sakta hai.

---

# 📦 70. Container Protocol

Examples:

```text
__len__
__getitem__
__setitem__
__delitem__
__contains__
```

Thus:

```python
len(obj)
obj[0]
x in obj
```

---

# 🔢 71. Hashing

Hashable object:

```python
hash(obj)
```

can participate as:

```text
🔢 set member
📚 dict key
```

when equality/hash contract is correctly implemented.

---

# 🧠 72. Equality / Hash Contract

For hashable objects:

```python
a == b
```

must imply:

```python
hash(a) == hash(b)
```

while they are used as hash keys/members.

Also hash-relevant state should not change while stored in a set/dict.

---

# ♻️ 73. Interning

Implementations may intern/cache immutable objects.

Important:

```text
⚠️ identity optimization ≠ value equality
```

---

# 🧠 74. Small Integer Caching

CPython caches some integers as an optimization.

Therefore identity tests on equal small integers can sometimes appear true.

Never use that as a semantic rule.

Use:

```python
a == b
```

for value equality.

---

# 🔤 75. String Interning

Some strings may be interned.

So:

```python
a = "Python"
b = "Python"
```

may satisfy:

```python
a is b
```

but this should never be your normal string comparison strategy.

---

# 🧠 76. `None` Singleton

`None` is a singleton.

Correct:

```python
if value is None:
    ...
```

---

# 🧱 77. `NotImplemented`

Unsupported binary operand combination:

```python
def __add__(self, other):

    if not isinstance(other, Vector):
        return NotImplemented

    ...
```

Means:

```text
🧠 "This implementation does not handle this operand."
```

Python can then try other protocol paths or raise an appropriate error.

---

# 🧪 78. `Ellipsis`

```python
...
```

is the singleton:

```python
Ellipsis
```

Seen in:

```text
🔬 Type-related code
📚 Scientific indexing
🧪 Placeholder patterns
```

---

# 💾 79. Memory Model

Useful conceptual model:

```text
🗃️ Namespace
   ↓
🔑 Name
   ↓
🔗 Reference
   ↓
📦 Object
```

Avoid thinking of variables as mutable "boxes" containing values.

---

# 🧠 80. Object Graph

Real program:

```text
🌍 Module
 │
 ├──► 🏛️ Class
 │     ├──► ⚙️ Function
 │     └──► 🪄 Descriptor
 │
 ├──► 👤 Instance
 │     ├──► 📋 List
 │     └──► 📚 Dict
 │
 └──► 🧩 Service
```

Everything connects through references.

---

# 🔍 81. Introspection

Useful:

```python
type(obj)
id(obj)
dir(obj)
vars(obj)
obj.__dict__
obj.__class__
```

Example:

```python
print(type(user))
print(id(user))
print(user.__class__)
```

---

# 🧰 82. `inspect`

```python
import inspect

print(
    inspect.signature(
        some_function
    )
)
```

Useful for:

```text
🔎 Runtime metadata
🧪 Debugging
🛠️ Framework/tooling
```

---

# 🧪 83. Weak References

Weak references do not keep the target object alive.

```python
import weakref
```

Useful for:

```text
🗃️ caches
📚 registries
🧠 lifecycle-sensitive structures
```

---

# 📦 84. `weakref`

Concept:

```text
Strong reference
→ contributes to reachability

Weak reference
→ observes without owning lifetime
```

Useful for caches that should not prevent collection.

---

# 🏗️ 85. Production Object Design

Value object:

```python
class Money:

    def __init__(
        self,
        amount,
        currency,
    ):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return (
            f"Money("
            f"{self.amount!r}, "
            f"{self.currency!r}"
            f")"
        )

    def __eq__(self, other):
        if not isinstance(
            other,
            Money,
        ):
            return NotImplemented

        return (
            self.amount == other.amount
            and self.currency == other.currency
        )
```

Core semantics:

```text
🧬 Type
💎 Value
⚖️ Equality
📝 Representation
```

---

# 🏗️ 86. Production Object Architecture

```text
                         🌍 APPLICATION
                                │
              ┌─────────────────┼─────────────────┐
              ▼                 ▼                 ▼
           📦 Objects        🏛️ Classes        🧩 Protocols
              │                 │                 │
              ▼                 ▼                 ▼
          State/refs          Behavior          Integration
              │                 │                 │
              └─────────────────┼─────────────────┘
                                ▼
                           🧠 Object Graph
                                │
                  ┌─────────────┼─────────────┐
                  ▼             ▼             ▼
               🗃️ Namespace   🔍 Lookup    ♻️ Lifetime
                                │
                          🪄 Descriptors
                                │
                           🧬 Inheritance
                                │
                              🧭 MRO
                                │
                            🧬 Metaclass
```

---

# ⚠️ 87. Common Object-Model Mistakes

## ❌ Assignment = copy

```python
b = a
```

Usually another binding, not a copy.

---

## ❌ `is` for normal equality

Bad:

```python
username is "Kaushik"
```

Use:

```python
username == "Kaushik"
```

---

## ❌ Assuming `id()` is always a memory address

Implementation-dependent.

---

## ❌ Ignoring mutability

```python
data = []
alias = data
alias.append(1)
```

Both names see the changed list.

---

## ❌ Breaking hash/equality rules

Can corrupt logical behavior of sets/dicts.

---

## ❌ Recursive `__getattribute__`

Prefer `object.__getattribute__` when bypassing custom lookup.

---

## ❌ Overusing metaclasses

Often simpler tools exist:

```text
decorators
class decorators
__init_subclass__
descriptors
composition
```

---

# 🧪 88. Prediction Practice

### Challenge 1

```python
a = []
b = a
c = []

print(a is b)
print(a is c)
print(a == c)
```

### Challenge 2

```python
a = 10
b = a

a += 1

print(a)
print(b)
```

### Challenge 3

```python
class User:
    role = "developer"


user = User()

user.role = "admin"

print(user.role)
print(User.role)
```

### Challenge 4

```python
class Demo:

    def __getattribute__(
        self,
        name,
    ):
        print(name)
        return object.__getattribute__(
            self,
            name,
        )

    value = 10


demo = Demo()

print(demo.value)
```

### Challenge 5

```python
class Demo:

    def __getattr__(self, name):
        return "fallback"


demo = Demo()

print(demo.value)
```

### Challenge 6

```python
class A:
    def hello(self):
        return "A"


class B(A):
    def hello(self):
        return "B"


b = B()

print(b.hello())
print(B.__mro__)
```

---

# 🧪 89. Complete Object Model Practice

```python
class User:

    role = "developer"

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return (
            f"User("
            f"name={self.name!r}"
            f")"
        )

    def __eq__(self, other):
        if not isinstance(other, User):
            return NotImplemented

        return self.name == other.name


a = User("Kaushik")
b = User("Kaushik")
c = a

print("🆔 IDENTITY")
print(a is b)
print(a is c)

print("\n⚖️ EQUALITY")
print(a == b)

print("\n🧬 TYPE")
print(type(a))

print("\n📚 INSTANCE NAMESPACE")
print(a.__dict__)

print("\n🏛️ CLASS NAMESPACE")
print(
    "role" in User.__dict__
)

print("\n🏷️ CLASS")
print(a.__class__)

print("\n🧭 MRO")
print(User.__mro__)

print("\n🔍 DUNDER SAMPLE")
print(
    [
        name
        for name in dir(a)
        if name.startswith("__")
    ][:12]
)
```

---

# 🧪 90. Descriptor Practice

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name

    def __get__(
        self,
        instance,
        owner=None,
    ):
        if instance is None:
            return self

        return instance.__dict__.get(
            self.name
        )

    def __set__(
        self,
        instance,
        value,
    ):
        instance.__dict__[self.name] = value


class User:

    name = Field()
    age = Field()


user = User()

user.name = "Kaushik"
user.age = 25

print(user.name)
print(user.age)
```

Mental model:

```text
user.name
   ↓
Field.__get__

user.name = ...
   ↓
Field.__set__
```

---

# 🧬 91. Class Creation Mental Model

```text
class User(Base):
    ...
       ↓
🧬 Metaclass selection
       ↓
🧰 __prepare__
       ↓
⚙️ class body
       ↓
🏷️ descriptor setup
       ↓
🧩 class construction
       ↓
🏗️ __init_subclass__ hooks
       ↓
🏛️ Class object
```

This is a teaching model; exact class-construction order contains additional details.

---

# 🧠 92. Instance Creation Mental Model

```text
User("Kaushik")
      │
      ▼
🧬 metaclass __call__
      │
      ▼
🏗️ User.__new__
      │
      ▼
📦 instance
      │
      ▼
⚙️ User.__init__
      │
      ▼
👤 initialized instance
```

One of the most important advanced object-model flows.

---

# 🔎 93. Attribute Lookup Mental Model

Simplified:

```text
obj.attr
   │
   ▼
Class/MRO lookup
   │
   ├── data descriptor?
   │       ↓ yes
   │    __get__()
   │
   ├── instance __dict__?
   │       ↓ yes
   │    value
   │
   ├── non-data descriptor?
   │       ↓ yes
   │    __get__()
   │
   ├── class attribute?
   │       ↓ yes
   │    value
   │
   └── __getattr__()
           ↓
        fallback
```

---

# 🧠 94. Complete Object Model

```text
                         🧠 PYTHON OBJECT MODEL
                                  │
        ┌─────────────────────────┼──────────────────────────┐
        ▼                         ▼                          ▼
     📦 OBJECT                  🏛️ CLASS                  🧬 TYPE
        │                         │                          │
     🆔 id                     namespace                  metaclass
     🧬 type                  descriptors                 __new__
     💎 value                 inheritance                 __init__
        │                         │                          │
        └──────────────┬──────────┴──────────────┬───────────┘
                       ▼                         ▼
                  🔗 REFERENCES              🔍 LOOKUP
                       │                         │
                  🗃️ Namespaces              MRO
                       │                    descriptors
                       ▼                   instance dict
                 🧠 OBJECT GRAPH
                       │
                     ♻️ LIFETIME
                       │
              refcount / garbage collection
                       │
                       ▼
                  🧩 PROTOCOLS
                       │
          ┌────────────┼─────────────┬──────────────┐
          ▼            ▼             ▼              ▼
       🧮 Numeric   📦 Container  🔄 Iteration   🔗 Context
                                                     │
                                                   ⚡ Async
```

---

# 🎯 95. Object Model Checklist

```text
☐ Everything is an object
☐ Identity
☐ Type
☐ Value/state
☐ Name vs object
☐ Namespace
☐ id()
☐ type()
☐ is
☐ ==
☐ Aliasing
☐ Assignment vs copying
☐ Mutability
☐ Immutable objects
☐ Mutable objects
☐ Reference semantics
☐ Containers hold references
☐ __new__
☐ __init__
☐ Object lifetime
☐ Garbage collection
☐ CPython reference counting
☐ Reference cycles
☐ gc
☐ Class objects
☐ Instances
☐ Classes as objects
☐ type
☐ MRO
☐ Attribute lookup
☐ Instance __dict__
☐ Class namespace
☐ Inheritance
☐ Override
☐ Descriptors
☐ __get__
☐ __set__
☐ __delete__
☐ __set_name__
☐ Data descriptors
☐ Non-data descriptors
☐ Bound methods
☐ Function descriptors
☐ property
☐ __slots__
☐ __class__
☐ __dict__
☐ __getattribute__
☐ __getattr__
☐ __setattr__
☐ __delattr__
☐ Class creation
☐ __prepare__
☐ Metaclass __new__
☐ Metaclass __init__
☐ Metaclass
☐ __init_subclass__
☐ __class_getitem__
☐ isinstance
☐ issubclass
☐ __instancecheck__
☐ __subclasscheck__
☐ Protocols
☐ Iteration
☐ Context protocol
☐ Async protocol
☐ Numeric protocol
☐ Container protocol
☐ Hashing
☐ Equality/hash contract
☐ Interning
☐ None singleton
☐ NotImplemented
☐ Ellipsis
☐ Memory model
☐ Object graph
☐ Introspection
☐ inspect
☐ Weak references
☐ weakref
☐ Production object design
☐ Prediction practice
```

---

# 🏆 96. Mastery Standard

Tumhe ye flow crystal clear hona chahiye:

```python
class User:

    role = "developer"

    def __init__(self, name):
        self.name = name


user = User("Kaushik")
```

### 🏛️ Class creation

```text
class User
   ↓
🏗️ metaclass machinery
   ↓
🏛️ User class object
```

### 👤 Instance creation

```text
User("Kaushik")
   ↓
🧬 type.__call__
   ↓
🏗️ User.__new__
   ↓
📦 instance
   ↓
⚙️ User.__init__
   ↓
👤 user
```

### 🔍 Attribute access

```text
user.name
   ↓
🔍 descriptor/class/instance lookup
   ↓
📚 user.__dict__
   ↓
"name" → "Kaushik"
```

### 🏛️ Class attribute

```text
user.role
   ↓
🔍 instance → class/MRO lookup
   ↓
🏛️ User namespace
   ↓
"role" → "developer"
```

### 🧩 Protocol

```python
len(user)
```

→ `__len__` if supported.

```python
str(user)
```

→ `__str__`.

```python
user[0]
```

→ `__getitem__`.

```python
user()
```

→ `__call__`.

```python
with user:
    ...
```

→ `__enter__` / `__exit__`.

---

# 🔥 Golden Rules

```text
1️⃣ 🌍 Python runtime values are objects.

2️⃣ 📦 Object = identity + type + value/state.

3️⃣ 🔗 Names refer/bind to objects; assignment normally does not copy.

4️⃣ 🆔 `is` checks identity; `==` checks equality semantics.

5️⃣ 🧬 Mutability belongs to objects, not names.

6️⃣ 📋 Containers hold references to other objects.

7️⃣ 🏗️ __new__ participates in object creation.

8️⃣ ⚙️ __init__ initializes an existing instance.

9️⃣ ♻️ Object lifetime depends on reachability and runtime implementation.

🔟 🧠 CPython uses reference counting plus cyclic GC, but this isn't a universal Python language guarantee.

1️⃣1️⃣ 🏛️ Classes are objects too.

1️⃣2️⃣ 🧬 Ordinary classes are generally instances of `type`.

1️⃣3️⃣ 🧭 MRO controls inheritance-based lookup.

1️⃣4️⃣ 🔍 Attribute lookup follows descriptor + instance + class/MRO rules.

1️⃣5️⃣ 🪄 Descriptors are foundational to the object model.

1️⃣6️⃣ 📞 Functions defined on classes participate in descriptor binding.

1️⃣7️⃣ 📦 `__slots__` changes instance attribute layout.

1️⃣8️⃣ 🧬 Metaclasses control class creation.

1️⃣9️⃣ 🏗️ `__init_subclass__` can customize subclass creation without a metaclass.

2️⃣0️⃣ 🧠 Python syntax integrates with object protocols.

2️⃣1️⃣ 🧱 `NotImplemented` signals unsupported operand handling; it differs from `NotImplementedError`.

2️⃣2️⃣ 🧠 Don't rely on interning/identity optimizations.

2️⃣3️⃣ 🔢 Hash/equality contracts are essential for dict/set correctness.

2️⃣4️⃣ 🧪 Weak references are non-owning references.

2️⃣5️⃣ 🏗️ Use the simplest protocol/tool that matches your semantic need.

2️⃣6️⃣ 🔥 Object Model = Identity + Type + Value + References + Namespace + Lookup + Protocols + Lifetime.
```

---

# 🚀 Next

➡️ **23_🔬_Metaprogramming**

<div align="center">

### 🐍 Python Language Learning

**Object Model → Metaprogramming → Descriptors → Type Hints → Dataclasses**

🔥 **Once the object model is clear, Python's “magic” becomes understandable protocol behavior.**

</div>
