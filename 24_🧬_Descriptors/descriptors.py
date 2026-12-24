"""
🧬 Python Descriptors — Complete Practice
=========================================

Covers:
🧠 Descriptor basics
__get__
__set__
__delete__
__set_name__
🏛️ Class access
👤 Instance access
🏷️ Data descriptors
🧩 Non-data descriptors
🧠 Lookup precedence
📚 Instance __dict__
📞 Function descriptors / bound methods
🪄 property
🏛️ classmethod
🏛️ staticmethod
✅ Validation descriptors
🔤 Type validation
📏 Range validation
📝 Required strings
💾 Private storage
🧠 Generic fields
🗄️ ORM-style columns
🧾 Schema metadata
🧠 Lazy values
💾 Cached descriptors
🔐 Read-only
🔒 Write-once
🧬 Descriptor inheritance
🏭 Descriptor factories
🪄 Descriptor + decorator concepts
🧠 __getattribute__
🛠️ __getattr__
⚠️ Recursion pitfalls
🔍 Introspection
🧪 weakref cache awareness
📊 Performance awareness
🏗️ Production design
🧪 Prediction practice
⚠️ Common mistakes
"""

from __future__ import annotations

import asyncio
import time
import weakref
from functools import wraps
from typing import Any


# ============================================================
# 🧠 01 — Descriptor Introduction
# ============================================================

print("🧬 Python Descriptors")
print("=" * 90)

print(
    """
🧬 Descriptor = object that controls attribute access.

Main hooks:
📖 __get__
📝 __set__
🗑️ __delete__
🏷️ __set_name__

Important:
The descriptor is normally stored on the CLASS/MRO.
""")


# ============================================================
# 🧩 02 — Basic Descriptor
# ============================================================

class SimpleDescriptor:

    def __get__(
        self,
        instance,
        owner=None,
    ):
        print(
            f"📖 __get__ | "
            f"instance={instance!r} | "
            f"owner={getattr(owner, '__name__', owner)}"
        )

        return "📦 descriptor value"


class BasicUser:
    name = SimpleDescriptor()


basic_user = BasicUser()

print("\n🧩 BASIC DESCRIPTOR")

print(
    f"BasicUser.name → "
    f"{BasicUser.name}"
)

print(
    f"basic_user.name → "
    f"{basic_user.name}"
)


# ============================================================
# 📝 03 — __set__ and __delete__
# ============================================================

class ManagedField:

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
        print(
            f"📝 SET {self.name} = {value!r}"
        )

        instance.__dict__[
            self.name
        ] = value

    def __delete__(
        self,
        instance,
    ):
        print(
            f"🗑️ DELETE {self.name}"
        )

        instance.__dict__.pop(
            self.name,
            None,
        )


class Account:

    balance = ManagedField()


account = Account()

print("\n📝 __SET__ / 🗑️ __DELETE__")

account.balance = 100

print(
    f"account.balance → "
    f"{account.balance}"
)

del account.balance

print(
    f"account.balance after delete → "
    f"{account.balance}"
)


# ============================================================
# 🏷️ 04 — __set_name__
# ============================================================

class NamedField:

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

        return instance.__dict__.get(
            self.private_name
        )

    def __set__(
        self,
        instance,
        value,
    ):
        instance.__dict__[
            self.private_name
        ] = value


class Profile:

    name = NamedField()
    email = NamedField()


profile = Profile()

profile.name = "Kaushik"
profile.email = "kaushik@example.com"

print("\n🏷️ __SET_NAME__")

print(
    f"Profile.name.public_name → "
    f"{Profile.__dict__['name'].public_name}"
)

print(
    f"Profile.name.private_name → "
    f"{Profile.__dict__['name'].private_name}"
)

print(
    f"profile.__dict__ → "
    f"{profile.__dict__}"
)


# ============================================================
# 🏷️ 05 — Class Access vs Instance Access
# ============================================================

print("\n🏷️ CLASS vs 👤 INSTANCE")

print(
    f"Profile.name → "
    f"{Profile.name}"
)

print(
    f"profile.name → "
    f"{profile.name}"
)


