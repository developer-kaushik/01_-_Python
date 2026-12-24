# 🧬 Python Descriptors

> 🎯 **Goal:** Python descriptors ko deeply master karna — **object attributes ke behavior ko control karne wala protocol**. Is chapter mein `__get__`, `__set__`, `__delete__`, `__set_name__`, data vs non-data descriptors, attribute lookup precedence, bound methods, `property`, `classmethod`, `staticmethod`, validation fields, lazy loading, caching, ORM-style fields, managed attributes aur production architecture cover karenge.

---

# 🗺️ Descriptors Learning Map

| # | 🧬 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Descriptor kya hai | Attribute protocol |
| 02 | 🔗 Descriptor Protocol | `__get__`, `__set__`, `__delete__` |
| 03 | `__get__` | Attribute read |
| 04 | `__set__` | Attribute assignment |
| 05 | `__delete__` | Attribute deletion |
| 06 | `__set_name__` | Automatic attribute name |
| 07 | 🧩 Descriptor Object | Descriptor instance |
| 08 | 🏛️ Class Namespace | Descriptor storage |
| 09 | 👤 Instance Access | `obj.attr` |
| 10 | 🏷️ Class Access | `Class.attr` |
| 11 | 🏷️ Data Descriptor | `__set__` / `__delete__` |
| 12 | 🧩 Non-Data Descriptor | Only `__get__` |
| 13 | 🧠 Lookup Precedence | Descriptor priority |
| 14 | 📚 Instance `__dict__` | Attribute storage |
| 15 | 🔗 Aliasing | Same descriptor |
| 16 | 📞 Function Descriptor | Bound methods |
| 17 | `__get__` Binding | `self` injection |
| 18 | 🪄 `property` | Built-in descriptor |
| 19 | `classmethod` | Descriptor behavior |
| 20 | `staticmethod` | Descriptor behavior |
| 21 | ✅ Validation Descriptor | Managed fields |
| 22 | 🔤 Type Validation | Runtime checks |
| 23 | 📏 Range Validation | Numeric constraints |
| 24 | 📝 String Validation | Required values |
| 25 | 💾 Private Storage | `_name` convention |
| 26 | 🧠 Generic Field Descriptor | Reusable field |
| 27 | 🏷️ `__set_name__` Storage | Automatic private name |
| 28 | 🗄️ ORM-Style Descriptor | Model fields |
| 29 | 🧾 Schema Metadata | Runtime metadata |
| 30 | 🧠 Lazy Property | Deferred computation |
| 31 | ⚡ Lazy Loading | Deferred resource |
| 32 | 💾 Cached Descriptor | Memoization |
| 33 | 🗃️ Per-Instance Cache | Weak references |
| 34 | 🧪 Read-Only Descriptor | Immutable view |
| 35 | 🔐 Write-Once Descriptor | Initialization-only |
| 36 | 🛡️ Controlled Mutation | Validation/invariants |
| 37 | 🧹 Deletion Semantics | Managed deletion |
| 38 | 🔄 Descriptor Reuse | Shared descriptor classes |
| 39 | 🧬 Inheritance | Descriptor + MRO |
| 40 | 🏛️ Override | Child class behavior |
| 41 | 🧩 Descriptor Factory | Generate fields |
| 42 | 🏭 Descriptor + Metaclass | Framework architecture |
| 43 | 🪄 Descriptor + Decorator | Composed behavior |
| 44 | 🧠 `__getattribute__` | Lookup connection |
| 45 | 🛠️ `__getattr__` | Fallback connection |
| 46 | ⚠️ Recursion Pitfalls | Safe internals |
| 47 | 🔍 Introspection | Inspect descriptors |
| 48 | 📦 `__dict__` | Descriptor visibility |
| 49 | 🧪 Testing Descriptors | Protocol tests |
| 50 | 📊 Performance | Descriptor overhead |
| 51 | ⚠️ Common Mistakes | Descriptor bugs |
| 52 | 🧪 Prediction Practice | Lookup tracing |
| 53 | 🏗️ Production Design | Real-world patterns |
| 54 | 🏆 Descriptor Mastery | Complete mental model |

