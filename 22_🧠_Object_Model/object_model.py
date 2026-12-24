"""
🧠 Python Object Model — Complete Practice
==========================================

Covers:
🌍 Everything is an object
📦 Object identity/type/value
🔗 Names and references
🗃️ Namespaces
🆔 id()
🧬 type()
is vs ==
🔗 Aliasing
📋 Assignment vs copying
🧬 Mutability
📦 Containers and references
🏗️ __new__ / __init__
♻️ Object lifetime
🗑️ Garbage collection
🔢 CPython reference-counting awareness
🔄 Reference cycles
🧹 gc module
🏛️ Classes as objects
🧬 type / metaclasses
🧭 MRO
🔍 Attribute lookup
📚 Instance/class namespace
🪄 Descriptors
🏷️ Data/non-data descriptors
📞 Bound methods
📦 __slots__
🔎 __getattribute__ / __getattr__
📝 __setattr__ / __delattr__
🏗️ Class creation
🧰 __prepare__
🧬 Metaclass __new__ / __init__
🏗️ __init_subclass__
🏷️ __class_getitem__
isinstance / issubclass
__instancecheck__ / __subclasscheck__
🔄 Iteration protocol
🔗 Context protocol
⚡ Async protocol awareness
🧮 Numeric protocol
📦 Container protocol
🔢 Hash/equality contract
♻️ Interning awareness
🧠 None singleton
🧱 NotImplemented
🧪 Ellipsis
🔍 inspect
🧪 weakref
🏗️ Production object design
🧪 Prediction practice
⚠️ Common mistakes
"""

from __future__ import annotations

import asyncio
import gc
import inspect
import weakref
from typing import Any, Iterator


# ============================================================
# 🌍 01 — Everything Is an Object
# ============================================================

print("🧠 Python Object Model")
print("=" * 90)

number = 10
text = "Python"
items = [1, 2, 3]
function = len

print("\n🌍 EVERYTHING IS AN OBJECT")

for value in (
    number,
    text,
    items,
    function,
):
    print(
        f"📦 {value!r:20} | "
        f"type={type(value).__name__}"
    )

print(
    "🏛️ Classes are objects too."
)


# ============================================================
# 📦 02 — Identity / Type / Value
# ============================================================

print("\n📦 IDENTITY / TYPE / VALUE")

value = [10, 20, 30]

print(f"🆔 id(value)   → {id(value)}")
print(f"🧬 type(value) → {type(value)}")
print(f"💎 value       → {value}")


# ============================================================
# 🔗 03 — Name Binding
# ============================================================

print("\n🔗 NAME BINDING")

a = [1, 2]
b = a

print("🗃️ Namespace concept:")
print("a ─────┐")
print("       ▼")
print("     📋 list")
print("       ▲")
print("b ─────┘")

print(f"a is b → {a is b}")


# ============================================================
# 🆔 04 — id()
# ============================================================

print("\n🆔 ID()")

first = []
second = first
third = []

print(f"id(first)  → {id(first)}")
print(f"id(second) → {id(second)}")
print(f"id(third)  → {id(third)}")

print(
    f"first and second same? "
    f"{id(first) == id(second)}"
)

print(
    f"first and third same? "
    f"{id(first) == id(third)}"
)


# ============================================================
# 🧬 05 — type()
# ============================================================

print("\n🧬 TYPE()")

values = [
    10,
    3.14,
    "Python",
    [],
    {},
    set(),
    None,
]

for item in values:
    print(
        f"{item!r:12} → "
        f"{type(item).__name__}"
    )


# ============================================================
# 🧠 06 — is vs ==
# ============================================================

print("\n🧠 IS vs ==")

left = [1, 2]
right = [1, 2]
alias = left

print(f"left == right  → {left == right}")
print(f"left is right  → {left is right}")
print(f"left is alias  → {left is alias}")


# ============================================================
# 🔗 07 — Aliasing
# ============================================================

print("\n🔗 ALIASING")

original = ["Python"]
alias = original

alias.append("React")

print(f"original → {original}")
print(f"alias    → {alias}")
print(
    "🧠 Both names refer to the same mutable list object."
)


# ============================================================
# 📋 08 — Assignment vs Copying
# ============================================================

print("\n📋 ASSIGNMENT vs COPYING")

source = [
    1,
    2,
    3,
]

