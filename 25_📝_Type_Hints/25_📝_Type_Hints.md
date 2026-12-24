# 📝 Python Type Hints — Deep Dive

> 🎯 **Goal:** Python code ko statically analyzable, readable, maintainable aur IDE/type-checker friendly banana — bina Python ki dynamic nature ko remove kiye.

---

# 🧠 1. Type Hints Kya Hote Hain?

Type hints Python code me hum explicitly batate hain ki kisi:

- variable me kis type ka data expected hai
- function ka parameter kis type ka hai
- function kya return karega
- class attribute ka expected type kya hai

```python
name: str = "Kaushik"
age: int = 25
price: float = 99.99
is_active: bool = True
```

⚠️ Important:

**Type hints runtime par automatically type-check nahi karte.**

```python
age: int = "hello"   # Python normally run kar sakta hai
```

Lekin tools jaise:

- 🧠 Pyright
- 🔍 mypy
- 🧹 Ruff ke kuch checks
- 🛠️ IDEs

is mismatch ko detect kar sakte hain.

### Mental Model

```text
Python Runtime
    ↓
Code execute karta hai

Type Checker
    ↓
Code ko analyze karta hai
    ↓
Type mistakes detect karta hai
```

---

# 🧩 2. Variable Annotations

Basic syntax:

```python
variable: type = value
```

Examples:

```python
username: str = "alex"
age: int = 30
score: float = 98.5
active: bool = True
```

Without initialization:

```python
username: str
age: int
```

Yeh sirf annotation hai.

---

# 🧱 3. Built-in Types

Common type hints:

```python
name: str
age: int
price: float
active: bool
data: bytes
```

---

# 📚 4. Collection Type Hints

Modern Python syntax:

```python
names: list[str]
scores: list[int]
users: dict[str, int]
coordinates: tuple[int, int]
unique_ids: set[int]
```

Example:

```python
names: list[str] = ["A", "B", "C"]

ages: dict[str, int] = {
    "A": 20,
    "B": 25,
}

point: tuple[int, int] = (10, 20)

tags: set[str] = {"python", "ai"}
```

---

# 🆚 5. Old vs Modern Syntax

Older style:

```python
from typing import List, Dict, Tuple, Set

names: List[str]
users: Dict[str, int]
point: Tuple[int, int]
tags: Set[str]
```

Modern style:

```python
names: list[str]
users: dict[str, int]
point: tuple[int, int]
tags: set[str]
```

✅ Modern Python me built-in generic syntax preferred hai.

---

# ❓ 6. Optional Values

Agar value `None` bhi ho sakti hai:

```python
name: str | None = None
```

Example:

```python
def find_user(user_id: int) -> str | None:
    if user_id == 1:
        return "Kaushik"
    return None
```

Older syntax:

```python
from typing import Optional

def find_user(user_id: int) -> Optional[str]:
    ...
```

Modern Python:

```python
str | None
```

---

# 🔀 7. Union Types

Ek variable multiple possible types accept kar sakta hai:

```python
value: int | str
```

Example:

```python
user_id: int | str

user_id = 123
user_id = "user_123"
```

Function:

```python
def normalize_id(value: int | str) -> str:
    return str(value)
```

---

# 🎯 8. Function Parameter Type Hints

```python
def greet(name: str) -> str:
    return f"Hello {name}"
```

Structure:

```text
def function(
    parameter: Type
) -> ReturnType
```

Example:

```python
def add(a: int, b: int) -> int:
    return a + b
```

---

# 🚫 9. None Return Type

A function jo kuch meaningful return nahi karta:

```python
def log(message: str) -> None:
    print(message)
```

`None` explicitly batata hai:

```text
Return value expected nahi hai.
```

---

# 🧮 10. Type Inference

Har jagah type likhna zaroori nahi.

```python
name = "Kaushik"
age = 25
```

Type checker infer kar sakta hai:

```text
name → str
age  → int
```