---

# 🧠 01. Descriptor Kya Hai?

Descriptor ek object hai jo class attribute access ka behavior customize karta hai.

```python
class Descriptor:

    def __get__(
        self,
        instance,
        owner,
    ):
        ...

    def __set__(
        self,
        instance,
        value,
    ):
        ...

    def __delete__(
        self,
        instance,
    ):
        ...
```

Mental model:

```text
             🏛️ CLASS
                │
                ▼
          🧬 DESCRIPTOR
                │
       ┌────────┼────────┐
       ▼        ▼        ▼
    __get__   __set__  __delete__
       │        │        │
       ▼        ▼        ▼
      📖       📝       🗑️
      read     write    delete
```

---

# 🔗 02. Descriptor Protocol

Core hooks:

```text
__get__
__set__
__delete__
```

Optional class-creation hook:

```text
__set_name__
```

Descriptor ko normal descriptor lookup ke liye class/MRO mein attribute ke roop mein store hona chahiye.

---

# 📖 03. `__get__`

```python
class Descriptor:

    def __get__(
        self,
        instance,
        owner,
    ):
        return "📖 value"
```

```python
class User:
    name = Descriptor()

user = User()

print(user.name)
```

---

# 📝 04. `__set__`

```python
class Descriptor:

    def __set__(
        self,
        instance,
        value,
    ):
        print(
            f"📝 Setting {value}"
        )
```

Then:

```python
user.name = "Kaushik"
```

descriptor logic trigger kar sakta hai.

---

# 🗑️ 05. `__delete__`

```python
class Descriptor:

    def __delete__(
        self,
        instance,
    ):
        print("🗑️ Delete")
```

Then:

```python
del user.name
```

descriptor deletion logic invoke kar sakta hai.

---

# 🏷️ 06. `__set_name__`

Python descriptor ko class attribute ka assigned name de sakta hai:

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name
```

```python
class User:
    username = Field()
    email = Field()
```

Descriptor instances receive:

```text
username
email
```

---

# 🧩 07. Descriptor Object

Descriptor itself ordinary Python object hai:

```python
field = Field()
```

Class par:

```python
class User:
    name = field
```

ab `name` attribute access descriptor protocol use kar sakta hai.

---

# 🏛️ 08. Class Namespace

```python
class User:
    name = Field()
```

Conceptually:

```text
User.__dict__
 └── name → Field descriptor
```

Inspect:

```python
print(User.__dict__["name"])
```

---

# 👤 09. Instance Access

```python
user = User()

user.name
```

Ye necessarily:

```python
user.__dict__["name"]
```

nahi hota.

Descriptor rules access ko intercept kar sakte hain.

---

# 🏷️ 10. Class Access

```python
User.name
```

Typically descriptor ko:

```text
instance = None
owner = User
```

milta hai.

Common pattern:

```python
def __get__(
    self,
    instance,
    owner=None,
):
    if instance is None:
        return self

    ...
```

---

# 🏷️ 11. Data Descriptor

A descriptor whose type defines:

```text
__set__
or
__delete__
```

is a data descriptor.

Simplified precedence:

```text
🥇 Data descriptor
🥈 Instance __dict__
🥉 Non-data descriptor / class attribute
```

---

# 🧩 12. Non-Data Descriptor

A descriptor with only:

```python
__get__
```

is generally a non-data descriptor.

Classic example:

```text
⚙️ Function stored on a class
```

---

# 🧠 13. Lookup Precedence

Simplified:

```text
obj.attr
   │
   ▼