assignment = source
shallow_copy = source.copy()

assignment.append(4)

print(f"source       → {source}")
print(f"assignment   → {assignment}")
print(f"shallow_copy → {shallow_copy}")

print(
    f"source is assignment → "
    f"{source is assignment}"
)

print(
    f"source is shallow_copy → "
    f"{source is shallow_copy}"
)


# ============================================================
# 🧬 09 — Mutability
# ============================================================

print("\n🧬 MUTABILITY")

number = 10

print(f"Before number → {number}")
number += 1
print(f"After number  → {number}")

items = [10]

before_id = id(items)

items.append(20)

after_id = id(items)

print(f"List before/after mutation same id? → {before_id == after_id}")
print(f"items → {items}")


# ============================================================
# 📦 10 — Containers Hold References
# ============================================================

print("\n📦 CONTAINER REFERENCES")

inner = [1, 2]
outer = [inner]

print(f"outer → {outer}")

inner.append(3)

print(
    f"outer after inner mutation → "
    f"{outer}"
)


# ============================================================
# 🏗️ 11 — __new__ + __init__
# ============================================================

class CreationDemo:

    def __new__(cls, value):
        print("🏗️ __new__ → create instance")
        return super().__new__(cls)

    def __init__(self, value):
        print("⚙️ __init__ → initialize instance")
        self.value = value


print("\n🏗️ OBJECT CREATION")

created = CreationDemo(42)

print(
    f"📦 created.value → "
    f"{created.value}"
)


# ============================================================
# ♻️ 12 — Object Lifetime / GC Awareness
# ============================================================

print("\n♻️ OBJECT LIFETIME")

temporary = {
    "value": 123,
}

print(
    f"🧠 Object currently reachable → "
    f"{temporary is not None}"
)

del temporary

print(
    "🗑️ Name binding removed; actual reclamation timing "
    "depends on runtime implementation."
)


# ============================================================
# 🔢 13 — CPython Reference Count Awareness
# ============================================================

print("\n🔢 REFERENCE COUNT AWARENESS")

try:
    import sys

    obj = []

    print(
        f"📊 sys.getrefcount(obj) → "
        f"{sys.getrefcount(obj)}"
    )

    alias_obj = obj

    print(
        f"📊 after alias → "
        f"{sys.getrefcount(obj)}"
    )

    del alias_obj
    del obj

except Exception as error:
    print(
        f"⚠️ Reference-count demo unavailable → "
        f"{error}"
    )

print(
    "🧠 Reference counting is a CPython implementation detail."
)


# ============================================================
# 🔄 14 — Reference Cycle
# ============================================================

print("\n🔄 REFERENCE CYCLE")

cycle_a = []
cycle_b = []

cycle_a.append(cycle_b)
cycle_b.append(cycle_a)

print(
    "📋 cycle_a ↔ cycle_b created"
)

del cycle_a
del cycle_b

print(
    "♻️ Unreachable cycle is now eligible for cyclic GC."
)


# ============================================================
# 🧹 15 — gc Module
# ============================================================

print("\n🧹 GC MODULE")

print(
    f"♻️ GC enabled → "
    f"{gc.isenabled()}"
)

print(
    f"📊 GC counters → "
    f"{gc.get_count()}"
)

collected = gc.collect()

print(
    f"🧹 gc.collect() collected → "
    f"{collected}"
)


# ============================================================
# 🏛️ 16 — Class Is an Object
# ============================================================

class User:
    pass


print("\n🏛️ CLASS AS OBJECT")

user = User()

print(f"type(user) → {type(user)}")
print(f"type(User) → {type(User)}")
print(f"type(type) → {type(type)}")


# ============================================================
# 🧬 17 — type Relationship
# ============================================================

print("\n🧬 TYPE RELATIONSHIP")

print(
    f"isinstance(user, User) → "
    f"{isinstance(user, User)}"
)

print(
    f"isinstance(User, type) → "
    f"{isinstance(User, type)}"
)

print(
    f"type(User).__name__ → "
    f"{type(User).__name__}"
)


# ============================================================
# 🧭 18 — MRO
# ============================================================

class Animal:

    def speak(self):
        return "animal"


class Dog(Animal):

    def speak(self):
        return "dog"


class Puppy(Dog):
    pass


print("\n🧭 MRO")

print(
    f"Puppy.__mro__ → "
    f"{Puppy.__mro__}"
)

