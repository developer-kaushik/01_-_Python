"""
🐍 Python Dataclasses — Deep Dive Runnable Lab

Run:
    python dataclasses.py

Covers:
- @dataclass basics
- generated __init__, __repr__, __eq__
- defaults
- field()
- default_factory
- init=False
- repr=False
- compare=False
- metadata
- __post_init__
- validation
- InitVar
- frozen
- order
- slots
- weakref_slot
- kw_only
- inheritance
- replace / fields / asdict / astuple
- Generic dataclass
- nested dataclasses
- value objects
- DTOs
- Protocol compatibility
- ClassVar
- production order example
"""


from __future__ import annotations

from dataclasses import (
    InitVar,
    asdict,
    astuple,
    dataclass,
    field,
    fields,
    is_dataclass,
    make_dataclass,
    replace,
)

from typing import (
    ClassVar,
    Generic,
    Literal,
    Protocol,
    Self,
    TypeVar,
)

import weakref


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 74)
    print(title)
    print("=" * 74)


def attempt(label: str, func) -> None:
    try:
        result = func()
        print(f"{label}: {result}")
    except Exception as exc:
        print(f"{label}: {type(exc).__name__}: {exc}")


# ============================================================
# 01. BASIC DATACLASS
# ============================================================

@dataclass
class User:
    name: str
    age: int


def basic_dataclass_demo() -> None:
    section("01 🧩 Basic @dataclass")

    user = User("Kaushik", 25)

    print("user:", user)
    print("name:", user.name)
    print("age:", user.age)

    print("is_dataclass(User):", is_dataclass(User))
    print("is_dataclass(user):", is_dataclass(user))


# ============================================================
# 02. GENERATED METHODS
# ============================================================

@dataclass
class Product:
    id: int
    name: str
    price: float


def generated_methods_demo() -> None:
    section("02 🪄 Generated __init__ / __repr__ / __eq__")

    p1 = Product(1, "Laptop", 75000.0)
    p2 = Product(1, "Laptop", 75000.0)

    print("__repr__:", p1)
    print("__eq__:", p1 == p2)

    # Dataclass generated __init__:
    # Product(1, "Laptop", 75000.0)


# ============================================================
# 03. DEFAULT VALUES
# ============================================================

@dataclass
class Account:
    username: str
    active: bool = True
    plan: str = "free"


def defaults_demo() -> None:
    section("03 ⚙️ Default Values")

    a1 = Account("kaushik")
    a2 = Account("aman", active=False, plan="pro")

    print("a1:", a1)
    print("a2:", a2)


# ============================================================
# 04. DEFAULT FACTORY
# ============================================================

@dataclass
class TaskList:
    name: str
    tasks: list[str] = field(default_factory=list)


def default_factory_demo() -> None:
    section("04 🏭 default_factory")

    first = TaskList("first")
    second = TaskList("second")

    first.tasks.append("Learn Python")

    print("first:", first)
    print("second:", second)
    print("same list object?:", first.tasks is second.tasks)


# ============================================================
# 05. FIELD OPTIONS
# ============================================================

@dataclass
class InternalUser:
    username: str
    password: str = field(repr=False)
    last_seen: str = field(
        default="unknown",
        compare=False,
    )


def field_options_demo() -> None:
    section("05 🧰 field() — repr=False + compare=False")

    u1 = InternalUser("kaushik", "secret-1", "10:00")
    u2 = InternalUser("kaushik", "secret-2", "11:00")

    print("repr hides password:", u1)
    print("equality ignores last_seen:", u1 == u2)


# ============================================================
# 06. METADATA
# ============================================================

@dataclass
class DatabaseUser:
    id: int = field(
        metadata={
            "db_column": "user_id",
            "primary_key": True,
        }
    )
    name: str = field(
        metadata={
            "db_column": "user_name",
            "required": True,
        }
    )