class/MRO search
   │
   ├── data descriptor?
   │      ↓
   │    __get__
   │
   ├── instance __dict__?
   │      ↓
   │     value
   │
   ├── non-data descriptor?
   │      ↓
   │    __get__
   │
   ├── class attribute?
   │      ↓
   │     value
   │
   └── __getattr__()
```

---

# 📚 14. Instance `__dict__`

Descriptor storage often uses:

```python
instance.__dict__
```

Example:

```python
{
    "_name": "Kaushik"
}
```

The actual key is a design decision.

---

# 🔗 15. One Descriptor, Many Instances

```python
class User:
    name = Field()
```

One descriptor object can service many instances:

```text
🧬 Field descriptor
 ├── 👤 user A
 ├── 👤 user B
 └── 👤 user C
```

Per-instance values should normally live with each instance or in an appropriate per-instance cache, not as shared mutable descriptor state.

---

# 📞 16. Function Descriptor

Class functions use descriptor binding.

```python
class User:

    def greet(self):
        return "👋 Hello"
```

Conceptually:

```text
User.greet
   ↓
function descriptor
   ↓
user.greet
   ↓
bound method
```

---

# 🔗 17. `__get__` and `self`

```python
class User:

    def greet(self):
        return "Hello"
```

When:

```python
user.greet
```

Python effectively binds the instance to the function.

Conceptual:

```text
function
+
user
↓
bound method
```

---

# 🪄 18. `property`

`property` built-in descriptor hai:

```python
class User:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name
```

Access:

```python
user.name
```

descriptor behavior trigger karta hai.

---

# 🏛️ 19. `classmethod`

`classmethod` class binding provide karta hai:

```python
class User:

    @classmethod
    def guest(cls):
        return cls("Guest")
```

Concept:

```text
User.guest()
   ↓
cls = User
```

---

# 🏛️ 20. `staticmethod`

No automatic instance/class binding:

```python
class Math:

    @staticmethod
    def add(a, b):
        return a + b
```

---

# ✅ 21. Validation Descriptor

```python
class Positive:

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
        if value <= 0:
            raise ValueError(
                f"{self.name} must be positive"
            )

        instance.__dict__[self.name] = value
```

Usage:

```python
class Product:
    price = Positive()
```

---

# 🔤 22. Type Validation

```python
class Typed:

    def __init__(
        self,
        expected_type,
    ):
        self.expected_type = expected_type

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
        if not isinstance(
            value,
            self.expected_type,
        ):
            raise TypeError(
                f"{self.name} must be "
                f"{self.expected_type.__name__}"
            )

        instance.__dict__[
            self.name
        ] = value
```

Usage:

```python
class User:
    name = Typed(str)
    age = Typed(int)
```

---

# 📏 23. Range Validation

```python
class Range:

    def __init__(
        self,
        minimum,
        maximum,
    ):
        self.minimum = minimum
        self.maximum = maximum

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
        if not (
            self.minimum
            <= value
            <= self.maximum
        ):
            raise ValueError(
                f"{self.name} must be "
                f"between {self.minimum} "
                f"and {self.maximum}"
            )

        instance.__dict__[
            self.name
        ] = value
```

---

# 📝 24. Required String

```python
class RequiredString:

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
        if not isinstance(
            value,
            str,
        ):
            raise TypeError(
                f"{self.name} must be a string"
            )

        if not value.strip():
            raise ValueError(
                f"{self.name} is required"
            )

        instance.__dict__[
            self.name
        ] = value
```

---

# 💾 25. Private Storage Pattern

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.public_name = name
        self.private_name = "_" + name
```

Mental model:

```text
User.name
   ↓
🧬 Field descriptor
   ↓
user._name
```

---

# 🧠 26. Generic Field Descriptor

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.public_name = name
        self.private_name = "_" + name

    def __get__(
        self,
        instance,
        owner=None,
    ):
        if instance is None:
            return self

        return getattr(
            instance,
            self.private_name,
            None,
        )

    def __set__(
        self,
        instance,
        value,
    ):
        setattr(
            instance,
            self.private_name,
            value,
        )