print(
    f"Puppy().speak() → "
    f"{Puppy().speak()}"
)


# ============================================================
# 📚 19 — Instance Namespace / Class Namespace
# ============================================================

class Profile:

    role = "developer"

    def __init__(self, name):
        self.name = name
        self.active = True


profile = Profile("Kaushik")

print("\n📚 NAMESPACES")

print(
    f"profile.__dict__ → "
    f"{profile.__dict__}"
)

print(
    f"'role' in Profile.__dict__ → "
    f"{'role' in Profile.__dict__}"
)

print(
    f"Profile.__dict__ type → "
    f"{type(Profile.__dict__).__name__}"
)


# ============================================================
# 🔍 20 — Attribute Lookup
# ============================================================

class LookupDemo:

    class_value = "🏛️ class"

    def __init__(self):
        self.instance_value = "👤 instance"

    def method(self):
        return "⚙️ method"


lookup = LookupDemo()

print("\n🔍 ATTRIBUTE LOOKUP")

print(
    f"lookup.instance_value → "
    f"{lookup.instance_value}"
)

print(
    f"lookup.class_value → "
    f"{lookup.class_value}"
)

print(
    f"lookup.method() → "
    f"{lookup.method()}"
)


# ============================================================
# 🪄 21 — Data Descriptor
# ============================================================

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

    def __delete__(
        self,
        instance,
    ):
        instance.__dict__.pop(
            self.name,
            None,
        )


class Model:

    name = Field()
    age = Field()


model = Model()

print("\n🪄 DATA DESCRIPTOR")

model.name = "Kaushik"
model.age = 25

print(f"model.name → {model.name}")
print(f"model.age  → {model.age}")

del model.age

print(
    f"model.age after delete → "
    f"{model.age}"
)


# ============================================================
# 🏷️ 22 — __set_name__
# ============================================================

print("\n🏷️ __SET_NAME__")

print(
    f"Field stored name → "
    f"{Model.__dict__['name'].name}"
)

print(
    f"Field stored age  → "
    f"{Model.__dict__['age'].name}"
)


# ============================================================
# 📞 23 — Function Descriptor / Bound Method
# ============================================================

class Greeter:

    def greet(self, name):
        return f"👋 Hello {name}"


greeter = Greeter()

print("\n📞 BOUND METHOD")

bound_method = greeter.greet

print(
    f"bound method type → "
    f"{type(bound_method).__name__}"
)

print(
    f"bound_method() → "
    f"{bound_method('Kaushik')}"
)

print(
    f"Greeter.greet → "
    f"{Greeter.greet}"
)


# ============================================================
# 📦 24 — __slots__
# ============================================================

class Point:

    __slots__ = (
        "x",
        "y",
    )

    def __init__(self, x, y):
        self.x = x
        self.y = y


point = Point(10, 20)

print("\n📦 __SLOTS__")

print(
    f"point.x={point.x}, "
    f"point.y={point.y}"
)

try:
    print(
        f"point.__dict__ → "
        f"{point.__dict__}"
    )

except AttributeError:
    print(
        "✅ Slot-only instance has no normal __dict__."
    )

try:
    point.z = 30

except AttributeError as error:
    print(
        f"🛡️ New attribute blocked → "
        f"{error}"
    )


# ============================================================
# 🔎 25 — __getattribute__
# ============================================================

class Traced:

    def __init__(self):
        self.value = 42

    def __getattribute__(
        self,
        name,
    ):
        print(
            f"🔎 __getattribute__ → {name}"
        )

        return object.__getattribute__(
            self,
            name,
        )


traced = Traced()

print("\n🔎 __GETATTRIBUTE__")

print(
    f"traced.value → "
    f"{traced.value}"
)


# ============================================================
# 🛠️ 26 — __getattr__
# ============================================================

class FallbackConfig:

    def __init__(self):
        self.timeout = 30

    def __getattr__(
        self,
        name,
    ):
        return (
            f"⚙️ Fallback for missing: {name}"
        )


config = FallbackConfig()

print("\n🛠️ __GETATTR__")

print(
    f"config.timeout → "
    f"{config.timeout}"
)

print(
    f"config.mode → "
    f"{config.mode}"
)


# ============================================================
# 📝 27 — __setattr__
# ============================================================

