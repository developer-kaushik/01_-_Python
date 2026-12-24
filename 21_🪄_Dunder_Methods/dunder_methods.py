"""
🪄 Python Dunder Methods — Complete Practice
============================================

Covers:
🧠 Python data model
🏗️ __new__
⚙️ __init__
⚠️ __del__ awareness
👀 __repr__
🖨️ __str__
🎨 __format__
💾 __bytes__
✅ __bool__
📏 __len__
🔢 __hash__
⚖️ __eq__ / __ne__
📊 Rich comparisons
🧮 Arithmetic dunders
🔁 Reflected operators
➕ In-place operators
📦 __getitem__
📝 __setitem__
🗑️ __delitem__
🔎 __contains__
🔄 __iter__
🌀 __next__
↩️ __reversed__
🔑 __missing__
📞 __call__
🔗 __enter__ / __exit__
⚡ __aenter__ / __aexit__
🔎 __getattr__
🔬 __getattribute__
🏷️ __setattr__
🗑️ __delattr__
🔍 __dir__
📦 __slots__
🗃️ __dict__
🏷️ __class_getitem__
🧪 __instancecheck__
🧪 __subclasscheck__
🧭 __mro__
🏗️ __init_subclass__
🏷️ __set_name__
🔗 descriptor __get__
📝 descriptor __set__
🗑️ descriptor __delete__
🏗️ metaclass __prepare__
🔄 __aiter__ / __anext__
⏳ __await__
🧠 NotImplemented
🔎 Special-method lookup
⚠️ Common mistakes
🧪 Prediction practice
🏗️ Production design
"""

from __future__ import annotations

import asyncio
import math
from collections.abc import Iterator


# ============================================================
# 🧠 01 — Python Data Model
# ============================================================

print("🪄 Python Dunder Methods")
print("=" * 85)

print(
    """
🐍 Python syntax often talks to objects through protocols.

len(obj)      → __len__
str(obj)      → __str__
repr(obj)     → __repr__
obj + other   → __add__
obj[i]        → __getitem__
x in obj      → __contains__ / iteration fallback
for x in obj  → __iter__ / iterator protocol
obj()         → __call__
with obj      → __enter__ / __exit__
async with    → __aenter__ / __aexit__
"""
)


# ============================================================
# 🏗️ 02 — __new__ + __init__
# ============================================================

class CreationDemo:

    def __new__(cls, value):
        print("🏗️ __new__ → creating object")
        instance = super().__new__(cls)
        return instance

    def __init__(self, value):
        print("⚙️ __init__ → initializing object")
        self.value = value


print("\n🏗️ __NEW__ + __INIT__")

creation = CreationDemo(10)

print(
    f"📦 creation.value → "
    f"{creation.value}"
)


# ============================================================
# 👀 03 — __repr__ + __str__
# ============================================================

class User:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return (
            f"User("
            f"name={self.name!r}, "
            f"age={self.age!r}"
            f")"
        )

    def __str__(self):
        return (
            f"👤 {self.name} "
            f"({self.age})"
        )


user = User("Kaushik", 25)

print("\n👀 __REPR__ + __STR__")

print(f"str(user)  → {str(user)}")
print(f"repr(user) → {repr(user)}")
print(f"print(user) → {user}")


# ============================================================
# 🎨 04 — __format__
# ============================================================

class Money:

    def __init__(self, amount, currency="INR"):
        self.amount = amount
        self.currency = currency

    def __format__(self, spec):
        formatted = format(
            self.amount,
            spec,
        )

        return (
            f"{self.currency} {formatted}"
        )


money = Money(1234.5)

print("\n🎨 __FORMAT__")

print(f"{money:.2f}")


# ============================================================
# 💾 05 — __bytes__
# ============================================================

class Packet:

    def __init__(self, payload):
        self.payload = payload

    def __bytes__(self):
        return self.payload.encode(
            "utf-8"
        )


packet = Packet("Python")

print("\n💾 __BYTES__")

print(
    f"bytes(packet) → "
    f"{bytes(packet)}"
)


# ============================================================
# ✅ 06 — __bool__
# ============================================================

class Account:

    def __init__(self, active):
        self.active = active

    def __bool__(self):
        return self.active


print("\n✅ __BOOL__")

active_account = Account(True)
inactive_account = Account(False)