```

---

# 🏷️ 27. Automatic Storage Name

```python
class User:
    name = Field()
```

`__set_name__` can automatically establish:

```text
public_name  → name
private_name → _name
```

---

# 🗄️ 28. ORM-Style Descriptor

```python
class Column:

    def __init__(
        self,
        column_type,
        *,
        nullable=True,
    ):
        self.column_type = column_type
        self.nullable = nullable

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
        if (
            value is None
            and not self.nullable
        ):
            raise ValueError(
                f"{self.name} cannot be None"
            )

        if (
            value is not None
            and not isinstance(
                value,
                self.column_type,
            )
        ):
            raise TypeError(
                f"{self.name} expects "
                f"{self.column_type.__name__}"
            )

        instance.__dict__[
            self.name
        ] = value
```

Usage:

```python
class User:
    id = Column(
        int,
        nullable=False,
    )

    name = Column(
        str,
        nullable=False,
    )
```

---

# 🧾 29. Schema Metadata

Framework descriptor metadata inspect kar sakta hai:

```python
for name, member in User.__dict__.items():

    if isinstance(
        member,
        Column,
    ):
        print(
            name,
            member.column_type,
        )
```

Flow:

```text
🏛️ Class
 ↓
🔎 inspect namespace
 ↓
🧬 find descriptors
 ↓
🧾 build schema
```

---

# 🧠 30. Lazy Property

```python
class LazyValue:

    def __init__(
        self,
        function,
    ):
        self.function = function
        self.name = None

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

        value = self.function(
            instance
        )

        instance.__dict__[
            self.name
        ] = value

        return value
```

---

# ⚡ 31. Lazy Loading

Concept:

```text
First access
    ↓
⚙️ expensive computation/resource load
    ↓
💾 cache
    ↓
Future access → cached result
```

Use cases:

```text
🗄️ Database-backed data
🌐 Network resource
🧮 Expensive computation
```

---

# 💾 32. Cached Descriptor

```python
class Cached:

    def __init__(
        self,
        function,
    ):
        self.function = function
        self.name = function.__name__

    def __get__(
        self,
        instance,
        owner=None,
    ):
        if instance is None:
            return self

        if self.name not in instance.__dict__:
            instance.__dict__[self.name] = (
                self.function(instance)
            )

        return instance.__dict__[self.name]
```

This illustrates the same broad idea as `functools.cached_property`.

---

# 🗃️ 33. Per-Instance Cache

Important:

```text
❌ descriptor.value shared across instances

✅ instance.__dict__
✅ instance-specific cache
✅ weakref-based cache when suitable
```

Mental model:

```text
🧬 one descriptor
   ├── 👤 A → value A
   ├── 👤 B → value B
   └── 👤 C → value C
```

---

# 🧪 34. Read-Only Descriptor

```python
class ReadOnly:

    def __init__(
        self,
        value,
    ):
        self.value = value

    def __get__(
        self,
        instance,
        owner=None,
    ):
        return self.value

    def __set__(
        self,
        instance,
        value,
    ):
        raise AttributeError(
            "🔒 Read-only attribute"
        )
```

---

# 🔐 35. Write-Once Descriptor

```python
class WriteOnce:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.private_name = "_" + name

    def __get__(
        self,
        instance,
        owner=None,
    ):
        if instance is None:
            return self

        return instance.__dict__.get(
            self.private_name
        )

    def __set__(
        self,
        instance,
        value,
    ):
        if (
            self.private_name
            in instance.__dict__
        ):
            raise AttributeError(
                "🔒 Already initialized"
            )

        instance.__dict__[
            self.private_name
        ] = value
```

---

# 🛡️ 36. Controlled Mutation

Descriptor can enforce:

```text
📝 set
 ↓
✅ validate
 ↓