class Tracked:

    def __setattr__(
        self,
        name,
        value,
    ):
        print(
            f"🏷️ SET {name} = {value!r}"
        )

        object.__setattr__(
            self,
            name,
            value,
        )


tracked = Tracked()

print("\n📝 __SETATTR__")

tracked.name = "Kaushik"
tracked.active = True


# ============================================================
# 🗑️ 28 — __delattr__
# ============================================================

class Deletable:

    def __init__(self):
        self.value = 100

    def __delattr__(
        self,
        name,
    ):
        print(
            f"🗑️ DELETE {name}"
        )

        object.__delattr__(
            self,
            name,
        )


deletable = Deletable()

print("\n🗑️ __DELATTR__")

del deletable.value


# ============================================================
# 🏗️ 29 — __init_subclass__
# ============================================================

class PluginBase:

    registry: list[type] = []

    def __init_subclass__(
        cls,
        **kwargs,
    ):
        super().__init_subclass__(
            **kwargs
        )

        PluginBase.registry.append(cls)


class PaymentPlugin(PluginBase):
    pass


class SearchPlugin(PluginBase):
    pass


print("\n🏗️ __INIT_SUBCLASS__")

print(
    "📚 registry →",
    [
        cls.__name__
        for cls in PluginBase.registry
    ],
)


# ============================================================
# 🏷️ 30 — __class_getitem__
# ============================================================

class Box:

    @classmethod
    def __class_getitem__(
        cls,
        item,
    ):
        return (
            f"{cls.__name__}"
            f"[{getattr(item, '__name__', item)}]"
        )


print("\n🏷️ __CLASS_GETITEM__")

print(
    f"Box[int] → "
    f"{Box[int]}"
)


# ============================================================
# 🧬 31 — Metaclass
# ============================================================

class Meta(type):

    def __new__(
        mcls,
        name,
        bases,
        namespace,
        **kwargs,
    ):
        print(
            f"🏗️ Meta.__new__ → {name}"
        )

        namespace["created_by_meta"] = True

        return super().__new__(
            mcls,
            name,
            bases,
            namespace,
            **kwargs,
        )

    def __init__(
        cls,
        name,
        bases,
        namespace,
        **kwargs,
    ):
        print(
            f"⚙️ Meta.__init__ → {name}"
        )

        super().__init__(
            name,
            bases,
            namespace,
            **kwargs,
        )


class MetaUser(metaclass=Meta):
    pass


print("\n🧬 METACLASS")

print(
    f"MetaUser.created_by_meta → "
    f"{MetaUser.created_by_meta}"
)

print(
    f"type(MetaUser) → "
    f"{type(MetaUser).__name__}"
)


# ============================================================
# 🧰 32 — __prepare__
# ============================================================

class PrepareMeta(type):

    @classmethod
    def __prepare__(
        mcls,
        name,
        bases,
        **kwargs,
    ):
        print(
            f"🧰 __prepare__ → {name}"
        )

        return {}


class Prepared(metaclass=PrepareMeta):
    value = 10


print("\n🧰 __PREPARE__")

print(
    f"Prepared.value → "
    f"{Prepared.value}"
)


# ============================================================
# 🏷️ 33 — isinstance / issubclass
# ============================================================

class Base:
    pass


class Child(Base):
    pass


child = Child()

print("\n🏷️ INSTANCE / SUBCLASS")

print(
    f"isinstance(child, Child) → "
    f"{isinstance(child, Child)}"
)

print(
    f"isinstance(child, Base) → "
    f"{isinstance(child, Base)}"
)

print(
    f"issubclass(Child, Base) → "
    f"{issubclass(Child, Base)}"
)


# ============================================================
# 🧪 34 — __instancecheck__ / __subclasscheck__
# ============================================================

class SpecialMeta(type):

    def __instancecheck__(
        cls,
        instance,
    ):
        return getattr(
            instance,
            "special",
            False,
        )

    def __subclasscheck__(
        cls,
        subclass,
    ):
        return getattr(
            subclass,
            "special_class",
            False,
        )


class Special(metaclass=SpecialMeta):
    pass


class SpecialObject:
    special = True


class SpecialChild:
    special_class = True


print("\n🧪 CUSTOM TYPE CHECKS")

print(
    f"isinstance(SpecialObject(), Special) → "
    f"{isinstance(SpecialObject(), Special)}"
)