# ============================================================
# 🏷️ 06 — Data Descriptor Precedence
# ============================================================

class DataDescriptor:

    def __get__(
        self,
        instance,
        owner=None,
    ):
        if instance is None:
            return self

        return "🧬 data descriptor"

    def __set__(
        self,
        instance,
        value,
    ):
        instance.__dict__["value"] = value


class DataDemo:
    value = DataDescriptor()


data_demo = DataDemo()

data_demo.__dict__["value"] = (
    "📚 instance dictionary"
)

print("\n🏷️ DATA DESCRIPTOR PRECEDENCE")

print(
    f"data_demo.value → "
    f"{data_demo.value}"
)

print(
    "🧠 Data descriptor wins before instance __dict__."
)


# ============================================================
# 🧩 07 — Non-Data Descriptor
# ============================================================

class NonDataDescriptor:

    def __get__(
        self,
        instance,
        owner=None,
    ):
        if instance is None:
            return self

        return "🧩 non-data descriptor"


class NonDataDemo:

    value = NonDataDescriptor()


non_data_demo = NonDataDemo()

non_data_demo.__dict__["value"] = (
    "📚 instance dictionary wins"
)

print("\n🧩 NON-DATA DESCRIPTOR")

print(
    f"non_data_demo.value → "
    f"{non_data_demo.value}"
)

print(
    "🧠 Instance __dict__ can override a non-data descriptor."
)


# ============================================================
# 🔎 08 — Lookup Precedence
# ============================================================

print("\n🔎 LOOKUP PRECEDENCE")

print(
    """
Simplified:

obj.attr
   ↓
🏷️ data descriptor?
   ↓ no
📚 instance __dict__?
   ↓ no
🧩 non-data descriptor / class attr
   ↓
🛠️ __getattr__ fallback
"""
)


# ============================================================
# 📞 09 — Function Descriptor / Bound Method
# ============================================================

class Greeter:

    def greet(
        self,
        name,
    ):
        return f"👋 Hello {name}"


greeter = Greeter()

print("\n📞 FUNCTION DESCRIPTOR")

print(
    f"Greeter.greet → "
    f"{Greeter.greet}"
)

bound = greeter.greet

print(
    f"greeter.greet → "
    f"{bound}"
)

print(
    f"bound('Kaushik') → "
    f"{bound('Kaushik')}"
)

print(
    f"bound type → "
    f"{type(bound).__name__}"
)


# ============================================================
# 🪄 10 — property
# ============================================================

class User:

    def __init__(
        self,
        name,
    ):
        self._name = name

    @property
    def name(self):
        return self._name


user = User("Kaushik")

print("\n🪄 PROPERTY")

print(
    f"user.name → "
    f"{user.name}"
)

print(
    f"type(User.__dict__['name']) → "
    f"{type(User.__dict__['name']).__name__}"
)


# ============================================================
# 🏛️ 11 — classmethod / staticmethod
# ============================================================

class MathTools:

    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def identity(cls):
        return cls.__name__


print("\n🏛️ CLASSMETHOD / STATICMETHOD")

print(
    f"MathTools.add(10, 20) → "
    f"{MathTools.add(10, 20)}"
)

print(
    f"MathTools.identity() → "
    f"{MathTools.identity()}"
)

print(
    f"staticmethod object → "
    f"{type(MathTools.__dict__['add']).__name__}"
)

print(
    f"classmethod object → "
    f"{type(MathTools.__dict__['identity']).__name__}"
)


# ============================================================
# ✅ 12 — Validation Descriptor
# ============================================================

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
                f"❌ {self.name} must be positive"
            )

        instance.__dict__[
            self.name
        ] = value


class Product:

    price = Positive()


product = Product()

print("\n✅ POSITIVE VALIDATION")

product.price = 500

print(
    f"product.price → "
    f"{product.price}"
)

try:
    product.price = -1

except ValueError as error:
    print(error)


# ============================================================
# 🔤 13 — Typed Descriptor
# ============================================================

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
                f"❌ {self.name} expects "
                f"{self.expected_type.__name__}"
            )

        instance.__dict__[
            self.name
        ] = value