💾 store
```

Good for:

```text
✅ invariants
✅ validation
✅ normalization
✅ auditing
```

---

# 🧹 37. Deletion Semantics

```python
class Field:

    def __delete__(
        self,
        instance,
    ):
        instance.__dict__.pop(
            self.name,
            None,
        )
```

Then:

```python
del user.name
```

can be controlled.

---

# 🔄 38. Descriptor Reuse

```python
class User:
    name = Field()
    email = Field()
    age = Field()
```

Each `Field()` instance gets its own metadata.

---

# 🧬 39. Descriptors + Inheritance

```python
class Base:
    value = Field()


class Child(Base):
    pass
```

`Child` instances can resolve the descriptor through MRO.

---

# 🏛️ 40. Descriptor Override

```python
class Base:
    value = Positive()


class Child(Base):
    value = Range(1, 100)
```

Child class descriptor wins through MRO.

---

# 🧩 41. Descriptor Factory

```python
def typed_field(expected_type):

    class TypedField:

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
            if not isinstance(
                value,
                expected_type,
            ):
                raise TypeError(
                    f"{self.name} expects "
                    f"{expected_type.__name__}"
                )

            instance.__dict__[
                self.name
            ] = value

    return TypedField()
```

Usage:

```python
class User:
    name = typed_field(str)
    age = typed_field(int)
```

---

# 🏭 42. Descriptor + Metaclass

Framework architecture:

```text
🏛️ Class definition
      ↓
🧬 Class hook / metaclass
      ↓
🔎 Discover descriptors
      ↓
🧾 Build metadata
      ↓
🚀 Framework runtime
```

Common:

```text
🗄️ ORM
✅ Validation
🧾 Serialization
🌐 Routing
📚 Dependency injection
```

---

# 🪄 43. Descriptor + Decorator

Some decorators return descriptor objects.

Classic:

```python
@property
def name(self):
    ...
```

Flow:

```text
function
 ↓
@property
 ↓
property descriptor
 ↓
attribute access
```

---

# 🧠 44. `__getattribute__` Connection

Descriptor lookup is part of normal attribute access:

```python
obj.attr
```

An overridden:

```python
__getattribute__
```

can intercept that access.

Avoid bypassing the normal machinery unintentionally.

---

# 🛠️ 45. `__getattr__` Connection

When ordinary lookup fails:

```python
__getattr__()
```

may provide a fallback.

Descriptor behavior normally participates before this fallback is reached.

---

# ⚠️ 46. Recursion Pitfalls

Bad:

```python
class Broken:

    def __getattribute__(
        self,
        name,
    ):
        return self.__dict__[name]
```

Potential loop:

```text
self.__dict__
 ↓
__getattribute__
 ↓
self.__dict__
 ↓
∞
```

Safer internal access:

```python
object.__getattribute__(
    self,
    "__dict__",
)
```

Similarly, use:

```python
object.__setattr__
```

when appropriate inside custom `__setattr__`.

---

# 🔍 47. Descriptor Introspection

```python
class User:
    name = Field()


descriptor = User.__dict__["name"]

print(
    type(descriptor)
)
```

Inspect:

```text
🏷️ descriptor class
📌 configuration
📝 stored name
```

---

# 📦 48. `__dict__` and Descriptors

Example:

```python
class User:
    name = Field()
```

After:

```python
user.name = "Kaushik"
```

storage might be:

```python
user.__dict__
```

→

```python
{
    "name": "Kaushik"
}
```

or:

```python
{
    "_name": "Kaushik"
}
```

depending on descriptor design.

---

# 🧪 49. Testing Descriptors

Test all protocol paths:

```text
📖 GET
📝 SET
🗑️ DELETE
🏛️ CLASS ACCESS
```

Also test:

```text
⚠️ invalid values
👥 multiple instances
🧬 inheritance
🔄 repeated access
```

---

# 📊 50. Performance

Normal:

```text
obj.attr
```

Descriptor:

```text
obj.attr
 ↓