print(
    f"issubclass(SpecialChild, Special) → "
    f"{issubclass(SpecialChild, Special)}"
)


# ============================================================
# 🔄 35 — Iteration Protocol
# ============================================================

class Numbers:

    def __init__(self, values):
        self.values = list(values)

    def __iter__(self):
        return iter(self.values)


iterable = Numbers(
    [10, 20, 30]
)

print("\n🔄 ITERATION PROTOCOL")

for value in iterable:
    print(f"📤 {value}")


# ============================================================
# 🌀 36 — Iterator Protocol
# ============================================================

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


print("\n🌀 ITERATOR PROTOCOL")

counter = Counter(3)

try:
    while True:
        print(
            f"next → {next(counter)}"
        )

except StopIteration:
    print("🛑 Iterator exhausted")


# ============================================================
# 🔗 37 — Context Protocol
# ============================================================

class Resource:

    def __enter__(self):
        print("🔓 __enter__")
        return self

    def work(self):
        print("⚙️ work")

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🧹 __exit__")
        return False


print("\n🔗 CONTEXT PROTOCOL")

with Resource() as resource:
    resource.work()


# ============================================================
# 🧮 38 — Numeric Protocol
# ============================================================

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

    def __repr__(self):
        return (
            f"Vector("
            f"{self.x}, "
            f"{self.y}"
            f")"
        )


v1 = Vector(10, 20)
v2 = Vector(3, 4)

print("\n🧮 NUMERIC PROTOCOL")

print(
    f"v1 + v2 → "
    f"{v1 + v2}"
)


# ============================================================
# 🧱 39 — NotImplemented
# ============================================================

print("\n🧱 NOTIMPLEMENTED")

unsupported_result = v1.__add__(
    "not-a-vector"
)

print(
    f"direct __add__ result → "
    f"{unsupported_result}"
)

print(
    "🧠 Returning NotImplemented lets "
    "Python try appropriate alternative protocol paths."
)


# ============================================================
# 📦 40 — Container Protocol
# ============================================================

class Collection:

    def __init__(self, values):
        self.values = list(values)

    def __len__(self):
        return len(self.values)

    def __getitem__(self, index):
        return self.values[index]

    def __contains__(self, value):
        return value in self.values


collection = Collection(
    [10, 20, 30]
)

print("\n📦 CONTAINER PROTOCOL")

print(f"len(collection) → {len(collection)}")
print(f"collection[1]   → {collection[1]}")
print(f"20 in collection → {20 in collection}")


# ============================================================
# 🔢 41 — Equality + Hash Contract
# ============================================================

class UserKey:

    __slots__ = (
        "user_id",
        "name",
    )

    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, UserKey):
            return NotImplemented

        return self.user_id == other.user_id

    def __hash__(self):
        return hash(self.user_id)

    def __repr__(self):
        return (
            f"UserKey("
            f"{self.user_id!r}, "
            f"{self.name!r}"
            f")"
        )


key_a = UserKey(1, "Kaushik")
key_b = UserKey(1, "Other")

print("\n🔢 HASH / EQUALITY")

print(f"key_a == key_b → {key_a == key_b}")
print(f"hash(key_a)    → {hash(key_a)}")
print(f"hash(key_b)    → {hash(key_b)}")

mapping = {
    key_a: "👤 User",
}

print(
    f"mapping[key_b] → "
    f"{mapping[key_b]}"
)


# ============================================================
# 🧠 42 — None Singleton
# ============================================================

print("\n🧠 NONE SINGLETON")

value = None

print(
    f"value is None → "
    f"{value is None}"
)

print(
    f"None is None → "
    f"{None is None}"
)


# ============================================================
# 🧪 43 — Ellipsis
# ============================================================

print("\n🧪 ELLIPSIS")

print(
    f"... is Ellipsis → "
    f"{... is Ellipsis}"
)


# ============================================================
# ♻️ 44 — Interning Awareness
# ============================================================

print("\n♻️ INTERNING AWARENESS")

small_a = 10
small_b = 10

print(
    f"small_a == small_b → "
    f"{small_a == small_b}"
)

print(
    f"small_a is small_b → "
    f"{small_a is small_b}"
)

print(
    "⚠️ Identity of immutable values may be optimized/interned; "
    "use == for value comparison."
)


# ============================================================
# 🔍 45 — inspect Module
# ============================================================

