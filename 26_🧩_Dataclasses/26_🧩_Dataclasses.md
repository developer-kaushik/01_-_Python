# 🧩 Python Dataclasses — Deep Dive

> 🎯 **Goal:** Python me data-centric classes ko clean, concise, readable aur maintainable tarike se define karna, without manually writing repetitive boilerplate like `__init__`, `__repr__`, and `__eq__`.

---

# 🧠 1. Dataclass Kya Hai?

Python ka `dataclasses` module aisi classes banane ke liye hai jinka main purpose **data hold karna** hota hai.

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int
```

Ab Python automatically useful methods generate kar sakta hai:

```text
__init__
__repr__
__eq__
```

Aur options ke through:

```text
__order__
__hash__
frozen behavior
slots
keyword-only fields
```

### Mental Model

Normal class:

```text
Fields
  +
Manual __init__
  +
Manual __repr__
  +
Manual __eq__
```

Dataclass:

```text
Fields
  ↓
@dataclass
  ↓
Boilerplate automatically generated
```

---

# 🚀 2. Basic Dataclass

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int
```

Usage:

```python
user = User("Kaushik", 25)

print(user)
```

Output conceptually:

```text
User(name='Kaushik', age=25)
```

---

# 🧱 3. Dataclass Constructor

```python
@dataclass
class User:
    name: str
    age: int
```

Python effectively constructor generate karta hai:

```python
def __init__(self, name: str, age: int):
    self.name = name
    self.age = age
```

You don't manually write it.

---

# 🪞 4. Automatic `__repr__`

```python
@dataclass
class User:
    name: str
    age: int

user = User("Kaushik", 25)

print(user)
```

Output:

```text
User(name='Kaushik', age=25)
```

Useful for:

- debugging
- logs
- development
- readable object inspection

---

# ⚖️ 5. Automatic Equality

```python
@dataclass
class User:
    name: str
    age: int
```

```python
u1 = User("Kaushik", 25)
u2 = User("Kaushik", 25)

print(u1 == u2)
```

Result:

```text
True
```

Dataclass generally field values compare karta hai.

Normal class me default `==` typically object identity based hota hai.

---

# 🔢 6. Field Order

```python
@dataclass
class Product:
    id: int
    name: str
    price: float
```

Constructor:

```python
Product(1, "Laptop", 50000)
```

Order:

```text
id
 ↓
name
 ↓
price
```

Field declaration order important hota hai.

---

# 🧩 7. Default Values

```python
@dataclass
class User:
    name: str
    active: bool = True
```

Usage:

```python
u1 = User("Kaushik")
u2 = User("Aman", False)
```

Result:

```text
u1.active → True
u2.active → False
```

---

# 🚨 8. Non-Default Field Must Come First

Wrong:

```python
@dataclass
class User:
    active: bool = True
    name: str
```

Problem:

```text
non-default argument follows default argument
```

Correct:

```python
@dataclass
class User:
    name: str
    active: bool = True
```

Same principle constructor parameter ordering par apply hota hai.

---

# 🏭 9. `default_factory`

Mutable defaults ke liye:

```python
from dataclasses import dataclass, field

@dataclass
class User:
    name: str
    tags: list[str] = field(default_factory=list)
```

Now:

```python
u1 = User("A")
u2 = User("B")

u1.tags.append("python")

print(u1.tags)
print(u2.tags)
```

Output:

```text
['python']
[]
```

🔥 Dono instances ki list separate hai.

---

# ❌ 10. Mutable Default Ki Common Mistake

Avoid:

```python
@dataclass
class User:
    tags: list[str] = []
```

Use:

```python
@dataclass
class User:
    tags: list[str] = field(default_factory=list)
```

Mental model:

```text
default = same object risk

default_factory = new object per instance
```

---

# 🧰 11. `field()`

`field()` se individual field ka behavior configure kar sakte ho.

```python
from dataclasses import dataclass, field
```

Common options:

```text
default
default_factory
init
repr
compare
hash
metadata
kw_only
```

---

# 🚫 12. `init=False`