def metadata_demo() -> None:
    section("06 🏷️ Field Metadata")

    for info in fields(DatabaseUser):
        print(
            "field:",
            info.name,
            "| type:",
            info.type,
            "| metadata:",
            dict(info.metadata),
        )


# ============================================================
# 07. INIT FALSE + POST INIT
# ============================================================

@dataclass
class NormalizedUser:
    name: str
    normalized_name: str = field(init=False)

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        self.normalized_name = self.name.lower()


def init_false_demo() -> None:
    section("07 🔄 init=False + __post_init__")

    user = NormalizedUser("  Kaushik  ")

    print("name:", user.name)
    print("normalized_name:", user.normalized_name)
    print("object:", user)


# ============================================================
# 08. VALIDATION IN POST INIT
# ============================================================

@dataclass
class ProductWithValidation:
    name: str
    price: float

    def __post_init__(self) -> None:
        self.name = self.name.strip()

        if not self.name:
            raise ValueError("name cannot be empty")

        if self.price < 0:
            raise ValueError("price cannot be negative")


def validation_demo() -> None:
    section("08 🛡️ Validation via __post_init__")

    valid = ProductWithValidation(" Phone ", 50000)
    print("valid:", valid)

    attempt(
        "negative price",
        lambda: ProductWithValidation("Phone", -1),
    )

    attempt(
        "empty name",
        lambda: ProductWithValidation("   ", 100),
    )


# ============================================================
# 09. INITVAR
# ============================================================

@dataclass
class AccountWithPassword:
    username: str
    raw_password: InitVar[str]
    password_hash: str = field(init=False)

    def __post_init__(self, raw_password: str) -> None:
        self.password_hash = f"hash({raw_password})"


def initvar_demo() -> None:
    section("09 🔐 InitVar")

    account = AccountWithPassword("kaushik", "secret")

    print("account:", account)
    print("password_hash:", account.password_hash)

    print(
        "has raw_password field?:",
        any(info.name == "raw_password" for info in fields(AccountWithPassword)),
    )


# ============================================================
# 10. FROZEN
# ============================================================

@dataclass(frozen=True)
class Point:
    x: int
    y: int


def frozen_demo() -> None:
    section("10 🧊 frozen=True")

    point = Point(10, 20)
    print("point:", point)

    attempt(
        "mutate point.x",
        lambda: setattr(point, "x", 100),
    )


# ============================================================
# 11. FROZEN IS NOT DEEP IMMUTABILITY
# ============================================================

@dataclass(frozen=True)
class FrozenContainer:
    items: list[str]


def frozen_deep_demo() -> None:
    section("11 🔒 Frozen ≠ Deep Immutability")

    container = FrozenContainer(["python"])

    attempt(
        "rebind items",
        lambda: setattr(container, "items", []),
    )

    container.items.append("ai")

    print("mutable nested list:", container.items)


# ============================================================
# 12. ORDER
# ============================================================

@dataclass(order=True)
class Score:
    value: int
    label: str


def order_demo() -> None:
    section("12 🔢 order=True")

    low = Score(10, "low")
    high = Score(20, "high")

    print("low < high:", low < high)
    print("sorted:", sorted([high, low]))


# ============================================================
# 13. SLOTS
# ============================================================

@dataclass(slots=True)
class SlottedUser:
    name: str
    age: int


def slots_demo() -> None:
    section("13 🪶 slots=True")

    user = SlottedUser("Kaushik", 25)
    print("user:", user)

    attempt(
        "add arbitrary attribute",
        lambda: setattr(user, "city", "Delhi"),
    )


# ============================================================
# 14. WEAKREF SLOT
# ============================================================

@dataclass(slots=True, weakref_slot=True)
class WeakUser:
    name: str


def weakref_slot_demo() -> None:
    section("14 🔗 weakref_slot=True")

    user = WeakUser("Kaushik")
    ref = weakref.ref(user)

    print("weakref target:", ref())
    print("same object?:", ref() is user)