class TypedUser:

    name = Typed(str)
    age = Typed(int)


typed_user = TypedUser()

print("\n🔤 TYPE VALIDATION")

typed_user.name = "Kaushik"
typed_user.age = 25

print(
    f"name={typed_user.name}, "
    f"age={typed_user.age}"
)

try:
    typed_user.age = "25"

except TypeError as error:
    print(error)


# ============================================================
# 📏 14 — Range Descriptor
# ============================================================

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
                f"❌ {self.name} must be "
                f"between {self.minimum} "
                f"and {self.maximum}"
            )

        instance.__dict__[
            self.name
        ] = value


class Student:

    score = Range(0, 100)


student = Student()

print("\n📏 RANGE VALIDATION")

student.score = 95

print(
    f"score → {student.score}"
)

try:
    student.score = 120

except ValueError as error:
    print(error)


# ============================================================
# 📝 15 — Required String
# ============================================================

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
                f"❌ {self.name} must be str"
            )

        if not value.strip():
            raise ValueError(
                f"❌ {self.name} is required"
            )

        instance.__dict__[
            self.name
        ] = value


class Customer:

    name = RequiredString()


customer = Customer()

print("\n📝 REQUIRED STRING")

customer.name = "Kaushik"

print(
    f"customer.name → "
    f"{customer.name}"
)

try:
    customer.name = "   "

except ValueError as error:
    print(error)


# ============================================================
# 🧠 16 — Generic Field
# ============================================================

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

        return instance.__dict__.get(
            self.private_name
        )

    def __set__(
        self,
        instance,
        value,
    ):
        instance.__dict__[
            self.private_name
        ] = value

    def __delete__(
        self,
        instance,
    ):
        instance.__dict__.pop(
            self.private_name,
            None,
        )


class FieldUser:

    name = Field()
    email = Field()


field_user = FieldUser()

print("\n🧠 GENERIC FIELD")

field_user.name = "Kaushik"
field_user.email = (
    "kaushik@example.com"
)

print(
    f"field_user.__dict__ → "
    f"{field_user.__dict__}"
)


# ============================================================
# 🗄️ 17 — ORM-Style Column
# ============================================================

class Column:

    def __init__(
        self,
        column_type,
        *,
        nullable=True,
        default=None,
    ):
        self.column_type = column_type
        self.nullable = nullable
        self.default = default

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
            self.name,
            self.default,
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
                f"❌ {self.name} cannot be None"
            )

        if (
            value is not None
            and not isinstance(
                value,
                self.column_type,
            )
        ):
            raise TypeError(
                f"❌ {self.name} expects "
                f"{self.column_type.__name__}"
            )

        instance.__dict__[
            self.name
        ] = value


class ORMUser:

    id = Column(
        int,
        nullable=False,
    )

    name = Column(
        str,
        nullable=False,
    )

    age = Column(
        int,
        default=0,
    )


orm_user = ORMUser()

print("\n🗄️ ORM-STYLE COLUMN")

orm_user.id = 1
orm_user.name = "Kaushik"

print(
    f"id={orm_user.id}, "
    f"name={orm_user.name}, "
    f"age={orm_user.age}"
)

try:
    orm_user.id = "1"

except TypeError as error:
    print(error)


# ============================================================
# 🧾 18 — Schema Discovery
# ============================================================

print("\n🧾 SCHEMA DISCOVERY")

for name, member in ORMUser.__dict__.items():

    if isinstance(
        member,
        Column,
    ):
        print(
            f"📌 {name} → "
            f"type={member.column_type.__name__}, "
            f"nullable={member.nullable}, "
            f"default={member.default!r}"
        )


# ============================================================
# 🧠 19 — Lazy Descriptor
# ============================================================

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

        if self.name not in instance.__dict__:
            print(
                f"⚡ Computing {self.name}"
            )

            instance.__dict__[
                self.name
            ] = self.function(
                instance
            )

        return instance.__dict__[
            self.name
        ]


class ExpensiveModel:

    def __init__(
        self,
        number,
    ):
        self.number = number

    @LazyValue
    def doubled(self):
        return self.number * 2


expensive = ExpensiveModel(50)

