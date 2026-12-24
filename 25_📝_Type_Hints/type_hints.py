"""
🐍 Python Type Hints — Deep Dive Runnable Lab

Run:
    python type_hints.py

Recommended static checking:
    pyright type_hints.py
    mypy type_hints.py

Note:
Type hints primarily help static analysis, IDEs, documentation and
architecture. They do not automatically validate runtime values.
"""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from typing import (
    Annotated,
    Any,
    ClassVar,
    Final,
    Generic,
    Literal,
    NewType,
    NotRequired,
    ParamSpec,
    Protocol,
    Self,
    TypeAlias,
    TypeGuard,
    TypeIs,
    TypeVar,
    TypedDict,
    cast,
    get_type_hints,
    overload,
)


# ============================================================
# 01. BASIC ANNOTATIONS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def basic_annotations() -> None:
    section("01 📝 Basic Annotations")

    username: str = "Kaushik"
    age: int = 25
    price: float = 99.5
    active: bool = True

    print(username, type(username))
    print(age, type(age))
    print(price, type(price))
    print(active, type(active))

    # This is legal at normal Python runtime:
    # age: int = "twenty"
    #
    # Static type checkers should report a mismatch.


# ============================================================
# 02. COLLECTION TYPES
# ============================================================

def collection_types() -> None:
    section("02 📚 Collection Type Hints")

    names: list[str] = ["A", "B", "C"]
    scores: list[int] = [10, 20, 30]
    users: dict[str, int] = {"kaushik": 25}
    point: tuple[int, int] = (10, 20)
    tags: set[str] = {"python", "ai"}

    print("names:", names)
    print("scores:", scores)
    print("users:", users)
    print("point:", point)
    print("tags:", tags)


# ============================================================
# 03. FUNCTIONS
# ============================================================

def add(a: int, b: int) -> int:
    return a + b


def log(message: str) -> None:
    print("LOG:", message)


def find_user(user_id: int) -> str | None:
    if user_id == 1:
        return "Kaushik"
    return None


def function_annotations() -> None:
    section("03 ⚙️ Function Annotations")

    print("add:", add(10, 20))
    log("Type hints are useful")
    print("find_user(1):", find_user(1))
    print("find_user(99):", find_user(99))


# ============================================================
# 04. UNION + TYPE NARROWING
# ============================================================

def normalize_id(value: int | str) -> str:
    if isinstance(value, int):
        return f"user-{value}"
    return value.strip().lower()


def union_and_narrowing() -> None:
    section("04 🔀 Union + Type Narrowing")

    values: list[int | str] = [10, "HELLO", 20, "WORLD"]

    for value in values:
        if isinstance(value, int):
            print("int branch:", value + 100)
        else:
            print("str branch:", value.lower())

    print(normalize_id(123))
    print(normalize_id("  Kaushik  "))


# ============================================================
# 05. ANY VS OBJECT
# ============================================================

def any_vs_object() -> None:
    section("05 🕳️ Any vs object")

    anything: Any = "hello"
    anything = 123
    anything = [1, 2, 3]

    unknown: object = "hello"

    print("Any value:", anything)

    if isinstance(unknown, str):
        print("object narrowed to str:", unknown.upper())

    # Static checker may allow this because anything is Any:
    # print(anything.upper())
    #
    # Runtime behavior depends on the actual value stored.


# ============================================================
# 06. FINAL + CLASSVAR
# ============================================================

API_VERSION: Final[str] = "v1"
MAX_RETRIES: Final[int] = 3


class AppConfig:
    environment: ClassVar[str] = "development"

    def __init__(self, debug: bool):
        self.debug = debug


def final_and_classvar() -> None:
    section("06 🔒 Final + ClassVar")

    print("API_VERSION:", API_VERSION)
    print("MAX_RETRIES:", MAX_RETRIES)

    config = AppConfig(debug=True)
    print("environment:", AppConfig.environment)
    print("debug:", config.debug)

    # A static checker should reject reassignment of Final:
    # API_VERSION = "v2"


# ============================================================
# 07. TYPE ALIAS
# ============================================================

UserId: TypeAlias = int
UserMap: TypeAlias = dict[UserId, str]


def type_alias_demo() -> None:
    section("07 🏷️ TypeAlias")

    user_id: UserId = 101
    users: UserMap = {
        101: "Kaushik",
        102: "Aman",
    }

    print("user_id:", user_id)
    print("users:", users)