def example_function(
    value: int,
    multiplier: int = 2,
) -> int:
    return value * multiplier


print("\n🔍 INSPECT")

print(
    f"signature → "
    f"{inspect.signature(example_function)}"
)

print(
    f"annotations → "
    f"{example_function.__annotations__}"
)


# ============================================================
# 🧪 46 — weakref
# ============================================================

class CacheObject:

    pass


cache_object = CacheObject()

weak_reference = weakref.ref(
    cache_object
)

print("\n🧪 WEAKREF")

print(
    f"weak_reference() → "
    f"{weak_reference()}"
)

del cache_object

print(
    f"after delete → "
    f"{weak_reference()}"
)


# ============================================================
# ⚡ 47 — Async Protocol Awareness
# ============================================================

class AsyncResource:

    async def __aenter__(self):
        print("🔓 async __aenter__")
        await asyncio.sleep(0)
        return self

    async def work(self):
        print("⚙️ async work")
        await asyncio.sleep(0)

    async def __aexit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🧹 async __aexit__")
        await asyncio.sleep(0)
        return False


async def async_context_demo():
    async with AsyncResource() as resource:
        await resource.work()


print("\n⚡ ASYNC CONTEXT PROTOCOL")

asyncio.run(
    async_context_demo()
)


# ============================================================
# 🔄 48 — Async Iteration Awareness
# ============================================================

class AsyncNumbers:

    def __init__(self, limit):
        self.current = 0
        self.limit = limit

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.current >= self.limit:
            raise StopAsyncIteration

        self.current += 1
        await asyncio.sleep(0)

        return self.current


async def async_iteration_demo():
    values = []

    async for value in AsyncNumbers(3):
        values.append(value)

    return values


print("\n🔄 ASYNC ITERATION")

print(
    f"Async values → "
    f"{asyncio.run(async_iteration_demo())}"
)


# ============================================================
# 🏗️ 49 — Production Value Object
# ============================================================

class Money:

    __slots__ = (
        "amount",
        "currency",
    )

    def __init__(
        self,
        amount: float,
        currency: str = "INR",
    ):
        if amount < 0:
            raise ValueError(
                "Amount cannot be negative"
            )

        if not currency:
            raise ValueError(
                "Currency required"
            )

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
        if not isinstance(
            other,
            Money,
        ):
            return NotImplemented

        return (
            self.amount == other.amount
            and self.currency == other.currency
        )

    def __hash__(self):
        return hash(
            (
                self.amount,
                self.currency,
            )
        )

    def __add__(self, other):
        if not isinstance(
            other,
            Money,
        ):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError(
                "Currency mismatch"
            )

        return Money(
            self.amount + other.amount,
            self.currency,
        )


money_a = Money(100, "INR")
money_b = Money(250, "INR")

print("\n🏗️ PRODUCTION VALUE OBJECT")

print(
    f"money_a + money_b → "
    f"{money_a + money_b}"
)

print(
    f"money_a == money_b → "
    f"{money_a == money_b}"
)

print(
    f"set → {set([money_a, money_b])}"
)


# ============================================================
# 🧠 50 — Object Graph Demo
# ============================================================

class Company:

    def __init__(self, name):
        self.name = name
        self.employees = []


class Employee:

    def __init__(self, name):
        self.name = name


company = Company("DuoDive")

employee_a = Employee("Kaushik")
employee_b = Employee("Alex")

company.employees.extend(
    [
        employee_a,
        employee_b,
    ]
)

print("\n🧠 OBJECT GRAPH")

print(
    "company"
    " → employees"
    " → employee objects"
)

print(
    f"company.__dict__ → "
    f"{company.__dict__}"
)


# ============================================================
# 🧪 51 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

a = []
b = a
c = []

print(f"1️⃣ a is b → {a is b}")
print(f"2️⃣ a is c → {a is c}")
print(f"3️⃣ a == c → {a == c}")

number_a = 10
number_b = number_a

number_a += 1

print(f"4️⃣ number_a → {number_a}")
print(f"5️⃣ number_b → {number_b}")


class RoleDemo:
    role = "developer"


role_demo = RoleDemo()
role_demo.role = "admin"

print(
    f"6️⃣ instance role → "
    f"{role_demo.role}"
)

print(
    f"7️⃣ class role → "
    f"{RoleDemo.role}"
)