Agar field constructor me nahi chahiye:

```python
@dataclass
class User:
    name: str
    normalized_name: str = field(init=False)
```

Baad me calculate kar sakte ho:

```python
from dataclasses import dataclass, field

@dataclass
class User:
    name: str
    normalized_name: str = field(init=False)

    def __post_init__(self):
        self.normalized_name = self.name.lower()
```

---

# 🕵️ 13. `repr=False`

Sensitive / noisy field ko generated representation se hide kar sakte ho:

```python
@dataclass
class User:
    username: str
    password: str = field(repr=False)
```

```python
print(User("kaushik", "secret"))
```

Output conceptually:

```text
User(username='kaushik')
```

⚠️ Yeh security mechanism nahi hai. Object ke andar password still present hai.

---

# ⚖️ 14. `compare=False`

Kisi field ko generated equality comparison se ignore karna:

```python
@dataclass
class User:
    id: int
    name: str
    last_seen: str = field(compare=False)
```

Ab:

```python
User(1, "A", "10:00") == User(1, "A", "11:00")
```

Potentially:

```text
True
```

because `last_seen` comparison se excluded hai.

---

# 🏷️ 15. Metadata

Field metadata attach kar sakte ho:

```python
from dataclasses import dataclass, field

@dataclass
class User:
    name: str = field(
        metadata={
            "db_column": "user_name",
            "required": True,
        }
    )
```

Access:

```python
from dataclasses import fields

for item in fields(User):
    print(item.name, item.metadata)
```

🔥 Frameworks aur internal tooling me useful.

---

# 🧠 16. `__post_init__`

Generated `__init__` ke immediately baad run hota hai.

```python
@dataclass
class User:
    name: str
    age: int

    def __post_init__(self):
        self.name = self.name.strip()
        self.age = max(self.age, 0)
```

Flow:

```text
User(...)
   ↓
generated __init__
   ↓
__post_init__
   ↓
final object
```

---

# 🧪 17. Validation with `__post_init__`

```python
@dataclass
class Product:
    name: str
    price: float

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("price cannot be negative")
```

Now:

```python
Product("Phone", 50000)
```

valid.

```python
Product("Phone", -1)
```

raises error.

---

# 🎛️ 18. Derived Fields

```python
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)

    def __post_init__(self):
        self.area = self.width * self.height
```

Usage:

```python
r = Rectangle(10, 20)

print(r.area)
```

Output:

```text
200
```

---

# 🧬 19. InitVar

Kabhi constructor me temporary input chahiye jo actual field nahi banna chahiye.

```python
from dataclasses import dataclass, InitVar

@dataclass
class User:
    name: str
    password: InitVar[str]

    def __post_init__(self, password: str):
        print("Received password:", bool(password))
```

`password`:

```text
constructor input
      ↓
__post_init__
      ↓
not stored as normal dataclass field
```

Useful for initialization-only values.

---

# 🧊 20. Frozen Dataclass

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int
```

Now:

```python
point = Point(10, 20)
```

Mutation:

```python
point.x = 100
```

raises an error such as:

```text
FrozenInstanceError
```

Mental model:

```text
frozen=True
    ↓
instance fields cannot be normally reassigned
```

---

# 🔐 21. Frozen ≠ Deep Immutability

```python
@dataclass(frozen=True)
class User:
    tags: list[str]
```

The attribute itself cannot be rebound:

```python
user.tags = []
```

but mutable object ke andar contents change ho sakte hain:

```python
user.tags.append("python")
```

So:

```text
frozen
   ≠
deeply immutable
```

---

# ⚙️ 22. `order=True`

Ordering methods generate karna:

```python
@dataclass(order=True)
class Product:
    price: float
    name: str
```

Now:

```python
p1 = Product(100, "A")
p2 = Product(200, "B")

print(p1 < p2)
```

Can return:

```text
True
```

⚠️ Generated ordering field order ke according compare karta hai. Carefully design fields.

---

# 🪙 23. `eq=True`

Default:

```python
@dataclass(eq=True)
```

Equality methods generate hote hain.

Normally dataclass ka default `eq` enabled hota hai.

---

# 🧮 24. `unsafe_hash`

Hash generation complex topic hai.

```python
@dataclass(unsafe_hash=True)
class User:
    id: int