Isliye unnecessary annotations avoid kar sakte ho.

❌ Over-annotation:

```python
name: str = "Kaushik"
count: int = 10
active: bool = True
```

✅ Jab inference obvious ho:

```python
name = "Kaushik"
count = 10
active = True
```

---

# 🧠 11. Any

`Any` ka matlab:

```text
Type checker ke liye almost kuch bhi allowed hai.
```

```python
from typing import Any

value: Any = 10
value = "hello"
value = [1, 2, 3]
```

⚠️ `Any` static safety ko weaken karta hai.

Production code me `Any` ko controlled areas me use karo.

---

# 🕳️ 12. Any vs object

### Any

```python
value: Any
```

Type checker almost kuch bhi allow karega.

### object

```python
value: object
```

Value kuch bhi ho sakti hai, lekin use karne se pehle type narrow karna padta hai.

```python
value: object = "hello"

if isinstance(value, str):
    print(value.upper())
```

🧠:

```text
Any    → "Trust me"
object → "Prove the type first"
```

---

# 🔒 13. Final

Agar koi variable reassignment nahi hona chahiye:

```python
from typing import Final

API_VERSION: Final = "v1"
```

Wrong:

```python
API_VERSION = "v2"
```

Type checker warning de sakta hai.

Typed constant:

```python
MAX_RETRIES: Final[int] = 3
```

---

# 🏷️ 14. ClassVar

Agar attribute class-level hai:

```python
from typing import ClassVar

class User:
    total_users: ClassVar[int] = 0
```

`ClassVar` indicate karta hai:

```text
Yeh instance-specific state nahi hai.
```

---

# 📦 15. TypeAlias

Complex type ko meaningful naam de sakte ho.

Modern syntax:

```python
type UserId = int
```

Ya typing-based form:

```python
from typing import TypeAlias

UserId: TypeAlias = int
```

Example:

```python
UserId: TypeAlias = int
UserMap: TypeAlias = dict[UserId, str]
```

---

# 🧬 16. TypeVar

Generic reusable type banane ke liye:

```python
from typing import TypeVar

T = TypeVar("T")
```

Example:

```python
def first(items: list[T]) -> T:
    return items[0]
```

Ab:

```python
first([1, 2, 3])        # int
first(["a", "b"])       # str
```

🧠 Same input type → same output type.

---

# 🧩 17. Generic Classes

```python
from typing import Generic, TypeVar

T = TypeVar("T")

class Box(Generic[T]):
    def __init__(self, value: T):
        self.value = value

    def get(self) -> T:
        return self.value
```

Usage:

```python
number_box = Box[int](100)
text_box = Box[str]("hello")
```

---

# 🧠 18. Generic Function Relationship

Generic function:

```python
T = TypeVar("T")

def identity(value: T) -> T:
    return value
```

Examples:

```python
identity(10)        # int
identity("hello")   # str
```

Difference:

```text
Union:
Input = int OR str
Output generally broad

TypeVar:
Input type preserve
Output same corresponding type
```

---

# 🎛️ 19. TypeVar Bound

TypeVar ko constrained hierarchy ke andar limit kar sakte ho.

```python
from typing import TypeVar

NumberT = TypeVar("NumberT", bound=float)
```

More common object hierarchy:

```python
from typing import TypeVar

T = TypeVar("T", bound="BaseModel")
```

Meaning:

```text
T ko BaseModel ya subclass hona chahiye.
```

---

# 🧱 20. TypeVar Constraints

```python
T = TypeVar("T", int, str)
```

Meaning:

```text
T sirf int ya str ho sakta hai.
```

Constraints aur bound same nahi hote.

---

# 📐 21. Literal

Known exact values allow karna:

```python
from typing import Literal

Mode = Literal["fast", "safe", "debug"]
```

Function:

```python
def run(mode: Mode) -> None:
    ...
```

Valid:

```python
run("fast")
run("safe")
```

Invalid according to type checker:

```python
run("banana")
```

---

# 🗂️ 22. TypedDict

Dictionary ka expected structure define karne ke liye.

```python
from typing import TypedDict

class User(TypedDict):
    id: int
    name: str
    active: bool
```

Usage:

```python
user: User = {
    "id": 1,
    "name": "Kaushik",
    "active": True,
}
```

Great for:

- JSON-like data
- API payloads
- config dictionaries
- structured dictionaries

---

# ❗ 23. Required / NotRequired in TypedDict

```python
from typing import TypedDict, NotRequired

class User(TypedDict):
    id: int
    name: str
    bio: NotRequired[str]
```

`bio` optional key hai.

---

# ☎️ 24. Callable

Function ka type describe karne ke liye:

```python
from collections.abc import Callable

handler: Callable[[str], int]
```

Meaning:

```text
Input:
    str

Output:
    int
```

Example:

```python
def parse(value: str) -> int:
    return int(value)

handler: Callable[[str], int] = parse
```

---

# 🧰 25. Callable with Multiple Parameters

```python
Callable[[int, int], int]
```

Meaning:

```text
(int, int) → int
```

Example:

```python
def add(a: int, b: int) -> int:
    return a + b
```

---

# 🔍 26. Type Narrowing

Type checker runtime checks ke basis par type narrow kar sakta hai.

```python
def print_value(value: int | str) -> None:
    if isinstance(value, int):
        print(value + 10)
    else:
        print(value.upper())
```

Flow:

```text
int | str
   ↓
isinstance(...)
   ↓
int
```

---

# 🚦 27. TypeGuard

Custom function se type narrowing communicate karna:

```python
from typing import TypeGuard

def is_str_list(value: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(item, str) for item in value)
```

Usage:

```python
items: list[object] = ["a", "b"]

if is_str_list(items):
    for item in items:
        print(item.upper())
```

---

# 🧠 28. TypeIs

Modern type narrowing ke liye `TypeIs` bhi available hai.

```python
from typing import TypeIs

def is_int(value: object) -> TypeIs[int]:
    return isinstance(value, int)
```

`TypeIs` aur `TypeGuard` ka behavior identical nahi hota; checker semantics alag ho sakte hain.

---

# 🧩 29. Protocol

Structural typing ke liye.

```python
from typing import Protocol

class Drawable(Protocol):
    def draw(self) -> None:
        ...
```

Ab koi class explicitly inherit kiye bina compatible ho sakti hai:

```python
class Circle:
    def draw(self) -> None:
        print("circle")
```

Function:

```python
def render(shape: Drawable) -> None:
    shape.draw()
```

`Circle` accepted ho sakta hai because uska structure match karta hai.

🧠:

```text
Inheritance typing:
"I am this class"

Protocol typing:
"I behave like this interface"
```

---

# 🏛️ 30. Protocol vs Abstract Base Class

### ABC

```text
Explicit inheritance
Nominal typing
```

### Protocol

```text
Compatible structure
Structural typing
```

Use Protocol jab:

- dependency loose rakhni ho
- interfaces define karni ho
- mocking easy karna ho
- third-party classes ke saath compatibility chahiye

---

# 🧵 31. Self

Fluent APIs aur methods jo same subclass type return karte hain.

```python
from typing import Self

class Query:
    def filter(self, value: str) -> Self:
        return self
```

Chaining:

```python
query.filter("active").filter("verified")
```

`Self` especially useful hai inheritance-heavy fluent APIs me.

---

# 🪄 32. Classmethod + Self

```python
from typing import Self

class User:
    @classmethod
    def create(cls) -> Self:
        return cls()
```

Subclass bhi appropriate subclass type preserve kar sakta hai.

---

# 📝 33. Annotated

Type ke saath metadata attach karne ke liye.

```python
from typing import Annotated

UserId = Annotated[int, "database primary key"]
```

Example:

```python
age: Annotated[int, "must be >= 18"]
```