print(
    f"bool(active_account) → "
    f"{bool(active_account)}"
)

print(
    f"bool(inactive_account) → "
    f"{bool(inactive_account)}"
)


# ============================================================
# 📏 07 — __len__
# ============================================================

class Team:

    def __init__(self, members):
        self.members = list(members)

    def __len__(self):
        return len(self.members)


team = Team(
    [
        "A",
        "B",
        "C",
    ]
)

print("\n📏 __LEN__")

print(f"len(team) → {len(team)}")


# ============================================================
# 🔢 08 — __hash__ + __eq__
# ============================================================

class UserKey:

    __slots__ = (
        "user_id",
        "name",
    )

    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name

    def __repr__(self):
        return (
            f"UserKey("
            f"user_id={self.user_id!r}, "
            f"name={self.name!r}"
            f")"
        )

    def __eq__(self, other):
        if not isinstance(other, UserKey):
            return NotImplemented

        return self.user_id == other.user_id

    def __hash__(self):
        return hash(self.user_id)


key_a = UserKey(1, "Kaushik")
key_b = UserKey(1, "Different Name")

print("\n🔢 __HASH__ + __EQ__")

print(f"key_a == key_b → {key_a == key_b}")
print(f"hash(key_a) → {hash(key_a)}")
print(f"hash(key_b) → {hash(key_b)}")

user_set = {key_a, key_b}

print(
    f"🧺 set → {user_set}"
)


# ============================================================
# ⚖️ 09 — Rich Comparisons
# ============================================================

class Score:

    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value == other.value

    def __lt__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value < other.value

    def __le__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value <= other.value

    def __gt__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value > other.value

    def __ge__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value >= other.value


score_a = Score(80)
score_b = Score(90)

print("\n⚖️ RICH COMPARISONS")

print(f"a == b → {score_a == score_b}")
print(f"a < b  → {score_a < score_b}")
print(f"a <= b → {score_a <= score_b}")
print(f"a > b  → {score_a > score_b}")
print(f"a >= b → {score_a >= score_b}")


# ============================================================
# 🧮 10 — Arithmetic __add__ / __sub__ / __mul__
# ============================================================

class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return (
            f"Vector("
            f"x={self.x}, "
            f"y={self.y}"
            f")"
        )

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            self.x + other.x,
            self.y + other.y,
        )

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            self.x - other.x,
            self.y - other.y,
        )

    def __mul__(self, scalar):
        if not isinstance(
            scalar,
            (int, float),
        ):
            return NotImplemented

        return Vector(
            self.x * scalar,
            self.y * scalar,
        )


v1 = Vector(10, 20)
v2 = Vector(3, 5)

print("\n🧮 ARITHMETIC DUNDERS")

print(f"v1 + v2 → {v1 + v2}")
print(f"v1 - v2 → {v1 - v2}")
print(f"v1 * 2  → {v1 * 2}")


# ============================================================
# 🔁 11 — Reflected __radd__ / __rmul__
# ============================================================

class MoneyValue:

    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        if isinstance(other, MoneyValue):
            return MoneyValue(
                self.amount + other.amount
            )

        if isinstance(other, (int, float)):
            return MoneyValue(
                self.amount + other
            )

        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return MoneyValue(
                self.amount * other
            )

        return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    def __repr__(self):
        return (
            f"MoneyValue("
            f"{self.amount}"
            f")"
        )


value = MoneyValue(100)

print("\n🔁 REFLECTED OPERATORS")

print(f"value + 50 → {value + 50}")
print(f"50 + value → {50 + value}")
print(f"value * 3  → {value * 3}")
print(f"3 * value  → {3 * value}")


# ============================================================
# ➕ 12 — In-Place __iadd__
# ============================================================

class Counter:

    def __init__(self, value=0):
        self.value = value

    def __iadd__(self, amount):
        self.value += amount
        return self

    def __repr__(self):
        return (
            f"Counter("
            f"{self.value}"
            f")"
        )


counter = Counter(10)

print("\n➕ IN-PLACE __IADD__")

counter += 5

print(f"counter → {counter}")


# ============================================================
# ➖ 13 — Unary Dunders
# ============================================================

class Number:

    def __init__(self, value):
        self.value = value

    def __neg__(self):
        return Number(-self.value)

    def __pos__(self):
        return Number(+self.value)

    def __abs__(self):
        return abs(self.value)

    def __invert__(self):
        return ~self.value

    def __repr__(self):
        return (
            f"Number("
            f"{self.value}"
            f")"
        )