# ============================================================
# 08. TYPEVAR
# ============================================================

T = TypeVar("T")


def identity(value: T) -> T:
    return value


def first(items: Sequence[T]) -> T:
    return items[0]


def typevar_demo() -> None:
    section("08 🧬 TypeVar")

    number = identity(100)
    text = identity("hello")

    print("identity(100):", number, type(number))
    print("identity('hello'):", text, type(text))

    print("first([1,2,3]):", first([1, 2, 3]))
    print("first(['a','b']):", first(["a", "b"]))


# ============================================================
# 09. GENERIC CLASS
# ============================================================

class Box(Generic[T]):
    def __init__(self, value: T):
        self.value = value

    def get(self) -> T:
        return self.value


def generic_demo() -> None:
    section("09 📦 Generic Class")

    int_box = Box[int](100)
    str_box = Box[str]("hello")

    print("int_box:", int_box.get(), type(int_box.get()))
    print("str_box:", str_box.get(), type(str_box.get()))


# ============================================================
# 10. BOUND + CONSTRAINED TYPEVAR
# ============================================================

class BaseModel:
    def save(self) -> str:
        return "saved"


ModelT = TypeVar("ModelT", bound=BaseModel)
NumberOrTextT = TypeVar("NumberOrTextT", int, str)


def save_model(model: ModelT) -> ModelT:
    model.save()
    return model


def echo_number_or_text(value: NumberOrTextT) -> NumberOrTextT:
    return value


class UserModel(BaseModel):
    pass


def bound_and_constraints_demo() -> None:
    section("10 🎛️ Bound + Constrained TypeVar")

    user = UserModel()
    result = save_model(user)

    print("saved model:", result.__class__.__name__)
    print("int:", echo_number_or_text(123))
    print("str:", echo_number_or_text("hello"))


# ============================================================
# 11. LITERAL
# ============================================================

Mode = Literal["fast", "safe", "debug"]


def run_mode(mode: Mode) -> str:
    return f"running in {mode} mode"


def literal_demo() -> None:
    section("11 🎯 Literal")

    print(run_mode("fast"))
    print(run_mode("safe"))

    # Static checker should reject:
    # run_mode("banana")


# ============================================================
# 12. TYPEDDICT
# ============================================================

class UserPayload(TypedDict):
    id: int
    name: str
    active: bool
    bio: NotRequired[str]


def typed_dict_demo() -> None:
    section("12 🗂️ TypedDict")

    user: UserPayload = {
        "id": 1,
        "name": "Kaushik",
        "active": True,
    }

    user["bio"] = "Python learner"

    print("user:", user)


# ============================================================
# 13. CALLABLE
# ============================================================

def parse_int(value: str) -> int:
    return int(value)


def callable_demo() -> None:
    section("13 ☎️ Callable")

    parser: Callable[[str], int] = parse_int
    print("parser('42'):", parser("42"))

    operations: dict[str, Callable[[int, int], int]] = {
        "add": lambda a, b: a + b,
        "multiply": lambda a, b: a * b,
    }

    print("add:", operations["add"](3, 4))
    print("multiply:", operations["multiply"](3, 4))


# ============================================================
# 14. PROTOCOL
# ============================================================

class Drawable(Protocol):
    def draw(self) -> None:
        ...


class Circle:
    def draw(self) -> None:
        print("⭕ drawing circle")


class Square:
    def draw(self) -> None:
        print("⬜ drawing square")


def render(shape: Drawable) -> None:
    shape.draw()


def protocol_demo() -> None:
    section("14 🤝 Protocol")

    render(Circle())
    render(Square())


# ============================================================
# 15. SELF
# ============================================================

class Query:
    def __init__(self) -> None:
        self.filters: list[str] = []

    def filter(self, expression: str) -> Self:
        self.filters.append(expression)
        return self

    def show(self) -> Self:
        print("filters:", self.filters)
        return self


class UserQuery(Query):
    def only_active(self) -> Self:
        return self.filter("active = true")


def self_demo() -> None:
    section("15 🧭 Self")

    query = UserQuery()
    query.filter("age > 18").only_active().show()


# ============================================================
# 16. ANNOTATED
# ============================================================

UserIdMetadata = Annotated[int, "database primary key"]
AdultAge = Annotated[int, "must be >= 18"]