⚠️ `Annotated` khud validation automatically perform nahi karta.

Framework/tool metadata ko interpret kar sakta hai.

---

# 🔄 34. Overload

Ek function ke multiple valid call signatures describe karne ke liye.

```python
from typing import overload

@overload
def get_value(value: int) -> str: ...

@overload
def get_value(value: str) -> int: ...

def get_value(value: int | str) -> str | int:
    if isinstance(value, int):
        return str(value)
    return len(value)
```

Important:

```text
@overload definitions
        ↓
Static typing only

Actual implementation
        ↓
Runtime execution
```

---

# 🧬 35. ParamSpec

Decorator ke through function parameters preserve karne ke liye.

```python
from collections.abc import Callable
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

def log_call(func: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print("calling...")
        return func(*args, **kwargs)

    return wrapper
```

🧠 `ParamSpec`:

```text
Function ke parameters ko capture/preserve karta hai.
```

---

# 🎯 36. Concatenate

Decorator me parameters ke aage extra parameter type add kar sakte ho.

```python
from collections.abc import Callable
from typing import Concatenate, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

def with_user(
    func: Callable[Concatenate[str, P], R]
) -> Callable[P, R]:
    ...
```

Advanced decorator typing me useful.

---

# 🏷️ 37. Type Ignore

Kabhi specific line static checker se intentionally ignore karni ho:

```python
value = legacy_api()  # type: ignore
```

Better:

```python
value = legacy_api()  # type: ignore[arg-type]
```

⚠️ Broad ignore ko habit mat banao.

---

# 🧪 38. Cast

Static checker ko batana:

```text
"Mujhe pata hai yeh type X hai."
```

```python
from typing import cast

value = cast(str, unknown_value)
```

⚠️ `cast()` runtime conversion nahi karta.

```python
cast(int, "123")
```

String ko integer nahi banayega.

---

# 🧠 39. Type Checking at Runtime

`typing` mostly static analysis ke liye hai.

```python
name: str = "hello"
```

Annotation hone se:

```python
isinstance(name, str)
```

automatically nahi lagta.

Runtime validation alag concern hai.

Use:

- `isinstance`
- `issubclass`
- Pydantic
- dataclass validation layers
- custom validators

depending on use case.

---

# 🔬 40. `get_type_hints`

Runtime par resolved type hints inspect karne ke liye:

```python
from typing import get_type_hints

def add(a: int, b: int) -> int:
    return a + b

print(get_type_hints(add))
```

Output conceptually:

```python
{
    "a": int,
    "b": int,
    "return": int,
}
```

Metaprogramming, frameworks aur validation systems me useful.

---

# 🪞 41. `__annotations__`

Raw annotation metadata access kar sakte ho:

```python
class User:
    name: str
    age: int
```

```python
print(User.__annotations__)
```

⚠️ Forward references aur postponed evaluation cases me `get_type_hints()` generally more useful hota hai.

---

# 🔗 42. Forward References

Jab type future me defined class ko refer kare:

```python
class User:
    def friend(self) -> "User":
        return self
```

Modern Python me many cases me quotes ki need kam hui hai, but deferred/forward annotation scenarios ab bhi important hain.

---

# 🧭 43. Recursive Types

Nested JSON-like structures:

```python
from typing import TypeAlias

JSONValue: TypeAlias = (
    str
    | int
    | float
    | bool
    | None
    | list["JSONValue"]
    | dict[str, "JSONValue"]
)
```

Great for:

- JSON
- AST
- trees
- nested config structures

---

# 🌳 44. Generic Recursive Structures

Tree node example:

```python
from typing import Generic, TypeVar

T = TypeVar("T")

class Node(Generic[T]):
    def __init__(self, value: T):
        self.value = value
        self.children: list[Node[T]] = []
```

Now:

```python
Node[int]
Node[str]
```

---

# 🧠 45. Variance

Advanced generic typing:

```text
Covariant
Contravariant
Invariant
```