# ============================================================
# 15. KEYWORD ONLY
# ============================================================

@dataclass(kw_only=True)
class ServerConfig:
    host: str
    port: int
    debug: bool = False


def kw_only_demo() -> None:
    section("15 🎛️ kw_only=True")

    config = ServerConfig(
        host="localhost",
        port=8000,
        debug=True,
    )

    print("config:", config)

    attempt(
        "positional arguments",
        lambda: ServerConfig("localhost", 8000),
    )


# ============================================================
# 16. PARTIAL KEYWORD-ONLY FIELD
# ============================================================

@dataclass
class Profile:
    name: str
    age: int
    active: bool = field(default=True, kw_only=True)


def partial_kw_only_demo() -> None:
    section("16 🏷️ Single Keyword-Only Field")

    profile = Profile(
        "Kaushik",
        25,
        active=False,
    )

    print(profile)


# ============================================================
# 17. CLASSVAR
# ============================================================

@dataclass
class Human:
    name: str
    species: ClassVar[str] = "human"
    total_created: ClassVar[int] = 0

    def __post_init__(self) -> None:
        type(self).total_created += 1


def classvar_demo() -> None:
    section("17 🏛️ ClassVar")

    Human.total_created = 0

    first = Human("A")
    second = Human("B")

    print("first:", first)
    print("second:", second)
    print("species:", Human.species)
    print("total_created:", Human.total_created)

    print(
        "dataclass field names:",
        [info.name for info in fields(Human)],
    )


# ============================================================
# 18. INHERITANCE
# ============================================================

@dataclass
class Person:
    name: str


@dataclass
class Employee(Person):
    employee_id: int
    department: str = "engineering"


def inheritance_demo() -> None:
    section("18 🧬 Dataclass Inheritance")

    employee = Employee(
        "Kaushik",
        101,
        "AI",
    )

    print(employee)


# ============================================================
# 19. REPLACE
# ============================================================

def replace_demo() -> None:
    section("19 🔄 dataclasses.replace")

    original = User("Kaushik", 25)
    updated = replace(original, age=26)

    print("original:", original)
    print("updated:", updated)
    print("same object?:", original is updated)


# ============================================================
# 20. FIELDS
# ============================================================

def fields_demo() -> None:
    section("20 🔍 fields()")

    for info in fields(Product):
        print(
            f"name={info.name!r}",
            f"type={info.type!r}",
            f"default={info.default!r}",
            f"init={info.init}",
            f"repr={info.repr}",
            f"compare={info.compare}",
        )


# ============================================================
# 21. ASDICT + ASTUPLE
# ============================================================

def serialization_demo() -> None:
    section("21 📦 asdict() + astuple()")

    user = User("Kaushik", 25)

    dictionary = asdict(user)
    tuple_value = astuple(user)

    print("asdict:", dictionary)
    print("astuple:", tuple_value)


# ============================================================
# 22. NESTED DATACLASSES
# ============================================================

@dataclass
class Address:
    city: str
    country: str


@dataclass
class ProfileUser:
    name: str
    address: Address


def nested_demo() -> None:
    section("22 🪆 Nested Dataclasses")

    user = ProfileUser(
        name="Kaushik",
        address=Address(
            city="Delhi",
            country="India",
        ),
    )

    print("user:", user)
    print("asdict:", asdict(user))


# ============================================================
# 23. VALUE OBJECT
# ============================================================

@dataclass(frozen=True)
class Money:
    amount: int
    currency: str


def value_object_demo() -> None:
    section("23 💰 Value Object Pattern")

    price_a = Money(5000, "INR")
    price_b = Money(5000, "INR")

    print("price_a:", price_a)
    print("price_b:", price_b)
    print("same value:", price_a == price_b)

    prices = {price_a, price_b}
    print("set:", prices)