# ============================================================
# ⚠️ 52 — Common Mistakes
# ============================================================

print("\n⚠️ COMMON OBJECT MODEL MISTAKES")

print("1️⃣ ❌ Assignment is not automatically copying.")
print("2️⃣ ❌ Don't use `is` for normal value equality.")
print("3️⃣ ❌ Don't assume id() means memory address across implementations.")
print("4️⃣ ❌ Mutable aliases can observe each other's changes.")
print("5️⃣ ❌ Don't rely on integer/string interning for identity.")
print("6️⃣ ❌ Keep equality/hash contract correct.")
print("7️⃣ ❌ __getattribute__ can recurse if implemented carelessly.")
print("8️⃣ ❌ Don't use __del__ as deterministic resource cleanup.")
print("9️⃣ ❌ Don't overuse metaclasses when simpler tools work.")
print("🔟 ❌ Don't implement protocols that don't match the object's semantics.")


# ============================================================
# 🧠 53 — Object Model Architecture
# ============================================================

print("\n" + "=" * 90)
print("🧠 PYTHON OBJECT MODEL MASTER ARCHITECTURE")
print("=" * 90)

print(
    """
🌍 EVERYTHING IS OBJECT
          │
          ▼
       📦 OBJECT
      ┌───┼──────────────┐
      ▼   ▼              ▼
     🆔  🧬             💎
  identity type          value/state
          │
          ▼
     🔗 REFERENCES
          │
          ▼
     🗃️ NAMESPACES
          │
          ├── module
          ├── function
          ├── class
          └── instance

🏛️ CLASS
   ↓
🧬 METACLASS
   ↓
🏗️ CLASS CREATION

👤 INSTANCE
   ↓
type.__call__
   ↓
__new__
   ↓
__init__

🔍 ATTRIBUTE LOOKUP
   ↓
data descriptor
   ↓
instance namespace
   ↓
non-data descriptor/class/MRO
   ↓
__getattr__

🧩 PROTOCOLS
   ├── 🧮 Numeric
   ├── 📦 Container
   ├── 🔄 Iteration
   ├── 🔗 Context
   └── ⚡ Async

♻️ LIFETIME
   ├── reachability
   ├── CPython refcount
   └── cyclic GC
"""
)


# ============================================================
# 🎯 54 — Checklist
# ============================================================

checklist = [
    "🌍 Everything is an object",
    "📦 Object",
    "🆔 Identity",
    "🧬 Type",
    "💎 Value/state",
    "🔗 Name vs object",
    "🗃️ Namespace",
    "id()",
    "type()",
    "is",
    "==",
    "🔗 Aliasing",
    "📋 Assignment vs copying",
    "🧬 Mutability",
    "📦 Container references",
    "__new__",
    "__init__",
    "♻️ Object lifetime",
    "🧹 Garbage collection",
    "🔢 CPython refcount",
    "🔄 Reference cycles",
    "gc",
    "🏛️ Class objects",
    "🧬 type",
    "🧭 MRO",
    "🔍 Attribute lookup",
    "📚 Instance namespace",
    "🏛️ Class namespace",
    "🔗 Inheritance",
    "🪄 Descriptors",
    "__get__",
    "__set__",
    "__delete__",
    "__set_name__",
    "🏷️ Data descriptors",
    "🧩 Non-data descriptors",
    "📞 Bound methods",
    "__slots__",
    "__class__",
    "__dict__",
    "__getattribute__",
    "__getattr__",
    "__setattr__",
    "__delattr__",
    "__prepare__",
    "Metaclass __new__",
    "Metaclass __init__",
    "Metaclass",
    "__init_subclass__",
    "__class_getitem__",
    "isinstance",
    "issubclass",
    "__instancecheck__",
    "__subclasscheck__",
    "🔄 Iteration protocol",
    "🔗 Context protocol",
    "⚡ Async protocols",
    "🧮 Numeric protocol",
    "📦 Container protocol",
    "🔢 Hash/equality contract",
    "♻️ Interning awareness",
    "🧠 None singleton",
    "🧱 NotImplemented",
    "🧪 Ellipsis",
    "🔍 inspect",
    "🧪 weakref",
    "🏗️ Production object design",
    "🧪 Prediction",
]

print("\n🎯 OBJECT MODEL CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 90)
print("🚀 Python Object Model practice completed successfully!")
print("=" * 90)