### Invariant

Most mutable containers behave conceptually like:

```text
list[T]
```

### Covariant

Read-oriented abstraction.

### Contravariant

Write/input-oriented abstraction.

Example concept:

```text
Producer[T] → often covariance

Consumer[T] → often contravariance
```

Variance understanding is important when designing generic APIs and protocols.

---

# 🧱 46. NewType

Semantically different values ko static checker level par distinguish karna:

```python
from typing import NewType

UserId = NewType("UserId", int)
OrderId = NewType("OrderId", int)
```

Then:

```python
user_id = UserId(10)
order_id = OrderId(10)
```

Dono runtime par `int` ke close behave karte hain, but static typing me distinct concepts represent kar sakte hain.

Useful for:

```text
IDs
Tokens
Domain identifiers
Strongly-typed primitives
```

---

# 🧩 47. NewType vs TypeAlias

### TypeAlias

```python
UserId = int
```

Meaning:

```text
Same type, different name.
```

### NewType

```python
UserId = NewType("UserId", int)
```

Meaning:

```text
Domain-level distinct type identity for static checking.
```

---

# 🎲 48. LiteralString

SQL/query/template APIs jahan arbitrary strings aur literal strings ka distinction matter kare:

```python
from typing import LiteralString

def execute(query: LiteralString) -> None:
    ...
```

Advanced security-oriented typing scenarios me useful.

---

# 🔐 49. Final + ClassVar Together

```python
from typing import ClassVar, Final

class Config:
    VERSION: ClassVar[Final[str]] = "1.0"
```

Conceptually:

```text
Class-level
+
Should not be reassigned
```

Exact checker behavior tool/version ke according differ kar sakta hai, so project checker ke rules follow karo.

---

# 🧠 50. Type Hints + Dataclasses

```python
from dataclasses import dataclass

@dataclass
class User:
    id: int
    name: str
    active: bool = True
```

Type hints dataclass ko fields discover karne me help karte hain.

Flow:

```text
Annotations
    ↓
Dataclass processing
    ↓
Generated __init__
    ↓
Generated repr / eq etc.
```

---

# 🧩 51. Type Hints + Dependency Injection

Protocol ke saath:

```python
from typing import Protocol

class UserRepository(Protocol):
    def get_user(self, user_id: int) -> str | None:
        ...
```

Service:

```python
class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo
```

Ab real repository aur mock repository dono compatible ho sakte hain.

---

# 🏗️ 52. Production Architecture Pattern

Example:

```python
from dataclasses import dataclass
from typing import Protocol

class PaymentGateway(Protocol):
    def charge(self, amount: float) -> bool:
        ...

@dataclass
class Order:
    id: int
    total: float

class CheckoutService:
    def __init__(self, gateway: PaymentGateway):
        self.gateway = gateway

    def checkout(self, order: Order) -> bool:
        return self.gateway.charge(order.total)
```

Architecture:

```text
Order
  ↓
CheckoutService
  ↓
PaymentGateway Protocol
  ↓
Stripe / Razorpay / Mock implementation
```

🔥 Type hints yahan sirf syntax nahi, architecture ka contract ban jaate hain.

---

# 🧠 53. Type Hints as API Contracts

Large project me function:

```python
def create_user(
    name: str,
    age: int,
    email: str,
) -> User:
    ...
```

Ye communicate karta hai:

```text
Expected inputs
        ↓
Business boundary
        ↓
Expected output
```

Team readability dramatically improve hoti hai.

---

# 🔍 54. Static Type Checker Workflow

Recommended flow:

```text
Write code
   ↓
Add meaningful type hints
   ↓
Run type checker
   ↓
Find mismatches
   ↓
Fix implementation
   ↓
Run tests
```

Common tools:

```text
mypy
pyright
IDE type analysis
```

---

# ⚖️ 55. Strict vs Loose Typing

### Loose

```python
def process(value):
    ...
```

### Better