# ============================================================
# 24. GENERIC DATACLASS
# ============================================================

T = TypeVar("T")


@dataclass
class Response(Generic[T]):
    data: T
    success: bool = True
    message: str | None = None


def generic_dataclass_demo() -> None:
    section("24 🧬 Generic Dataclass")

    int_response: Response[int] = Response(100)
    text_response: Response[str] = Response("hello")

    print("int_response:", int_response)
    print("text_response:", text_response)


# ============================================================
# 25. PROTOCOL + DATACLASS
# ============================================================

class HasId(Protocol):
    id: int


@dataclass
class ApiUser:
    id: int
    name: str


def read_id(item: HasId) -> int:
    return item.id


def protocol_dataclass_demo() -> None:
    section("25 🤝 Protocol + Dataclass")

    user = ApiUser(101, "Kaushik")

    print("id through Protocol:", read_id(user))


# ============================================================
# 26. LITERAL + DATACLASS
# ============================================================

Role = Literal["admin", "user", "moderator"]


@dataclass
class RoleUser:
    name: str
    role: Role = "user"


def literal_dataclass_demo() -> None:
    section("26 🎯 Literal + Dataclass")

    user = RoleUser("Kaushik", "admin")
    print(user)

    # Static type checker should reject:
    # RoleUser("A", "banana")


# ============================================================
# 27. SELF
# ============================================================

@dataclass
class Query:
    filters: list[str] = field(default_factory=list)

    def filter(self, expression: str) -> Self:
        self.filters.append(expression)
        return self


@dataclass
class UserQuery(Query):
    active_only: bool = False

    def only_active(self) -> Self:
        self.active_only = True
        return self


def self_demo() -> None:
    section("27 🧭 Self + Dataclass")

    query = UserQuery()

    result = (
        query
        .filter("age > 18")
        .only_active()
        .filter("country = IN")
    )

    print("result:", result)
    print("same object?:", result is query)


# ============================================================
# 28. DYNAMIC DATACLASS
# ============================================================

def make_dataclass_demo() -> None:
    section("28 🏭 make_dataclass()")

    DynamicUser = make_dataclass(
        "DynamicUser",
        [
            ("name", str),
            ("age", int),
        ],
    )

    user = DynamicUser("Kaushik", 25)

    print("dynamic class:", user)
    print("is dataclass:", is_dataclass(user))


# ============================================================
# 29. PRODUCTION ORDER SYSTEM
# ============================================================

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
    paid: bool = False

    def add_item(
        self,
        product_id: int,
        quantity: int,
        unit_price: float,
    ) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")

        if unit_price < 0:
            raise ValueError("unit_price cannot be negative")

        self.items.append(
            OrderItem(
                product_id=product_id,
                quantity=quantity,
                unit_price=unit_price,
            )
        )

    @property
    def total(self) -> float:
        return sum(item.total for item in self.items)

    def mark_paid(self) -> None:
        self.paid = True


def production_order_demo() -> None:
    section("29 🛒 Production Order Example")

    order = Order(
        id=1,
        customer_id=100,
    )

    order.add_item(10, 2, 500)
    order.add_item(20, 1, 1000)

    print("order:", order)
    print("total:", order.total)

    order.mark_paid()

    print("paid:", order.paid)
    print("serialized:", asdict(order))


# ============================================================
# 30. DTO PATTERN
# ============================================================

@dataclass
class UserDTO:
    id: int
    name: str
    email: str


def dto_demo() -> None:
    section("30 📦 DTO Pattern")

    dto = UserDTO(
        id=1,
        name="Kaushik",
        email="kaushik@example.com",
    )

    payload = asdict(dto)

    print("DTO:", dto)
    print("API payload:", payload)


# ============================================================
# 31. DATACLASS + COMPOSITION
# ============================================================

@dataclass
class Engine:
    horsepower: int


@dataclass
class Car:
    model: str
    engine: Engine