```

Iska use carefully karo.

Hashability ka correct behavior depend karta hai on:

```text
eq
frozen
unsafe_hash
field mutability
```

Mutable objects ko hash-based collections me rakhte waqt especially careful raho.

---

# 🔑 25. Hash + Frozen

Common immutable value-object pattern:

```python
@dataclass(frozen=True)
class Point:
    x: int
    y: int
```

Frozen dataclasses can support safe hash semantics when their participating fields are hashable.

Example:

```python
points = {
    Point(1, 2),
    Point(3, 4),
}
```

---

# 🪶 26. Slots

Modern dataclasses me:

```python
@dataclass(slots=True)
class User:
    name: str
    age: int
```

Slots can:

```text
reduce per-instance memory in many cases
prevent arbitrary new attributes
```

Example:

```python
user = User("A", 25)

# user.city = "Delhi"
```

May raise `AttributeError`.

---

# ⚡ 27. `slots=True` Kab Useful?

Large number of small objects:

```text
Millions of records
AST nodes
Events
DTOs
Domain value objects
```

Memory-sensitive systems me helpful ho sakta hai.

But benchmark your real workload.

---

# 🔄 28. `weakref_slot`

Slots aur weak references ka interaction hota hai.

```python
@dataclass(slots=True, weakref_slot=True)
class User:
    name: str
```

This adds the necessary weak-reference support.

Use when your architecture needs weak references.

---

# 🧩 29. Keyword-Only Fields

A field ko keyword-only bana sakte ho:

```python
@dataclass
class User:
    name: str
    age: int
    active: bool = field(default=True, kw_only=True)
```

Usage:

```python
User("Kaushik", 25, active=False)
```

Instead of relying on positional order for that field.

---

# 📦 30. All Fields Keyword-Only

```python
@dataclass(kw_only=True)
class Config:
    host: str
    port: int
    debug: bool = False
```

Usage:

```python
config = Config(
    host="localhost",
    port=8000,
    debug=True,
)
```

Good for APIs with many configuration parameters.

---

# 🧬 31. Dataclass Inheritance

```python
@dataclass
class Person:
    name: str


@dataclass
class Employee(Person):
    employee_id: int
```

Usage:

```python
employee = Employee("Kaushik", 101)
```

Fields inherit ho jaate hain.

---

# 🚨 32. Inheritance + Default Field Ordering

Inheritance me ordering complexity aa sakti hai:

```python
@dataclass
class Base:
    name: str
    active: bool = True


@dataclass
class Child(Base):
    age: int
```

Generated constructor ordering issue create kar sakti hai because inherited default field comes before child non-default field.

Design carefully.

Possible solutions:

```text
kw_only=True
restructure fields
override fields carefully
```

---

# 🧠 33. Overriding Dataclass Fields

```python
@dataclass
class Base:
    value: int


@dataclass
class Child(Base):
    value: float
```

Field override possible hai, but generated constructor and MRO behavior ko samajhna important hai.

---

# 🧰 34. `dataclasses.replace`

Existing object ka modified copy:

```python
from dataclasses import dataclass, replace

@dataclass
class User:
    name: str
    age: int

u1 = User("Kaushik", 25)
u2 = replace(u1, age=26)
```

Now:

```text
u1.age → 25
u2.age → 26
```

Useful for immutable-style updates.

---

# 🔍 35. `fields()`

Dataclass fields inspect karne ke liye:

```python
from dataclasses import fields

for field_info in fields(User):
    print(
        field_info.name,
        field_info.type,
        field_info.default
    )
```

Useful for:

```text
serialization
ORM tools
validation
schema generation
metaprogramming
```

---

# 🪞 36. `is_dataclass`

Check kar sakte ho:

```python
from dataclasses import is_dataclass

print(is_dataclass(User))
```

And instance:

```python
user = User("A", 20)