```python
def process(value: str) -> int:
    ...
```

### Very strict project

```text
No unnecessary Any
Explicit public APIs
Narrow union types
Typed dicts / protocols where useful
Strict checker settings
```

---

# 🚫 56. Common Mistakes

## ❌ Mistake 1 — Type Hints ko Runtime Validation samajhna

```python
age: int = "twenty"
```

Annotation alone runtime validation nahi hai.

---

## ❌ Mistake 2 — Har jagah Any

```python
data: Any
```

Static safety destroy kar sakta hai.

---

## ❌ Mistake 3 — Cast ka misuse

```python
value = cast(User, unknown)
```

`cast` reality change nahi karta.

---

## ❌ Mistake 4 — Over-annotating obvious code

```python
count: int = 10
name: str = "hello"
```

Har local variable ko manually annotate karna unnecessary ho sakta hai.

---

## ❌ Mistake 5 — Wrong type relationship

```python
def first(items: list[int]) -> str:
    return items[0]
```

Type contract aur implementation match nahi kar rahe.

---

# 🧠 57. Union vs TypeVar

### Union

```python
def parse(value: int | str) -> int:
    ...
```

Meaning:

```text
Input can be int OR str
```

### TypeVar

```python
T = TypeVar("T")

def identity(value: T) -> T:
    ...
```

Meaning:

```text
Specific input type preserve karo.
```

---

# 🎯 58. Protocol vs ABC vs Duck Typing

```text
Duck Typing
    ↓
"If it has the method, use it"

Protocol
    ↓
"Static checker ko structure batao"

ABC
    ↓
"Explicit inheritance-based contract"
```

---

# 🧪 59. Type Hints + Testing

Type hints testing ka replacement nahi hain.

```text
Type Checker
    ↓
Structural/type correctness

Unit Tests
    ↓
Behavior correctness

Integration Tests
    ↓
System interaction correctness
```

Best production setup:

```text
Types + Tests + Linting
```

---

# 🏎️ 60. Runtime Performance

Most type annotations:

```python
name: str
```

runtime logic ka replacement nahi hain.

Type hints ka major benefit:

```text
Developer experience
Static analysis
Maintainability
Tooling
Documentation
```

Runtime overhead annotation usage/context par depend kar sakta hai, but type hints ko primarily static tooling ke lens se dekho.

---

# 🧬 61. Modern Type Syntax

Modern Python projects me commonly:

```python
list[str]
dict[str, int]
str | None
tuple[int, int]
```

instead of older:

```python
List[str]
Dict[str, int]
Optional[str]
Tuple[int, int]
```

Exact syntax available features Python version par depend karte hain.

---

# 🧱 62. Type Hints in Class Attributes

```python
class User:
    id: int
    name: str
    email: str
```

Constructor:

```python
class User:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name
```

---

# 🔧 63. Method Return Types

```python
class Cart:
    def total(self) -> float:
        return 100.0
```

For fluent methods:

```python
from typing import Self

class Builder:
    def add(self, value: str) -> Self:
        return self
```

---

# 🧠 64. Type Hints for Async Code

```python
import asyncio

async def fetch_user(user_id: int) -> str:
    await asyncio.sleep(0.1)
    return f"user-{user_id}"
```

Async function ka annotation:

```python
async def fetch() -> str:
```

Means awaited result:

```text
await fetch() → str
```

Function object itself coroutine-based hota hai.

Advanced callable typing me `Coroutine[...]` bhi relevant ho sakta hai.

---

# 🧵 65. Generator Typing

```python
from collections.abc import Iterator

def numbers() -> Iterator[int]:
    yield 1
    yield 2
    yield 3
```

Async generator:

```python
from collections.abc import AsyncIterator

async def numbers() -> AsyncIterator[int]:
    yield 1
```

---

# 🧠 66. Iterable vs Iterator

### Iterable

Can be iterated:

```python
from collections.abc import Iterable

def total(values: Iterable[int]) -> int:
    return sum(values)
```