def annotated_demo() -> None:
    section("16 📝 Annotated")

    user_id: UserIdMetadata = 101
    age: AdultAge = 25

    print("user_id:", user_id)
    print("age:", age)

    hints = get_type_hints(annotated_demo, include_extras=True)
    print("include_extras hints:", hints)


# ============================================================
# 17. OVERLOAD
# ============================================================

@overload
def convert(value: int) -> str:
    ...


@overload
def convert(value: str) -> int:
    ...


def convert(value: int | str) -> int | str:
    if isinstance(value, int):
        return str(value)
    return len(value)


def overload_demo() -> None:
    section("17 🔄 overload")

    print("convert(123):", convert(123))
    print("convert('hello'):", convert("hello"))


# ============================================================
# 18. TYPEGUARD
# ============================================================

def is_str_list(value: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(item, str) for item in value)


def typeguard_demo() -> None:
    section("18 🚦 TypeGuard")

    items: list[object] = ["a", "b", "c"]

    if is_str_list(items):
        print("All strings:", [item.upper() for item in items])
    else:
        print("Not a string-only list")


# ============================================================
# 19. TYPEIS
# ============================================================

def is_int(value: object) -> TypeIs[int]:
    return isinstance(value, int)


def typeis_demo() -> None:
    section("19 🧭 TypeIs")

    value: object = 100

    if is_int(value):
        print("Integer:", value + 1)
    else:
        print("Not an integer")


# ============================================================
# 20. NEWTYPE
# ============================================================

UserIdNew = NewType("UserIdNew", int)
OrderIdNew = NewType("OrderIdNew", int)


def get_user(user_id: UserIdNew) -> str:
    return f"user:{user_id}"


def newtype_demo() -> None:
    section("20 🆔 NewType")

    user_id = UserIdNew(10)
    order_id = OrderIdNew(10)

    print("user:", get_user(user_id))
    print("runtime user_id type:", type(user_id))
    print("runtime order_id type:", type(order_id))

    # Static checker can distinguish the semantic types:
    # get_user(order_id)  # should be rejected by a type checker


# ============================================================
# 21. CAST
# ============================================================

def cast_demo() -> None:
    section("21 🎭 cast")

    raw: object = "hello"

    value = cast(str, raw)

    print("cast value:", value.upper())

    # cast DOES NOT convert data:
    number_like = cast(int, "123")
    print("cast(int, '123') runtime type:", type(number_like))
    print("runtime value:", number_like)


# ============================================================
# 22. TYPE HINT INTROSPECTION
# ============================================================

def inspect_user(user_id: int, name: str) -> bool:
    return bool(user_id and name)


def introspection_demo() -> None:
    section("22 🔬 get_type_hints + __annotations__")

    print("__annotations__:")
    print(inspect_user.__annotations__)

    print("\nget_type_hints:")
    print(get_type_hints(inspect_user))


# ============================================================
# 23. ITERABLE / ITERATOR / SEQUENCE / MAPPING
# ============================================================

def sum_values(values: Iterable[int]) -> int:
    return sum(values)


def counter(limit: int) -> Iterator[int]:
    for number in range(limit):
        yield number


def first_sequence(values: Sequence[str]) -> str:
    return values[0]


def lookup(mapping: Mapping[str, int], key: str) -> int | None:
    return mapping.get(key)


def collections_abcs_demo() -> None:
    section("23 🧩 Iterable / Iterator / Sequence / Mapping")

    print("Iterable:", sum_values([1, 2, 3, 4]))

    generated = counter(4)
    print("Iterator:", list(generated))

    print("Sequence from list:", first_sequence(["a", "b"]))
    print("Sequence from tuple:", first_sequence(("x", "y")))

    data = {"python": 100}
    print("Mapping:", lookup(data, "python"))


# ============================================================
# 24. PARAMSPEC + DECORATOR
# ============================================================

P = ParamSpec("P")
R = TypeVar("R")


def trace(func: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"🪄 calling {func.__name__} args={args} kwargs={kwargs}")
        return func(*args, **kwargs)

    return wrapper


@trace
def multiply(a: int, b: int) -> int:
    return a * b


def paramspec_demo() -> None:
    section("24 🪄 ParamSpec")

    print("result:", multiply(6, 7))


# ============================================================
# 25. RECURSIVE TYPE ALIAS
# ============================================================

JSONValue: TypeAlias = (
    str
    | int
    | float
    | bool
    | None
    | list["JSONValue"]
    | dict[str, "JSONValue"]
)