print("\n🧠 LAZY DESCRIPTOR")

print(
    f"First → {expensive.doubled}"
)

print(
    f"Second → {expensive.doubled}"
)


# ============================================================
# 💾 20 — Cached Descriptor with Decorator
# ============================================================

class cached_field:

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

        cache_name = (
            f"_cached_{self.name}"
        )

        if cache_name not in instance.__dict__:

            instance.__dict__[
                cache_name
            ] = self.function(
                instance
            )

        return instance.__dict__[
            cache_name
        ]


class Calculator:

    def __init__(
        self,
        number,
    ):
        self.number = number

    @cached_field
    def expensive(self):
        print(
            "💾 Expensive computation..."
        )

        return self.number ** 2


calculator = Calculator(12)

print("\n💾 CACHED DESCRIPTOR")

print(
    f"First  → {calculator.expensive}"
)

print(
    f"Second → {calculator.expensive}"
)


# ============================================================
# 🔐 21 — Read Only Descriptor
# ============================================================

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


class AppConfig:

    version = ReadOnly(
        "1.0.0"
    )


config = AppConfig()

print("\n🔐 READ-ONLY")

print(
    f"config.version → "
    f"{config.version}"
)

try:
    config.version = "2.0.0"

except AttributeError as error:
    print(error)


# ============================================================
# 🔒 22 — Write Once Descriptor
# ============================================================

class WriteOnce:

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
        if self.name in instance.__dict__:
            raise AttributeError(
                f"🔒 {self.name} already set"
            )

        instance.__dict__[
            self.name
        ] = value


class Session:

    token = WriteOnce()


session = Session()

print("\n🔒 WRITE ONCE")

session.token = "abc123"

print(
    f"token → {session.token}"
)

try:
    session.token = "xyz999"

except AttributeError as error:
    print(error)


# ============================================================
# 🧬 23 — Descriptor Inheritance
# ============================================================

class BaseModel:

    value = Positive()


class ChildModel(BaseModel):
    pass


child = ChildModel()

print("\n🧬 DESCRIPTOR INHERITANCE")

child.value = 10

print(
    f"child.value → "
    f"{child.value}"
)


# ============================================================
# 🏛️ 24 — Descriptor Override
# ============================================================

class OverrideBase:

    score = Range(0, 100)


class OverrideChild(
    OverrideBase
):

    score = Range(
        50,
        100,
    )


child_override = OverrideChild()

print("\n🏛️ DESCRIPTOR OVERRIDE")

child_override.score = 75

print(
    f"score → "
    f"{child_override.score}"
)

try:
    child_override.score = 20

except ValueError as error:
    print(error)


# ============================================================
# 🏭 25 — Descriptor Factory
# ============================================================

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


class FactoryUser:

    name = typed_field(str)
    age = typed_field(int)


factory_user = FactoryUser()

print("\n🏭 DESCRIPTOR FACTORY")

factory_user.name = "Kaushik"
factory_user.age = 25

print(
    factory_user.name,
    factory_user.age,
)


# ============================================================
# 🪄 26 — Descriptor + Decorator
# ============================================================

class ReadOnlyMethod:

    def __init__(
        self,
        function,
    ):
        self.function = function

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

        return self.function(
            instance
        )


class DecoratorDemo:

    def __init__(
        self,
        value,
    ):
        self.value = value

    @ReadOnlyMethod
    def doubled(self):
        return self.value * 2


decorator_demo = DecoratorDemo(21)

print("\n🪄 DESCRIPTOR + DECORATOR")

print(
    f"doubled → "
    f"{decorator_demo.doubled}"
)


# ============================================================
# 🔬 27 — __getattribute__ Connection
# ============================================================

class Traced:

    field = Field()

    def __getattribute__(
        self,
        name,
    ):
        print(
            f"🔬 GETATTRIBUTE → {name}"
        )

        return object.__getattribute__(
            self,
            name,
        )


traced = Traced()

traced.field = "hello"

print("\n🔬 __GETATTRIBUTE__")

print(
    f"traced.field → "
    f"{traced.field}"
)


# ============================================================
# 🛠️ 28 — __getattr__ Fallback
# ============================================================