### Iterator

Consumes via `next()`:

```python
from collections.abc import Iterator

def count() -> Iterator[int]:
    yield 1
```

🧠 API design me concrete `list[int]` ke bajaye `Iterable[int]` often zyada flexible hota hai.

---

# 📦 67. Sequence vs list

Agar function ko sirf ordered indexed collection chahiye:

```python
from collections.abc import Sequence

def first(values: Sequence[int]) -> int:
    return values[0]
```

Ab:

```text
list
tuple
other sequence implementations
```

compatible ho sakte hain.

🔥 Public API ko capability-based type karna often better hota hai.

---

# 🛠️ 68. Mapping vs dict

Instead of:

```python
def lookup(data: dict[str, int]) -> int:
    ...
```

kabhi better:

```python
from collections.abc import Mapping

def lookup(data: Mapping[str, int]) -> int:
    ...
```

Reason:

```text
Function ko actual dict nahi chahiye.
Function ko mapping behavior chahiye.
```

---

# 🧠 69. Capability-Oriented Typing

Bad:

```python
def process(data: list[int]) -> None:
    ...
```

When only iteration is required.

Better:

```python
from collections.abc import Iterable

def process(data: Iterable[int]) -> None:
    ...
```

Mental model:

```text
"What data structure is this?"
        ❌

"What capability do I need?"
        ✅
```

---

# 🎯 70. Production Type Hint Strategy

### Public APIs

Strongly typed:

```python
def create_user(...) -> User:
```

### Internal local variables

Inference preferred:

```python
users = []
```

when type is obvious/contextual.

### Dynamic boundaries

Carefully isolate:

```python
Any
object
cast
TypedDict
Protocol
```

---

# 🏆 71. End-to-End Production Example

```python
from dataclasses import dataclass
from typing import Protocol, Literal, Self

Role = Literal["admin", "user", "moderator"]


@dataclass
class User:
    id: int
    name: str
    role: Role

    def rename(self, name: str) -> Self:
        self.name = name
        return self


class UserRepository(Protocol):
    def get(self, user_id: int) -> User | None:
        ...

    def save(self, user: User) -> None:
        ...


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
```

Yahan ek saath use hua:

```text
✅ dataclass
✅ Literal
✅ Self
✅ Protocol
✅ Union
✅ explicit parameter types
✅ explicit return types
```

---

# 🔥 72. Type Hint Master Mental Model

```text
                    📝 TYPE HINTS
                          │
          ┌───────────────┼────────────────┐
          ↓               ↓                ↓
      Variables       Functions         Classes
          │               │                │
          ↓               ↓                ↓
        str/int       Params/Return     Attributes
          │               │                │
          └───────────────┼────────────────┘
                          ↓
                 🧠 STATIC ANALYSIS
                          │
        ┌─────────────────┼──────────────────┐
        ↓                 ↓                  ↓
      Union            Generic            Protocol
        ↓                 ↓                  ↓
   int | str           TypeVar            Structural
                                           typing
        │
        ├── Literal
        ├── TypedDict
        ├── Callable
        ├── Self
        ├── Annotated
        ├── TypeGuard / TypeIs
        ├── overload
        ├── ParamSpec
        ├── Final
        └── ClassVar
```

---

# 🧠 73. Ek Line Me Important Concepts

```text
Annotation
    → expected type

Type inference
    → checker khud type samjhe

Union
    → multiple allowed types

Optional / None
    → value missing bhi ho sakti hai

Any
    → static checking bypass-ish

object
    → unknown type, narrow first

TypeVar
    → generic type relationship

Generic
    → reusable typed structures

Literal
    → fixed allowed values

TypedDict
    → typed dictionary schema

Callable
    → function signature

Protocol
    → structural interface

Self
    → current/subclass-aware return type

Annotated
    → type + metadata

overload
    → multiple static call signatures

ParamSpec
    → function parameters preserve karo

TypeGuard
    → custom narrowing

TypeIs
    → boolean predicate based narrowing

NewType
    → domain-specific distinct type

TypeAlias
    → reusable type name

Final
    → reassignment prohibited concept

ClassVar
    → class-level attribute

cast
    → checker ko assertion

get_type_hints
    → runtime type metadata inspection
```