🔍 lookup
 ↓
🧬 descriptor
 ↓
__get__
```

Usually acceptable, but descriptor-heavy hot paths can add overhead.

Measure before optimizing.

---

# ⚠️ 51. Common Mistakes

## ❌ Descriptor on instance

```python
user.field = Field()
```

This doesn't make `field` a class-level descriptor for normal descriptor lookup.

Descriptors normally need to be found on the class/MRO.

---

## ❌ Shared mutable state

Don't do:

```python
class Field:
    cache = {}
```

for per-instance values unless sharing is intentional.

---

## ❌ Forgetting `instance is None`

Class access:

```python
User.name
```

needs separate handling in many designs.

---

## ❌ Wrong precedence model

Don't assume:

```text
instance __dict__ always wins
```

Data descriptors have higher precedence.

---

## ❌ Recursion

Careless:

```python
self.__dict__
```

inside `__getattribute__` can recurse.

---

## ❌ Overusing descriptors

Simple one-off computed attribute often better with:

```python
@property
```

---

# 🧠 52. When to Use Descriptor?

```text
Simple computed property?
        ↓
🪄 @property

Reusable attribute rule?
        ↓
🧬 Descriptor

Reusable validation?
        ↓
✅ Descriptor

ORM/schema field?
        ↓
🗄️ Descriptor

Framework metadata?
        ↓
🧬 Descriptor + class hooks

One-off simple behavior?
        ↓
⚙️ Normal property/method
```

---

# 🧪 53. Prediction Practice

### Challenge 1

```python
class Field:

    def __get__(
        self,
        instance,
        owner,
    ):
        print(
            instance,
            owner,
        )


class User:
    name = Field()
```

What happens for:

```python
User.name
```

and:

```python
user = User()
user.name
```

---

### Challenge 2

```python
class Descriptor:

    def __get__(
        self,
        instance,
        owner,
    ):
        return "descriptor"


class User:
    name = Descriptor()


user = User()

user.__dict__["name"] = "instance"

print(user.name)
```

Which value wins?

---

### Challenge 3

Add:

```python
def __set__(
    self,
    instance,
    value,
):
    instance.__dict__["name"] = value
```

How does the lookup category change?

---

### Challenge 4

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        print(
            owner.__name__,
            name,
        )


class User:
    age = Field()
    name = Field()
```

When does the output happen?

---

# 🧪 54. Complete Validation Framework

```python
class Field:

    def __init__(
        self,
        expected_type=None,
        *,
        minimum=None,
        maximum=None,
    ):
        self.expected_type = expected_type
        self.minimum = minimum
        self.maximum = maximum
        self.name = None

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
        if (
            self.expected_type is not None
            and not isinstance(
                value,
                self.expected_type,
            )
        ):
            raise TypeError(
                f"{self.name} must be "
                f"{self.expected_type.__name__}"
            )

        if (
            self.minimum is not None
            and value < self.minimum
        ):
            raise ValueError(
                f"{self.name} < minimum"
            )

        if (
            self.maximum is not None
            and value > self.maximum
        ):
            raise ValueError(
                f"{self.name} > maximum"
            )

        instance.__dict__[
            self.name
        ] = value


class User:

    name = Field(str)

    age = Field(
        int,
        minimum=0,
        maximum=120,
    )


user = User()

user.name = "Kaushik"
user.age = 25

print(user.name)
print(user.age)
```

---

# 🗄️ 55. Complete ORM-Style Pattern