number = Number(-10)

print("\n➖ UNARY DUNDERS")

print(f"-number → {-number}")
print(f"+number → {+number}")
print(f"abs(number) → {abs(number)}")
print(f"~number → {~number}")


# ============================================================
# 📦 14 — __getitem__ / __setitem__ / __delitem__
# ============================================================

class Collection:

    def __init__(self, values):
        self.values = list(values)

    def __getitem__(self, key):
        return self.values[key]

    def __setitem__(self, key, value):
        self.values[key] = value

    def __delitem__(self, key):
        del self.values[key]

    def __len__(self):
        return len(self.values)

    def __repr__(self):
        return (
            f"Collection({self.values!r})"
        )


collection = Collection(
    [10, 20, 30]
)

print("\n📦 ITEM PROTOCOL")

print(f"collection[0] → {collection[0]}")

collection[1] = 99

print(f"After set → {collection}")

del collection[0]

print(f"After del → {collection}")


# ============================================================
# 🔎 15 — __contains__
# ============================================================

class PermissionSet:

    def __init__(self, permissions):
        self.permissions = set(
            permissions
        )

    def __contains__(self, permission):
        return permission in self.permissions


permissions = PermissionSet(
    [
        "read",
        "write",
    ]
)

print("\n🔎 __CONTAINS__")

print(f"'read' in permissions → {'read' in permissions}")
print(f"'admin' in permissions → {'admin' in permissions}")


# ============================================================
# 🔄 16 — __iter__
# ============================================================

class Users:

    def __init__(self, names):
        self.names = list(names)

    def __iter__(self):
        return iter(self.names)


users = Users(
    [
        "Kaushik",
        "Alex",
        "Sam",
    ]
)

print("\n🔄 __ITER__")

for name in users:
    print(f"👤 {name}")


# ============================================================
# 🌀 17 — __next__ + Iterator Protocol
# ============================================================

class CountUpTo:

    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self) -> Iterator[int]:
        return self

    def __next__(self) -> int:
        if self.current > self.limit:
            raise StopIteration

        value = self.current

        self.current += 1

        return value


count_up = CountUpTo(3)

print("\n🌀 __NEXT__")

for value in count_up:
    print(f"🔢 {value}")


# ============================================================
# ↩️ 18 — __reversed__
# ============================================================

class Numbers:

    def __init__(self, values):
        self.values = list(values)

    def __reversed__(self):
        return iter(
            self.values[::-1]
        )


numbers = Numbers(
    [1, 2, 3, 4]
)

print("\n↩️ __REVERSED__")

print(
    f"reversed(numbers) → "
    f"{list(reversed(numbers))}"
)


# ============================================================
# 🔑 19 — __missing__
# ============================================================

class DefaultUserDict(dict):

    def __missing__(self, key):
        return "👤 Guest"


default_users = DefaultUserDict(
    {
        "admin": "Kaushik",
    }
)

print("\n🔑 __MISSING__")

print(
    f"admin → {default_users['admin']}"
)

print(
    f"unknown → {default_users['unknown']}"
)


# ============================================================
# 📞 20 — __call__
# ============================================================

class Multiplier:

    def __init__(self, factor):
        self.factor = factor

    def __call__(self, value):
        return value * self.factor


double = Multiplier(2)

print("\n📞 __CALL__")

print(f"double(10) → {double(10)}")


# ============================================================
# 🔗 21 — __enter__ / __exit__
# ============================================================

class ManagedResource:

    def __enter__(self):
        print("🔓 Resource acquired")
        return self

    def work(self):
        print("⚙️ Resource working")

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🧹 Resource released")
        return False


print("\n🔗 __ENTER__ / __EXIT__")

with ManagedResource() as resource:
    resource.work()


# ============================================================
# 🚨 22 — __exit__ Exception Visibility
# ============================================================

class ErrorAwareContext:

    def __enter__(self):
        print("🔓 Enter")
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print(
            f"🚨 exc_type → "
            f"{getattr(exc_type, '__name__', None)}"
        )

        print(
            f"💬 exc_value → "
            f"{exc_value}"
        )

        return False


print("\n🚨 __EXIT__ EXCEPTION DATA")