def composition_demo() -> None:
    section("31 🧩 Composition")

    car = Car(
        model="Roadster",
        engine=Engine(horsepower=300),
    )

    print(car)


# ============================================================
# 32. FIELD INTROSPECTION / FRAMEWORK STYLE
# ============================================================

@dataclass
class SchemaUser:
    id: int = field(
        metadata={"column": "user_id", "primary": True}
    )
    name: str = field(
        metadata={"column": "user_name"}
    )
    active: bool = field(
        default=True,
        metadata={"column": "is_active"},
    )


def schema_generation_demo() -> None:
    section("32 🔬 Framework-Style Schema Introspection")

    schema: dict[str, dict[str, object]] = {}

    for info in fields(SchemaUser):
        schema[info.name] = {
            "type": info.type,
            "default": info.default,
            "metadata": dict(info.metadata),
        }

    print("schema:")
    for name, metadata in schema.items():
        print(f"  {name}: {metadata}")


# ============================================================
# 33. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("33 🎯 Output Prediction")

    print(
        """
Q1:
@dataclass
class User:
    name: str

u1 = User("A")
u2 = User("A")

print(u1 == u2)

→ True

Q2:
@dataclass
class A:
    values: list[str] = field(default_factory=list)

a = A()
b = A()

a.values.append("x")

→ a.values = ['x']
→ b.values = []

Q3:
@dataclass(frozen=True)
class Point:
    x: int

p = Point(10)
p.x = 20

→ FrozenInstanceError
"""
    )


# ============================================================
# 34. COMMON MISTAKES
# ============================================================

def mistakes_demo() -> None:
    section("34 🚨 Common Mistakes")

    print(
        """
❌ Mutable default:
    items: list[str] = []

✅ Use:
    items: list[str] = field(default_factory=list)

❌ Assuming frozen means deep immutable

❌ Using unsafe_hash blindly

❌ Ignoring inherited default-field ordering

❌ Using asdict() as a universal high-performance serializer

❌ Making every class a dataclass even when the class is resource-
   oriented or has complex lifecycle behavior
"""
    )


# ============================================================
# 35. MASTER SUMMARY
# ============================================================

def mastery_summary() -> None:
    section("35 🏆 Dataclass Master Mental Model")

    print(
        """
@dataclass
   ↓
Data-centric class
   ↓
Automatic boilerplate
   ├── __init__
   ├── __repr__
   ├── __eq__
   └── optional ordering/hash behavior

field()
   ├── default
   ├── default_factory
   ├── init
   ├── repr
   ├── compare
   ├── metadata
   └── kw_only

Initialization
   ├── __post_init__
   ├── InitVar
   └── derived fields

Design
   ├── frozen
   ├── slots
   ├── weakref_slot
   ├── kw_only
   ├── inheritance
   └── composition

Introspection / transformation
   ├── fields()
   ├── is_dataclass()
   ├── replace()
   ├── asdict()
   ├── astuple()
   └── make_dataclass()
"""
    )


# ============================================================
# MAIN
# ============================================================

def main() -> None:
    basic_dataclass_demo()
    generated_methods_demo()
    defaults_demo()
    default_factory_demo()
    field_options_demo()
    metadata_demo()
    init_false_demo()
    validation_demo()
    initvar_demo()
    frozen_demo()
    frozen_deep_demo()
    order_demo()
    slots_demo()
    weakref_slot_demo()
    kw_only_demo()
    partial_kw_only_demo()
    classvar_demo()
    inheritance_demo()
    replace_demo()
    fields_demo()
    serialization_demo()
    nested_demo()
    value_object_demo()
    generic_dataclass_demo()
    protocol_dataclass_demo()
    literal_dataclass_demo()
    self_demo()
    make_dataclass_demo()
    production_order_demo()
    dto_demo()
    composition_demo()
    schema_generation_demo()
    prediction_demo()
    mistakes_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