```python
class Column:

    def __init__(
        self,
        column_type,
        *,
        nullable=True,
    ):
        self.column_type = column_type
        self.nullable = nullable
        self.name = None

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
        if (
            value is None
            and not self.nullable
        ):
            raise ValueError(
                f"{self.name} cannot be None"
            )

        if (
            value is not None
            and not isinstance(
                value,
                self.column_type,
            )
        ):
            raise TypeError(
                f"{self.name} expects "
                f"{self.column_type.__name__}"
            )

        instance.__dict__[
            self.name
        ] = value


class User:

    id = Column(
        int,
        nullable=False,
    )

    name = Column(
        str,
        nullable=False,
    )

    email = Column(
        str,
        nullable=False,
    )


user = User()

user.id = 1
user.name = "Kaushik"
user.email = "kaushik@example.com"

print(
    user.__dict__
)
```

---

# 🧠 56. Descriptor Lookup Architecture

```text
                    obj.attr
                       │
                       ▼
                  🔍 obj type
                       │
                       ▼
                     MRO
                       │
              ┌────────┴────────┐
              ▼                 ▼
       🏷️ Data descriptor   Other class attr
              │                 │
              ▼                 ▼
          __get__          instance __dict__
                                │
                                ▼
                     non-data descriptor
                                │
                                ▼
                          class attribute
                                │
                                ▼
                         __getattr__
```

---

# 🧠 57. Data vs Non-Data

```text
🧬 DATA DESCRIPTOR
 ├── __get__
 └── __set__ OR __delete__

🧩 NON-DATA DESCRIPTOR
 └── __get__
```

Memorize:

```text
DATA
 ↓
INSTANCE
 ↓
NON-DATA / CLASS
```

---

# 🧠 58. Why Functions Bind `self`

```python
class User:

    def greet(self):
        return "Hello"
```

Conceptually:

```text
User.__dict__["greet"]
        ↓
⚙️ function descriptor
        ↓
user.greet
        ↓
bound method
        ↓
self = user
```

---

# 🧠 59. Why `property` Works

```python
class User:

    @property
    def name(self):
        return self._name
```

Conceptually:

```text
@property
    ↓
property object
    ↓
🧬 descriptor
    ↓
user.name
    ↓
property.__get__
    ↓
getter
```

---

# 🏗️ 60. Production Descriptor Architecture

```text
                    🏛️ MODEL CLASS
                         │
              ┌──────────┼──────────┐
              ▼          ▼          ▼
             id        name       email
              │          │          │
              └──────────┼──────────┘
                         ▼
                    🧬 DESCRIPTORS
                         │
             ┌───────────┼───────────┐
             ▼           ▼           ▼
          🔎 Lookup    ✅ Validate   🧾 Metadata
             │           │           │
             └───────────┼───────────┘
                         ▼
                    📦 INSTANCE STATE
                         │
                         ▼
                       🚀 App
```

---

# 🧠 61. Descriptor vs Property

| Feature | `@property` | Custom Descriptor |
|---|---|---|
| One attribute | ✅ Excellent | ✅ |
| Reusable logic | ⚠️ Limited | ✅ Excellent |
| Many classes | ⚠️ Duplicate | ✅ Reuse |
| Validation framework | ⚠️ | ✅ |
| ORM field | ⚠️ | ✅ |
| Schema metadata | ⚠️ | ✅ |
| Simplicity | ✅ Highest | ⚠️ More complex |

Rule:

```text
Simple → property
Reusable attribute protocol → descriptor
Framework → descriptor
```

---

# 🎯 62. Descriptor Checklist

```text
☐ Descriptor definition
☐ Descriptor protocol
☐ __get__
☐ __set__
☐ __delete__
☐ __set_name__
☐ Descriptor object
☐ Class namespace
☐ Instance access
☐ Class access
☐ Data descriptor
☐ Non-data descriptor
☐ Lookup precedence
☐ Instance __dict__
☐ Descriptor reuse
☐ Function descriptor
☐ Bound methods
☐ Method binding
☐ property
☐ classmethod
☐ staticmethod
☐ Validation descriptor
☐ Type validation
☐ Range validation
☐ Required strings
☐ Private storage
☐ Generic field
☐ __set_name__ storage
☐ ORM-style columns
☐ Schema metadata
☐ Lazy values
☐ Lazy loading
☐ Cached descriptor
☐ Per-instance cache
☐ Read-only descriptor
☐ Write-once descriptor
☐ Controlled mutation
☐ Deletion semantics
☐ Descriptor inheritance
☐ Descriptor override
☐ Descriptor factories
☐ Descriptor + metaclass
☐ Descriptor + decorator
☐ __getattribute__ connection
☐ __getattr__ connection
☐ Recursion pitfalls
☐ Introspection
☐ Testing
☐ Performance
☐ Common mistakes
☐ Prediction practice
☐ Production design
```