class Fallback:

    value = Field()

    def __getattr__(
        self,
        name,
    ):
        return (
            f"🛠️ fallback: {name}"
        )


fallback = Fallback()

print("\n🛠️ __GETATTR__")

fallback.value = 10

print(
    f"fallback.value → "
    f"{fallback.value}"
)

print(
    f"fallback.missing → "
    f"{fallback.missing}"
)


# ============================================================
# ⚠️ 29 — Recursion Pitfall
# ============================================================

class SafeSetattr:

    def __setattr__(
        self,
        name,
        value,
    ):
        print(
            f"🏷️ setting {name}"
        )

        object.__setattr__(
            self,
            name,
            value,
        )


safe = SafeSetattr()

print("\n⚠️ SAFE ATTRIBUTE HOOK")

safe.value = 42

print(
    f"safe.value → "
    f"{safe.value}"
)


# ============================================================
# 🔍 30 — Descriptor Introspection
# ============================================================

print("\n🔍 DESCRIPTOR INTROSPECTION")

descriptor = ORMUser.__dict__["id"]

print(
    f"class → "
    f"{descriptor.__class__.__name__}"
)

print(
    f"name → "
    f"{descriptor.name}"
)

print(
    f"column_type → "
    f"{descriptor.column_type.__name__}"
)


# ============================================================
# 🧪 31 — Weak Reference Cache Awareness
# ============================================================

class WeakCached:

    _cache = weakref.WeakKeyDictionary()

    def __init__(
        self,
        value,
    ):
        self.value = value

    @property
    def computed(self):
        cache = type(self)._cache

        if self not in cache:
            print(
                "🧪 Computing weak-cache value"
            )

            cache[self] = (
                self.value * 10
            )

        return cache[self]

    def __hash__(self):
        return object.__hash__(self)


weak_a = WeakCached(5)

print("\n🧪 WEAKREF CACHE AWARENESS")

print(
    f"weak_a.computed → "
    f"{weak_a.computed}"
)

print(
    f"weak_a.computed → "
    f"{weak_a.computed}"
)

print(
    f"cache size → "
    f"{len(WeakCached._cache)}"
)


# ============================================================
# 📊 32 — Performance Awareness
# ============================================================

class Direct:

    def __init__(
        self,
        value,
    ):
        self.value = value


class DescriptorAccess:

    value = Field()

    def __init__(
        self,
        value,
    ):
        self.value = value


direct = Direct(1)
managed = DescriptorAccess(1)

print("\n📊 PERFORMANCE AWARENESS")

start = time.perf_counter()

total_direct = 0

for _ in range(100_000):
    total_direct += direct.value

direct_elapsed = (
    time.perf_counter()
    - start
)

start = time.perf_counter()

total_managed = 0

for _ in range(100_000):
    total_managed += managed.value

managed_elapsed = (
    time.perf_counter()
    - start
)

print(
    f"direct access     → "
    f"{direct_elapsed:.6f}s"
)

print(
    f"descriptor access → "
    f"{managed_elapsed:.6f}s"
)

print(
    f"totals             → "
    f"{total_direct}, {total_managed}"
)

print(
    "🧠 Descriptor hooks have overhead; "
    "measure before optimizing hot paths."
)


# ============================================================
# 🏗️ 33 — Production Model
# ============================================================

class ProductionUser:

    id = Column(
        int,
        nullable=False,
    )

    name = RequiredString()

    age = Range(
        0,
        120,
    )

    email = Typed(str)

    def __repr__(self):
        return (
            f"ProductionUser("
            f"id={self.id!r}, "
            f"name={self.name!r}, "
            f"age={self.age!r}, "
            f"email={self.email!r}"
            f")"
        )


production_user = ProductionUser()

production_user.id = 1
production_user.name = "Kaushik"
production_user.age = 25
production_user.email = (
    "kaushik@example.com"
)

print("\n🏗️ PRODUCTION MODEL")

print(
    production_user
)


# ============================================================
# 🧪 34 — Descriptor Prediction
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