---

# 🧪 74. Output Prediction

## Example 1

```python
x: int = "hello"
print(x)
```

Question:

```text
Runtime kya hoga?
Type checker kya bolega?
```

✅ Runtime Python normally string print kar sakta hai.

⚠️ Static checker error/report kar sakta hai.

---

## Example 2

```python
def add(a: int, b: int) -> int:
    return a + b

print(add("1", "2"))
```

Runtime aur type-checking dono ko separately analyze karo.

---

## Example 3

```python
from typing import Any

x: Any = "hello"
print(x + 10)
```

Question:

```text
Static safety kya hogi?
Runtime par kya hoga?
```

Answer:

```text
Any → checker ko limited protection
Runtime → actual Python operation execute hoga
```

---

# 🚨 75. Golden Rules

```text
1. Type hints documentation + static analysis dono improve karte hain.
2. Type hints runtime validation nahi hain.
3. Any ko carefully use karo.
4. object ko Any ka replacement samajhne ki mistake mat karo.
5. Public APIs strongly type karo.
6. Local variables me inference ka benefit lo.
7. Concrete types ke bajaye needed capability type karna often better hai.
8. TypeVar relationship preserve karta hai.
9. Protocol architecture ko decouple kar sakta hai.
10. cast reality change nahi karta.
11. Type checker aur runtime behavior separate concepts hain.
12. Types + tests dono chahiye.
```

---

# 🏆 76. Type Hints Learning Roadmap

```text
01. Basic annotations
      ↓
02. Function annotations
      ↓
03. list / dict / tuple / set
      ↓
04. Union / None
      ↓
05. Any / object
      ↓
06. TypedDict
      ↓
07. Literal
      ↓
08. Callable
      ↓
09. TypeVar
      ↓
10. Generic
      ↓
11. Protocol
      ↓
12. Self
      ↓
13. Annotated
      ↓
14. overload
      ↓
15. TypeGuard / TypeIs
      ↓
16. NewType
      ↓
17. ParamSpec / Concatenate
      ↓
18. Variance
      ↓
19. Static type checker
      ↓
20. Production architecture
```

---

# 🎯 77. Mastery Checklist

```text
□ Type annotation
□ Type inference
□ Function parameter types
□ Return types
□ list / dict / tuple / set generics
□ Union
□ None
□ Any
□ object
□ Final
□ ClassVar
□ TypeAlias
□ TypeVar
□ Generic
□ Bound / constrained TypeVar
□ Literal
□ TypedDict
□ Callable
□ Type narrowing
□ TypeGuard
□ TypeIs
□ Protocol
□ ABC comparison
□ Self
□ Annotated
□ overload
□ ParamSpec
□ Concatenate
□ NewType
□ cast
□ get_type_hints
□ __annotations__
□ Iterable
□ Iterator
□ Sequence
□ Mapping
□ Generator
□ AsyncIterator
□ Recursive types
□ Variance
□ Static type checker
□ Production typing strategy
```

---

# 🚀 Final Mental Model

```text
Python Type Hints
      │
      ├── 📝 Explain expected types
      │
      ├── 🧠 Help static analysis
      │
      ├── 🛠️ Improve IDE tooling
      │
      ├── 📚 Improve API readability
      │
      ├── 🏗️ Enable safer architecture
      │
      └── 🚫 Do NOT automatically validate runtime values
```

### 🔥 One-line definition

> **Type hints Python code ke expected type relationships ko express karne ka system hain, jise static analyzers, IDEs aur tools use karke bugs aur design problems ko runtime se pehle detect kar sakte hain.**