---

# 🏆 63. Mastery Standard

Tumhe instantly explain karna chahiye:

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
        instance.__dict__[
            self.name
        ] = value
```

And:

```python
class User:
    name = Field()
```

Then:

```python
user = User()
user.name = "Kaushik"
```

Flow:

```text
📝 user.name = "Kaushik"
        ↓
🔍 class/MRO lookup
        ↓
🧬 Field.__set__
        ↓
📚 user.__dict__
        ↓
✅ stored
```

Read:

```python
user.name
```

Flow:

```text
📖 user.name
      ↓
🧬 Field.__get__
      ↓
📚 user.__dict__
      ↓
📤 "Kaushik"
```

Class access:

```python
User.name
```

Flow:

```text
🏛️ User.name
      ↓
Field.__get__(
    instance=None,
    owner=User,
)
      ↓
🧬 descriptor object
```

---

# 🔥 Golden Rules

```text
1️⃣ 🧬 Descriptor = object that controls attribute access through protocol hooks.

2️⃣ 📖 __get__ → attribute read.

3️⃣ 📝 __set__ → attribute assignment.

4️⃣ 🗑️ __delete__ → attribute deletion.

5️⃣ 🏷️ __set_name__ → class creation ke time assigned name discover karna.

6️⃣ 🏛️ Descriptor class/MRO par stored hona chahiye to normal descriptor lookup mein participate kare.

7️⃣ 🏷️ Data descriptor = __set__ ya __delete__ available.

8️⃣ 🧩 Non-data descriptor = generally only __get__.

9️⃣ 🧠 Data descriptor instance __dict__ se higher precedence rakhta hai.

🔟 📞 Class functions descriptor binding se bound methods banate hain.

1️⃣1️⃣ 🪄 property is a built-in descriptor.

1️⃣2️⃣ 🏛️ classmethod and staticmethod descriptor machinery use karte hain.

1️⃣3️⃣ 📦 Descriptor object multiple instances ke liye shared ho sakta hai.

1️⃣4️⃣ 💾 Per-instance state ko descriptor par shared mutable storage ki tarah mat rakho unless intentionally designed.

1️⃣5️⃣ ⚠️ __getattribute__ / __setattr__ mein recursion se bachna.

1️⃣6️⃣ 🧠 Class access mein instance commonly None hota hai.

1️⃣7️⃣ 🗄️ ORM/schema/validation systems descriptors ke strong use-cases hain.

1️⃣8️⃣ 💾 Lazy/cached values descriptors se implement kiye ja sakte hain.

1️⃣9️⃣ 📊 Hot paths mein descriptor overhead measure karo.

2️⃣0️⃣ 🧠 Simple one-off behavior → property.

2️⃣1️⃣ 🧬 Reusable attribute behavior → custom descriptor.

2️⃣2️⃣ 🏗️ Framework field systems → descriptor + metadata/class hooks.

2️⃣3️⃣ 🔥 Descriptor = Python attribute system ka deepest practical extension points mein se ek.
```

---

# 🚀 Next

➡️ **25_📝_Type_Hints**

<div align="center">

### 🐍 Python Language Learning

**Descriptors → Type Hints → Dataclasses → Pattern Matching → Async Programming**

🔥 **Once descriptors click, `property`, bound methods, validation fields and many Python frameworks suddenly make sense.**

</div>