class PredictionDescriptor:

    def __get__(
        self,
        instance,
        owner=None,
    ):
        if instance is None:
            return "CLASS"

        return "INSTANCE"


class PredictionDataDescriptor(
    PredictionDescriptor
):

    def __set__(
        self,
        instance,
        value,
    ):
        instance.__dict__["value"] = value


class PredictionNonDataDescriptor:

    def __get__(
        self,
        instance,
        owner=None,
    ):
        if instance is None:
            return self

        return "DESCRIPTOR"


class PredictionModel:

    data = PredictionDataDescriptor()
    non_data = PredictionNonDataDescriptor()


prediction = PredictionModel()

prediction.__dict__["data"] = (
    "INSTANCE"
)

prediction.__dict__["non_data"] = (
    "INSTANCE"
)

print(
    f"data → {prediction.data}"
)

print(
    f"non_data → {prediction.non_data}"
)


# ============================================================
# 🧠 35 — Exact Mental Model
# ============================================================

print("\n" + "=" * 90)
print("🧠 DESCRIPTOR MASTER MODEL")
print("=" * 90)

print(
    """
🏛️ CLASS
   │
   └──► 🧬 Descriptor Object
             │
       ┌─────┼─────┐
       ▼     ▼     ▼
    __get__ __set__ __delete__
       │     │     │
       ▼     ▼     ▼
      📖    📝    🗑️

Class creation:
🏷️ __set_name__
      ↓
descriptor knows attribute name

Instance read:
obj.attr
   ↓
🔍 lookup
   ↓
🏷️ data descriptor
   ↓
📖 __get__

Instance write:
obj.attr = value
   ↓
🏷️ data descriptor
   ↓
📝 __set__

Instance delete:
del obj.attr
   ↓
🏷️ descriptor
   ↓
🗑️ __delete__

Class read:
Class.attr
   ↓
__get__(None, Class)

Core precedence:
🥇 data descriptor
🥈 instance __dict__
🥉 non-data descriptor / class attribute
🛠️ __getattr__ fallback
"""
)


# ============================================================
# ⚠️ 36 — Common Mistakes
# ============================================================

print("\n⚠️ COMMON MISTAKES")

print("1️⃣ ❌ Storing the descriptor only on an instance.")
print("2️⃣ ❌ Putting shared per-instance state directly on the descriptor.")
print("3️⃣ ❌ Forgetting instance is None for class access.")
print("4️⃣ ❌ Assuming instance __dict__ always wins.")
print("5️⃣ ❌ Creating recursion inside __getattribute__.")
print("6️⃣ ❌ Using descriptors when a simple property is enough.")
print("7️⃣ ❌ Forgetting __set_name__ for reusable field metadata.")
print("8️⃣ ❌ Ignoring descriptor behavior through inheritance.")
print("9️⃣ ❌ Adding descriptor logic to extremely hot paths without measurement.")
print("🔟 ❌ Hiding too much business logic inside attribute magic.")


# ============================================================
# 🎯 37 — Checklist
# ============================================================

checklist = [
    "🧠 Descriptor basics",
    "__get__",
    "__set__",
    "__delete__",
    "__set_name__",
    "Class access",
    "Instance access",
    "Data descriptor",
    "Non-data descriptor",
    "Lookup precedence",
    "Instance __dict__",
    "Function descriptor",
    "Bound methods",
    "property",
    "classmethod",
    "staticmethod",
    "Positive validation",
    "Typed validation",
    "Range validation",
    "Required string",
    "Private storage",
    "Generic field",
    "ORM column",
    "Schema metadata",
    "Lazy descriptor",
    "Cached descriptor",
    "Read-only descriptor",
    "Write-once descriptor",
    "Controlled mutation",
    "Descriptor inheritance",
    "Descriptor override",
    "Descriptor factory",
    "Descriptor + decorator",
    "__getattribute__",
    "__getattr__",
    "Recursion safety",
    "Introspection",
    "Weak-reference cache awareness",
    "Performance",
    "Production model",
    "Prediction practice",
    "Common mistakes",
]

print("\n🎯 DESCRIPTOR CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 90)
print("🚀 Python Descriptors practice completed successfully!")
print("=" * 90)