try:
    with ErrorAwareContext():
        raise ValueError(
            "Demo failure"
        )

except ValueError:
    print("✅ Exception propagated")


# ============================================================
# 🔎 23 — __getattr__
# ============================================================

class Config:

    def __init__(self):
        self.timeout = 30

    def __getattr__(self, name):
        return (
            f"⚙️ Missing attribute: {name}"
        )


config = Config()

print("\n🔎 __GETATTR__")

print(
    f"config.timeout → "
    f"{config.timeout}"
)

print(
    f"config.mode → "
    f"{config.mode}"
)


# ============================================================
# 🔬 24 — __getattribute__
# ============================================================

class TracedObject:

    def __init__(self):
        self.value = 42

    def __getattribute__(self, name):
        print(
            f"🔬 Attribute access → {name}"
        )

        return object.__getattribute__(
            self,
            name,
        )


traced = TracedObject()

print("\n🔬 __GETATTRIBUTE__")

print(
    f"value → {traced.value}"
)


# ============================================================
# 🏷️ 25 — __setattr__
# ============================================================

class Tracked:

    def __setattr__(self, name, value):
        print(
            f"🏷️ SET {name} = {value!r}"
        )

        object.__setattr__(
            self,
            name,
            value,
        )


tracked = Tracked()

print("\n🏷️ __SETATTR__")

tracked.name = "Kaushik"


# ============================================================
# 🗑️ 26 — __delattr__
# ============================================================

class Deletable:

    def __init__(self):
        self.value = 10

    def __delattr__(self, name):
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
# 🔍 27 — __dir__
# ============================================================

class API:

    def get(self):
        pass

    def post(self):
        pass

    def __dir__(self):
        return [
            "get",
            "post",
            "delete",
        ]


api = API()

print("\n🔍 __DIR__")

print(f"dir(api) → {dir(api)}")


# ============================================================
# 📦 28 — __slots__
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
    point.z = 30
except AttributeError as error:
    print(
        f"⚠️ Restricted attribute → {error}"
    )


# ============================================================
# 🗃️ 29 — __dict__
# ============================================================

class Profile:

    def __init__(self, name):
        self.name = name
        self.active = True


profile = Profile("Kaushik")

print("\n🗃️ __DICT__")

print(
    f"profile.__dict__ → "
    f"{profile.__dict__}"
)

print(
    f"profile.__class__ → "
    f"{profile.__class__.__name__}"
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
            f"📦 {cls.__name__}"
            f"[{getattr(item, '__name__', item)}]"
        )


print("\n🏷️ __CLASS_GETITEM__")

print(
    f"Box[int] → "
    f"{Box[int]}"
)


# ============================================================
# 🧪 31 — __instancecheck__ / __subclasscheck__
# ============================================================

class Meta(type):

    def __instancecheck__(
        cls,
        instance,
    ):
        return getattr(
            instance,
            "is_special",
            False,
        )

    def __subclasscheck__(
        cls,
        subclass,
    ):
        return getattr(
            subclass,
            "is_special_class",
            False,
        )


class Special(metaclass=Meta):
    pass


class SpecialObject:

    is_special = True


class SpecialChild:

    is_special_class = True


print("\n🧪 __INSTANCECHECK__ / __SUBCLASSCHECK__")

print(
    f"isinstance(SpecialObject(), Special) → "
    f"{isinstance(SpecialObject(), Special)}"
)

print(
    f"issubclass(SpecialChild, Special) → "
    f"{issubclass(SpecialChild, Special)}"
)


# ============================================================
# 🧭 32 — __mro__
# ============================================================

class A:
    pass


class B(A):
    pass


class C(B):
    pass


print("\n🧭 __MRO__")

print(
    "C.__mro__ →",
    C.__mro__,
)


# ============================================================
# 🏗️ 33 — __init_subclass__
# ============================================================

class PluginBase:

    registered = []

    def __init_subclass__(
        cls,
        **kwargs,
    ):
        super().__init_subclass__(
            **kwargs
        )

        PluginBase.registered.append(
            cls.__name__
        )


class PaymentPlugin(PluginBase):
    pass


class SearchPlugin(PluginBase):
    pass


print("\n🏗️ __INIT_SUBCLASS__")

print(
    f"Registered → "
    f"{PluginBase.registered}"
)