def json_value_demo() -> None:
    section("25 🌳 Recursive JSON Type")

    payload: JSONValue = {
        "name": "Kaushik",
        "age": 25,
        "skills": ["Python", "AI"],
        "profile": {
            "active": True,
            "score": 98.5,
        },
    }

    print(payload)


# ============================================================
# 26. DATACLASS + TYPE HINTS
# ============================================================

@dataclass
class User:
    id: int
    name: str
    role: Literal["admin", "user", "moderator"] = "user"

    def rename(self, name: str) -> Self:
        self.name = name
        return self


def dataclass_demo() -> None:
    section("26 🏗️ Dataclass + Types")

    user = User(1, "Kaushik")
    user.rename("KaushVerse")

    print(user)


# ============================================================
# 27. PRODUCTION DI DEPENDENCY
# ============================================================

class UserRepository(Protocol):
    def get(self, user_id: int) -> User | None:
        ...

    def save(self, user: User) -> None:
        ...


class InMemoryUserRepository:
    def __init__(self) -> None:
        self._users: dict[int, User] = {}

    def get(self, user_id: int) -> User | None:
        return self._users.get(user_id)

    def save(self, user: User) -> None:
        self._users[user.id] = user


class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def promote(self, user_id: int) -> bool:
        user = self.repo.get(user_id)

        if user is None:
            return False

        user.role = "moderator"
        self.repo.save(user)
        return True


def production_architecture_demo() -> None:
    section("27 🏗️ Production Architecture")

    repo = InMemoryUserRepository()
    repo.save(User(1, "Kaushik"))

    service = UserService(repo)

    print("Before:", repo.get(1))
    print("Promoted:", service.promote(1))
    print("After:", repo.get(1))


# ============================================================
# 28. RUNTIME VS STATIC CHECKING
# ============================================================

def runtime_vs_static_demo() -> None:
    section("28 ⚖️ Runtime vs Static Typing")

    # This demonstrates that annotations do not automatically enforce
    # runtime validation.
    value: int = "hello"  # type: ignore[assignment]

    print("value:", value)
    print("actual runtime type:", type(value).__name__)

    print(
        "\n🧠 Important: annotation says 'expected int', "
        "but Python runtime itself does not automatically reject this assignment."
    )


# ============================================================
# 29. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("29 🎯 Output Prediction")

    print(
        """
Q1:
x: int = "hello"   # static mismatch
print(x)

Q2:
Any bypasses much of static checking, but runtime operations
still depend on the actual object.

Q3:
cast(int, "123") changes static interpretation only.
It does NOT turn the string into an integer.
"""
    )


# ============================================================
# 30. MASTER SUMMARY
# ============================================================

def mastery_summary() -> None:
    section("30 🏆 Type Hints Master Summary")

    print(
        """
📝 Annotation   → expected type
🧠 Inference    → checker infers types
🔀 Union        → multiple possible types
❌ None         → absence is allowed
🕳️ Any          → static checking becomes very permissive
🔎 object       → unknown type; narrow before using
🧬 TypeVar      → preserves type relationships
📦 Generic      → reusable typed structures
🎯 Literal      → exact allowed values
🗂️ TypedDict    → dictionary schema
☎️ Callable      → function signature
🤝 Protocol     → structural interface
🧭 Self         → current/subclass-aware return type
📝 Annotated    → type + metadata
🔄 overload     → multiple static call signatures
🚦 TypeGuard    → custom narrowing
🧭 TypeIs       → predicate-based narrowing
🆔 NewType      → semantic domain type
🏷️ TypeAlias    → reusable type name
🔒 Final        → should not be reassigned
🏛️ ClassVar     → class-level attribute
🎭 cast         → static assertion, not conversion
🪄 ParamSpec    → preserve callable parameters
"""
    )


def main() -> None:
    basic_annotations()
    collection_types()
    function_annotations()
    union_and_narrowing()
    any_vs_object()
    final_and_classvar()
    type_alias_demo()
    typevar_demo()
    generic_demo()
    bound_and_constraints_demo()
    literal_demo()
    typed_dict_demo()
    callable_demo()
    protocol_demo()
    self_demo()
    annotated_demo()
    overload_demo()
    typeguard_demo()
    typeis_demo()
    newtype_demo()
    cast_demo()
    introspection_demo()
    collections_abcs_demo()
    paramspec_demo()
    json_value_demo()
    dataclass_demo()
    production_architecture_demo()
    runtime_vs_static_demo()
    prediction_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