print(is_dataclass(user))
```

Both can be true.

---

# 🔄 37. `asdict`

Dataclass ko recursively dictionary me convert kar sakte ho:

```python
from dataclasses import asdict

user = User("Kaushik", 25)

print(asdict(user))
```

Conceptually:

```python
{
    "name": "Kaushik",
    "age": 25,
}
```

Nested dataclasses ko bhi recursively process karta hai.

---

# 🪄 38. `astuple`

Dataclass fields ko tuple me convert karna:

```python
from dataclasses import astuple

user = User("Kaushik", 25)

print(astuple(user))
```

Result:

```text
('Kaushik', 25)
```

---

# ⚠️ 39. `asdict()` Deep Copy Awareness

`asdict()` nested structures ko recursively convert karta hai and makes copied structures in the process.

Large object graphs me performance impact ho sakta hai.

Production serialization strategy ko workload ke according choose karo.

---

# 🧱 40. Dataclass vs Normal Class

### Normal class

```python
class User:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"User(name={self.name!r}, age={self.age!r})"

    def __eq__(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.name == other.name and self.age == other.age
```

### Dataclass

```python
@dataclass
class User:
    name: str
    age: int
```

🔥 Same data intent, far less boilerplate.

---

# 🆚 41. Dataclass vs Pydantic

Dataclass:

```text
Python-native data container
lightweight
excellent for internal models
```

Pydantic:

```text
runtime validation
data parsing
schema generation
API/data-boundary use cases
```

Use based on problem.

---

# 🆚 42. Dataclass vs NamedTuple

### Dataclass

Good when:

```text
mutable state
methods
rich domain models
field configuration
inheritance
```

### NamedTuple

Good when:

```text
tuple semantics
compact immutable records
positional behavior
```

---

# 🧠 43. Dataclass vs TypedDict

### Dataclass

```python
@dataclass
class User:
    id: int
    name: str
```

Actual Python object.

### TypedDict

```python
class UserPayload(TypedDict):
    id: int
    name: str
```

Dictionary shape for static typing.

Mental model:

```text
Dataclass → object

TypedDict → dict schema
```

---

# 🎯 44. Dataclass as DTO

DTO = Data Transfer Object.

Example:

```python
@dataclass
class UserDTO:
    id: int
    name: str
    email: str
```

Useful between:

```text
API layer
    ↓
Service layer
    ↓
Repository layer
```

---

# 🏗️ 45. Dataclass as Domain Model

```python
@dataclass
class Order:
    id: int
    total: float
    paid: bool = False

    def mark_paid(self) -> None:
        self.paid = True
```

Dataclass sirf passive data object nahi hona zaroori.

Agar domain behavior coherent hai, methods add kar sakte ho.

---

# 💰 46. Value Object Pattern

```python
@dataclass(frozen=True)
class Money:
    amount: int
    currency: str
```

Example:

```python
price = Money(5000, "INR")
```

Useful because identity usually matter nahi karti:

```text
same value
   ↓
same value object
```

---

# 🧠 47. Dataclass + Type Hints

Dataclasses type annotations ke around designed hain.

```python
@dataclass
class Product:
    id: int
    name: str
    price: float
```

Type hints:

```text
documentation
+
static checking
+
dataclass field discovery
```

Ye combination especially powerful hai.

---

# 🪄 48. `InitVar` Deep Mental Model

```python
@dataclass
class Account:
    username: str
    password: InitVar[str]

    password_hash: str = field(init=False)

    def __post_init__(self, password: str):
        self.password_hash = hash_password(password)
```

Flow:

```text
password
   ↓
constructor input
   ↓
__post_init__
   ↓
hash
   ↓
password_hash stored
   ↓
raw password not a field
```

---

# 🛡️ 49. `__post_init__` + `InitVar` Security Pattern

Sensitive raw input ko direct field na banakar:

```text
InitVar
   ↓
transform/validate
   ↓
store derived safe value
```

useful pattern ho sakta hai.

But actual security implementation context-specific hona chahiye.

---

# 🧬 50. Dataclass + Composition

```python
@dataclass
class Address:
    city: str
    country: str


@dataclass
class User:
    name: str
    address: Address
```

Usage:

```python
user = User(
    "Kaushik",
    Address("Delhi", "India"),
)
```

Composition naturally dataclasses ke saath kaafi clean hoti hai.

---

# 🌳 51. Nested Dataclasses

```python
@dataclass
class Profile:
    bio: str


@dataclass
class User:
    name: str
    profile: Profile
```

Convert:

```python
asdict(user)
```

Nested structure bhi dictionary ban sakta hai.

---

# 🔄 52. Dataclass + Serialization

Simple internal serialization:

```python
from dataclasses import asdict

payload = asdict(user)
```

JSON:

```python
import json

json_payload = json.dumps(asdict(user))
```

⚠️ Real production APIs me custom serializers, datetime handling, aliases, validation etc. ki need ho sakti hai.

---

# 🧪 53. Dataclass + Testing

Value-based equality testing easy ho sakti hai:

```python
expected = User("Kaushik", 25)
actual = create_user()

assert actual == expected
```

Readable test fixtures:

```python
@dataclass
class TestUser:
    name: str
    age: int
```

---

# ⚙️ 54. `make_dataclass`

Dynamic dataclass generate karna:

```python
from dataclasses import make_dataclass

User = make_dataclass(
    "User",
    [
        ("name", str),
        ("age", int),
    ],
)

user = User("Kaushik", 25)
print(user)
```

Useful in:

```text
dynamic schemas
code generation
metaprogramming
framework internals
```

---

# 🧬 55. Generic Dataclass

```python
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")

@dataclass
class Response(Generic[T]):
    data: T
    success: bool = True
```

Usage:

```python
response: Response[int] = Response(100)
response2: Response[str] = Response("hello")
```

---

# 🤝 56. Dataclass + Protocol

```python
from dataclasses import dataclass
from typing import Protocol

class HasId(Protocol):
    id: int


@dataclass
class User:
    id: int
    name: str
```

Because `User` has `id`, it can satisfy a structural protocol expecting it.

---

# 🧠 57. `ClassVar` in Dataclass

Class-level values ko `ClassVar` ke saath declare kar sakte ho:

```python
from dataclasses import dataclass
from typing import ClassVar

@dataclass
class User:
    name: str
    species: ClassVar[str] = "human"
```

`species` normal dataclass field nahi banta.

---

# 🔒 58. `InitVar` vs ClassVar

### InitVar

```text
Constructor input
→ __post_init__
→ not normal field
```

### ClassVar

```text
Class-level state
→ not normal dataclass field
```

---

# 🧪 59. Field Introspection

```python
from dataclasses import fields

@dataclass
class Product:
    id: int
    name: str
    price: float

for item in fields(Product):
    print(
        "name =", item.name,
        "type =", item.type,
        "default =", item.default,
        "init =", item.init,
        "repr =", item.repr,
        "compare =", item.compare,
    )
```

This is powerful for framework building.

---

# 🏭 60. Production Example — E-commerce Order

```python
from dataclasses import dataclass, field

@dataclass
class OrderItem:
    product_id: int
    quantity: int
    unit_price: float

    @property
    def total(self) -> float:
        return self.quantity * self.unit_price


@dataclass
class Order:
    id: int
    customer_id: int
    items: list[OrderItem] = field(default_factory=list)

    @property
    def total(self) -> float:
        return sum(item.total for item in self.items)

    def add_item(
        self,
        product_id: int,
        quantity: int,
        unit_price: float,
    ) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")

        self.items.append(
            OrderItem(
                product_id,
                quantity,
                unit_price,
            )
        )
```

Usage:

```python
order = Order(id=1, customer_id=100)

order.add_item(10, 2, 500)
order.add_item(20, 1, 1000)

print(order.total)
```

Calculation:

```text
2 × 500 = 1000
1 × 1000 = 1000

Total = 2000
```

---

# 🧠 61. Dataclass Design Principle

Dataclass ka matlab:

```text
"Every class should be a dataclass"
```

❌ Wrong.

Better:

```text
Is class primarily representing data/state?
        ↓
Yes
        ↓
Dataclass may be a good fit.
```

If class has:

```text
complex lifecycle
resource ownership
custom identity
many invariants
framework-specific behavior
```

normal class may be better.

---

# ⚠️ 62. Common Mistakes

## ❌ Mutable default

```python
items: list[str] = []
```

✅

```python
items: list[str] = field(default_factory=list)
```

---

## ❌ Wrong default ordering

```python
name: str = "A"
age: int
```

✅ Put required fields before default fields, or use keyword-only design.

---

## ❌ Frozen ko deep immutable samajhna

```python
@dataclass(frozen=True)
class X:
    items: list[str]
```

List still mutable hai.

---

## ❌ `asdict()` ko universal serializer samajhna

Complex types:

```text
datetime
Decimal
UUID
custom objects
ORM entities
```

ko context-specific handling chahiye ho sakti hai.

---

## ❌ `unsafe_hash=True` blindly use karna

Hashability aur mutability relationship ko samjho.

---

# 🔥 63. Dataclass Master Mental Model

```text
                    🧩 DATACLASS
                          │
        ┌─────────────────┼───────────────────┐
        ↓                 ↓                   ↓
      Fields          Generated Methods    Field Config
        │                 │                   │
        ↓                 ↓                   ↓
   type hints          __init__              field()
   defaults            __repr__              default
   factories           __eq__                factory
                       order                 init
                       hash                  repr
                                             compare
                                             metadata
                          │
        ┌─────────────────┼──────────────────────┐
        ↓                 ↓                      ↓
   Initialization      Immutability           Memory
        │                 │                      │
   __post_init__       frozen=True           slots=True
   InitVar                                      weakref
        │
        ↓
   Transform / Validate
```

---

# 🧠 64. Dataclass Decision Tree

```text
Need a class?
   ↓
Main purpose data representation?
   ↓
YES
   ↓
@dataclass
   │
   ├── Mutable?
   │      ↓
   │    normal dataclass
   │
   ├── Immutable/value object?
   │      ↓
   │    frozen=True
   │
   ├── Many instances / memory sensitive?
   │      ↓
   │    slots=True
   │
   ├── Mutable collection default?
   │      ↓
   │    default_factory
   │
   ├── Derived field?
   │      ↓
   │    init=False + __post_init__
   │
   ├── Temporary constructor input?
   │      ↓
   │    InitVar
   │
   └── Class-level constant/state?
          ↓
       ClassVar
```

---

# 🏆 65. Mastery Checklist

```text
□ @dataclass
□ generated __init__
□ generated __repr__
□ generated __eq__
□ default values
□ field()
□ default_factory
□ init=False
□ repr=False
□ compare=False
□ metadata
□ __post_init__
□ validation
□ derived fields
□ InitVar
□ frozen=True
□ deep immutability distinction
□ order=True
□ hashing
□ slots=True
□ weakref_slot
□ kw_only
□ inheritance
□ field ordering
□ replace()
□ fields()
□ is_dataclass()
□ asdict()
□ astuple()
□ make_dataclass()
□ Generic dataclasses
□ nested dataclasses
□ composition
□ Protocol compatibility
□ ClassVar
□ serialization
□ DTO pattern
□ value objects
□ production domain models
```

---

# 🚀 66. Final Mental Model

```text
Dataclass
    ↓
Data-focused class
    ↓
Type annotations
    ↓
@dataclass
    ↓
Automatic boilerplate
    │
    ├── __init__
    ├── __repr__
    ├── __eq__
    └── optional order/hash behavior
    ↓
field()
    ├── default
    ├── default_factory
    ├── init
    ├── repr
    ├── compare
    └── metadata
    ↓
Advanced
    ├── __post_init__
    ├── InitVar
    ├── frozen
    ├── slots
    ├── kw_only
    └── inheritance
```

### 🔥 One-line definition

> **Python dataclass ek data-centric class definition tool hai jo type annotations ke basis par repetitive class boilerplate ko automatically generate/configure karta hai.**