# ============================================================
# 🏷️ 34 — Descriptor __set_name__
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

print("\n🏷️ DESCRIPTOR PROTOCOL")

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
# 🏗️ 35 — Metaclass __prepare__
# ============================================================

class LoggingMeta(type):

    @classmethod
    def __prepare__(
        mcls,
        name,
        bases,
        **kwargs,
    ):
        print(
            f"🏗️ __prepare__ → {name}"
        )

        return {}


class PreparedClass(
    metaclass=LoggingMeta
):
    value = 10


print("\n🏗️ __PREPARE__")

print(
    f"PreparedClass.value → "
    f"{PreparedClass.value}"
)


# ============================================================
# 🔄 36 — __aiter__ / __anext__
# ============================================================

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

        await asyncio.sleep(0)

        return self.current


async def async_iteration_demo():
    results = []

    async for value in AsyncCounter(3):
        results.append(value)

    return results


print("\n🔄 __AITER__ / __ANEXT__")

print(
    f"Async values → "
    f"{asyncio.run(async_iteration_demo())}"
)


# ============================================================
# ⚡ 37 — __aenter__ / __aexit__
# ============================================================

class AsyncResource:

    async def __aenter__(self):
        print("🔓 Async acquire")
        await asyncio.sleep(0)
        return self

    async def work(self):
        print("⚙️ Async work")
        await asyncio.sleep(0)

    async def __aexit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🧹 Async release")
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
# ⏳ 38 — __await__
# ============================================================

class ReadyValue:

    def __init__(self, value):
        self.value = value

    def __await__(self):
        async def produce():
            return self.value

        return produce().__await__()


async def await_demo():
    return await ReadyValue(
        "✅ awaited value"
    )


print("\n⏳ __AWAIT__")

print(
    asyncio.run(await_demo())
)


# ============================================================
# 🧠 39 — Special Method Lookup
# ============================================================

class LookupDemo:

    def __len__(self):
        return 10


lookup = LookupDemo()

lookup.__len__ = lambda: 999

print("\n🧠 SPECIAL METHOD LOOKUP")

print(
    "lookup.__len__() →",
    lookup.__len__(),
)

print(
    "len(lookup) →",
    len(lookup),
)

print(
    "💡 Special operations generally use type-level special-method "
    "lookup rather than ordinary instance attribute lookup."
)


# ============================================================
# 🧠 40 — NotImplemented
# ============================================================

class OnlyIntegers:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        if not isinstance(
            other,
            OnlyIntegers,
        ):
            return NotImplemented

        return OnlyIntegers(
            self.value + other.value
        )

    def __repr__(self):
        return (
            f"OnlyIntegers("
            f"{self.value}"
            f")"
        )


a = OnlyIntegers(10)
b = OnlyIntegers(20)

print("\n🧠 NOTIMPLEMENTED")

print(f"a + b → {a + b}")

print(
    "✅ Returning NotImplemented tells Python "
    "that this operand combination isn't handled here."
)

print(
    "⚠️ NotImplemented is different from NotImplementedError."
)


# ============================================================
# ⚠️ 41 — __del__ Awareness
# ============================================================

class FinalizerAware:

    def __del__(self):
        print(
            "⚠️ __del__ finalizer may run "
            "at implementation-dependent times."
        )


print("\n⚠️ __DEL__ AWARENESS")

print(
    "🧹 Prefer context managers or explicit cleanup "
    "for deterministic resource management."
)

finalizer_demo = FinalizerAware()

del finalizer_demo


# ============================================================
# 🏗️ 42 — Production Money Type
# ============================================================

class ProductionMoney:

    __slots__ = (
        "amount",
        "currency",
    )

    def __init__(
        self,
        amount: float,
        currency: str = "INR",
    ):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return (
            f"ProductionMoney("
            f"amount={self.amount!r}, "
            f"currency={self.currency!r}"
            f")"
        )

    def __eq__(self, other):
        if not isinstance(
            other,
            ProductionMoney,
        ):
            return NotImplemented

        return (
            self.amount == other.amount
            and self.currency == other.currency
        )

    def __add__(self, other):
        if not isinstance(
            other,
            ProductionMoney,
        ):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError(
                "Currency mismatch"
            )

        return ProductionMoney(
            self.amount + other.amount,
            self.currency,
        )


money_a = ProductionMoney(
    100,
    "INR",
)

money_b = ProductionMoney(
    250,
    "INR",
)

print("\n🏗️ PRODUCTION VALUE OBJECT")

print(
    f"money_a + money_b → "
    f"{money_a + money_b}"
)

print(
    f"money_a == money_b → "
    f"{money_a == money_b}"
)


# ============================================================
# 🧪 43 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

class PredictionContext:

    def __enter__(self):
        print("A")
        return self

    def __exit__(
        self,
        *args,
    ):
        print("B")


with PredictionContext():
    print("C")


class CallableThing:

    def __call__(self):
        return "D"


print(
    CallableThing()()
)


class ReprThing:

    def __repr__(self):
        return "REPR"

    def __str__(self):
        return "STR"


thing = ReprThing()

print(str(thing))
print(repr(thing))


# ============================================================
# ⚠️ 44 — Common Mistakes
# ============================================================

print("\n⚠️ COMMON MISTAKES")

print("1️⃣ ❌ Returning a value from __init__.")
print("2️⃣ ❌ Using __del__ for critical deterministic cleanup.")
print("3️⃣ ❌ Breaking equality/hash contract.")
print("4️⃣ ❌ Returning False instead of NotImplemented for unsupported operands.")
print("5️⃣ ❌ Recursive __getattribute__ implementation.")
print("6️⃣ ❌ Assuming instance-assigned __len__ changes len(obj).")
print("7️⃣ ❌ Implementing too many dunders without semantic need.")
print("8️⃣ ❌ Returning a non-None value from __exit__ unintentionally.")
print("9️⃣ ❌ Forgetting StopIteration / StopAsyncIteration.")
print("🔟 ❌ Making async resources use only sync context protocols.")


# ============================================================
# 🧠 45 — Dunder Categories
# ============================================================

print("\n🧠 DUNDER CATEGORIES")

print(
    """
🏗️ Creation:
   __new__, __init__

👀 Representation:
   __repr__, __str__, __format__, __bytes__

✅ Truth/size:
   __bool__, __len__

⚖️ Comparison:
   __eq__, __lt__, __le__, __gt__, __ge__

🧮 Numeric:
   __add__, __sub__, __mul__, __truediv__, ...

🔁 Reflected/in-place:
   __radd__, __rmul__, __iadd__, ...

📦 Container:
   __getitem__, __setitem__, __delitem__
   __contains__

🔄 Iteration:
   __iter__, __next__, __reversed__

📞 Callable:
   __call__

🔗 Context:
   __enter__, __exit__
   __aenter__, __aexit__

🔎 Attributes:
   __getattr__, __getattribute__
   __setattr__, __delattr__, __dir__

🏷️ Class/meta:
   __init_subclass__, __class_getitem__
   __prepare__

🔬 Descriptor:
   __set_name__, __get__, __set__, __delete__

⚡ Async:
   __aiter__, __anext__, __await__
"""
)


# ============================================================
# 🎯 46 — Checklist
# ============================================================

checklist = [
    "🧠 Python Data Model",
    "__new__",
    "__init__",
    "__del__ awareness",
    "__repr__",
    "__str__",
    "__format__",
    "__bytes__",
    "__bool__",
    "__len__",
    "__hash__",
    "__eq__ / comparisons",
    "Arithmetic dunders",
    "Reflected operators",
    "In-place operators",
    "__getitem__",
    "__setitem__",
    "__delitem__",
    "__contains__",
    "__iter__",
    "__next__",
    "__reversed__",
    "__missing__",
    "__call__",
    "__enter__ / __exit__",
    "__aenter__ / __aexit__",
    "__getattr__",
    "__getattribute__",
    "__setattr__",
    "__delattr__",
    "__dir__",
    "__slots__",
    "__dict__",
    "__class_getitem__",
    "__instancecheck__",
    "__subclasscheck__",
    "__mro__",
    "__init_subclass__",
    "__set_name__",
    "__get__",
    "__set__",
    "__delete__",
    "__prepare__",
    "__aiter__",
    "__anext__",
    "__await__",
    "NotImplemented",
    "Special method lookup",
    "Protocol design",
    "Production value objects",
    "Prediction practice",
]

print("\n🎯 DUNDER CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 85)
print("🚀 Python Dunder Methods practice completed successfully!")
print("=" * 85)
