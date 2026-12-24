# 🎯 Python Pattern Matching — Deep Dive

> 🎯 **Goal:** Python ke structural pattern matching system ko deeply samajhna — `match/case` se lekar sequence, mapping, class patterns, guards, OR patterns, nested patterns aur production use-cases tak.

---

# 🧠 1. Pattern Matching Kya Hai?

Python me **structural pattern matching** Python 3.10 se available hai.

Syntax:

```python
match value:
    case pattern:
        ...
```

Important:

```text
if / elif
    ↓
Conditions check karta hai

match / case
    ↓
Value ka structure + shape + pattern match karta hai
```

Example:

```python
status = 200

match status:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
```

---

# 🧩 2. Basic `match`

```python
def describe_status(status: int) -> str:
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Server Error"
        case _:
            return "Unknown"
```

Flow:

```text
value
  ↓
match
  ↓
case 200? ── yes → OK
  ↓ no
case 404? ── yes → Not Found
  ↓ no
case 500? ── yes → Server Error
  ↓ no
case _ → Unknown
```

---

# 🧠 3. `case _` — Wildcard

```python
match value:
    case 1:
        print("one")
    case _:
        print("something else")
```

`_` means:

```text
anything matches
```

But `_` captures value nahi karta.

Example:

```python
case _:
    print("matched")
```

---

# 🎯 4. Literal Patterns

Primitive values directly match kar sakte ho:

```python
match value:
    case 0:
        print("zero")
    case 1:
        print("one")
    case "yes":
        print("yes")
    case True:
        print("true")
    case None:
        print("none")
```

Common literals:

```text
int
float
str
bool
None
```

---

# ⚠️ 5. `True`, `False`, `None`

Literal patterns can include:

```python
case True:
case False:
case None:
```

These have special semantics and should not be confused with arbitrary variable names.

---

# 🔀 6. OR Pattern

Multiple alternatives ko same case me combine:

```python
match status:
    case 200 | 201 | 204:
        print("success")
    case 400 | 401 | 403:
        print("client error")
    case _:
        print("other")
```

Syntax:

```text
pattern1 | pattern2 | pattern3
```

🔥 Useful when multiple values same behavior follow karte hain.

---

# 🏷️ 7. Capture Pattern

Value ko variable me capture kar sakte ho:

```python
match value:
    case x:
        print("captured:", x)
```

⚠️ Important:

```python
case x:
```

almost anything match karega.

Because `x` is a capture pattern, condition nahi.

---

# 🚨 8. Variable vs Literal Trap

Very important:

```python
OK = 200

match status:
    case OK:
        print("OK")
```

Yahan `OK` ko normal constant value pattern ki tarah use karna expected way nahi hai; bare names generally **capture patterns** hote hain.

Safer:

```python
case 200:
```

or use qualified constants:

```python
class Status:
    OK = 200

match status:
    case Status.OK:
        print("OK")
```

🧠 Bare name:

```text
case x
```

means capture.

Qualified name:

```text
case Status.OK
```

means value pattern.

---

# 🧩 9. Sequence Pattern

Lists/tuples jaise sequence structures match kar sakte ho.

```python
def inspect(values):
    match values:
        case [1, 2]:
            print("exact pair")
        case [1, 2, 3]:
            print("triple")
        case _:
            print("other")
```

---

# 🔢 10. Sequence Capture

```python
match values:
    case [first, second]:
        print(first, second)
```

For:

```python
[10, 20]
```

captures:

```text
first  = 10
second = 20
```

---

# 🧵 11. Star Pattern

Remaining values capture:

```python
match values:
    case [first, *rest]:
        print("first:", first)
        print("rest:", rest)
```

Input:

```python
[10, 20, 30, 40]
```

Result:

```text
first = 10
rest = [20, 30, 40]
```

---

# 🎯 12. Star Pattern Middle Me

```python
match values:
    case [first, *middle, last]:
        print(first)
        print(middle)
        print(last)
```

Input:

```python
[1, 2, 3, 4, 5]
```

Result:

```text
first  = 1
middle = [2, 3, 4]
last   = 5
```

---

# 🚫 13. Only One Star Pattern

Sequence pattern me:

```python
case [*a, *b]:
```

invalid hai.

Ek sequence pattern me only one starred subpattern allowed hota hai.

---

# 🪆 14. Nested Sequence Pattern

```python
match data:
    case [[x, y], [a, b]]:
        print(x, y, a, b)
```

Input:

```python
[
    [1, 2],
    [3, 4],
]
```

Matches:

```text
x=1
y=2
a=3
b=4
```

---

# 🗂️ 15. Mapping Pattern

Dictionaries ko structure ke basis par match kar sakte ho.

```python
def inspect_user(data):
    match data:
        case {"name": name, "age": age}:
            print(name, age)
        case _:
            print("invalid")
```

Input:

```python
{
    "name": "Kaushik",
    "age": 25,
}
```

---

# 🧠 16. Mapping Pattern Requires Keys

```python
case {"name": name}
```

means:

```text
mapping must contain "name"
```

Extra keys allowed ho sakti hain.

Example:

```python
{
    "name": "Kaushik",
    "age": 25,
    "city": "Delhi",
}
```

can still match:

```python
case {"name": name}:
```

---

# 📦 17. Capture Remaining Mapping

Use `**rest`:

```python
match data:
    case {"name": name, **rest}:
        print("name:", name)
        print("rest:", rest)
```

Input:

```python
{
    "name": "Kaushik",
    "age": 25,
    "city": "Delhi",
}
```

Result:

```text
name = Kaushik
rest = {
    age: 25,
    city: Delhi
}
```

---

# 🚫 18. Mapping Star Pattern

Mapping patterns me:

```python
case {**rest}:
```

is valid.

But sequence-style `*rest` mapping syntax nahi hai.

Use:

```python
**rest
```

---

# 🔍 19. Nested Mapping Pattern

```python
match payload:
    case {
        "user": {
            "name": name,
            "age": age,
        }
    }:
        print(name, age)
```

Nested API payloads ke liye powerful.

---

# 🎛️ 20. Guard

Pattern match ke baad extra condition:

```python
match age:
    case x if x >= 18:
        print("adult")
    case _:
        print("minor")
```

Structure:

```text
case pattern if condition:
```

Flow:

```text
match pattern
    ↓
matched?
    ↓ yes
guard condition
    ↓
true → execute
false → next case
```

---

# 🧠 21. Pattern + Guard

```python
match user:
    case {"age": age} if age >= 18:
        print("adult")
    case {"age": age}:
        print("minor")
    case _:
        print("unknown")
```

Pattern extracts:

```text
age
```

Guard checks:

```text
age >= 18
```

---

# 🔢 22. Numeric Ranges with Guards

Pattern matching direct range syntax nahi deta.

Instead:

```python
match score:
    case x if x >= 90:
        grade = "A"
    case x if x >= 80:
        grade = "B"
    case x if x >= 70:
        grade = "C"
    case _:
        grade = "D"
```

---

# 🧩 23. `as` Pattern

Whole matched value ko bhi capture aur inner values ko bhi capture:

```python
match point:
    case (x, y) as point:
        print("point:", point)
        print("x:", x)
        print("y:", y)
```

Input:

```python
(10, 20)
```

captures:

```text
point = (10, 20)
x = 10
y = 20
```

---

# 🔀 24. OR + `as`

```python
match value:
    case (x, y) | [x, y]:
        print(x, y)
```

Important:

OR pattern ke alternatives ko compatible bindings produce karne chahiye.

This works conceptually because both alternatives bind:

```text
x
y
```

Same logical names.

---

# 🎯 25. Class Pattern

Custom class ke structure ko match kar sakte ho.

```python
class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
```

Then:

```python
match point:
    case Point(x, y):
        print(x, y)
```

---

# 🧠 26. `__match_args__`

Positional class patterns ka behavior `__match_args__` se connected hai.

```python
class Point:
    __match_args__ = ("x", "y")

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
```

Now:

```python
case Point(x, y):
```

means conceptually:

```text
x → point.x
y → point.y
```

---

# 🪄 27. Dataclass + Class Pattern

Dataclasses pattern matching ke saath naturally work karte hain.

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int
```

Then:

```python
match point:
    case Point(0, 0):
        print("origin")
    case Point(x, 0):
        print("x-axis", x)
    case Point(0, y):
        print("y-axis", y)
    case Point(x, y):
        print("point", x, y)
```

🔥 Very readable.

---

# 🧱 28. Keyword Class Patterns

```python
match point:
    case Point(x=0, y=0):
        print("origin")
```

This avoids positional dependence.

---

# 🏗️ 29. Nested Class Patterns

```python
@dataclass
class Address:
    city: str


@dataclass
class User:
    name: str
    address: Address
```

Match:

```python
match user:
    case User(
        name=name,
        address=Address(city=city),
    ):
        print(name, city)
```

---

# 🧠 30. Class Pattern + Guard

```python
match user:
    case User(name=name, address=Address(city=city)) if city == "Delhi":
        print(f"{name} is in Delhi")
    case User(name=name):
        print(f"{name} is elsewhere")
```

---

# 🧬 31. Enum Pattern

Enums ke saath qualified names useful hain:

```python
from enum import Enum

class Status(Enum):
    ACTIVE = "active"
    BLOCKED = "blocked"
```

Match:

```python
match status:
    case Status.ACTIVE:
        print("active")
    case Status.BLOCKED:
        print("blocked")
```

Qualified names important hain because bare names capture patterns ho sakte hain.

---

# 🔗 32. Combining Patterns

Ek single case me combine kar sakte ho:

```python
match payload:
    case {
        "type": "user",
        "user": {
            "name": name,
            "age": age,
        },
    } if age >= 18:
        print("adult user:", name)

    case {
        "type": "user",
        "user": {
            "name": name,
            "age": age,
        },
    }:
        print("minor user:", name)

    case _:
        print("unknown payload")
```

---

# 🧠 33. Match Is Not Just `switch`

Traditional switch:

```text
exact value matching
```

Python pattern matching:

```text
value
+
shape
+
structure
+
destructuring
+
conditions
```

Example:

```python
case [x, y]
```

checks both:

```text
sequence shape
+
captures values
```

---

# 🚦 34. Match vs If/Elif

### `if`

Best when:

```python
if age >= 18:
```

condition-centric logic.

### `match`

Best when:

```python
match event:
    case {"type": "login"}:
    case {"type": "logout"}:
    case {"type": "message"}:
```

shape/state dependent branching.

---

# 🧠 35. Structural Destructuring

Pattern matching ka key idea:

```text
Input:
{
    "user": {
        "name": "A",
        "age": 25
    }
}
```

Pattern:

```python
{
    "user": {
        "name": name,
        "age": age
    }
}
```

Result:

```text
name → "A"
age  → 25
```

🔥 Match + destructuring together.

---

# 🧩 36. Sequence Matching Details

Sequence pattern:

```python
case [a, b, c]:
```

requires a compatible sequence length.

But strings are not matched as arbitrary character sequences by sequence patterns.

Example intuition:

```python
case [a, b]:
```

doesn't mean:

```text
"AB"
```

as a generic two-element character sequence.

---

# 🗂️ 37. Mapping Matching Details

Mapping patterns work with mapping-like objects.

Pattern:

```python
case {"id": user_id}:
```

means the key must be present.

It doesn't require exactly one key.

Extra mapping keys can remain.

---

# 🧠 38. Capture Variables Scope

Captured variables are normal Python variables once a case succeeds.

Example:

```python
match data:
    case {"name": name}:
        print(name)
```

The variable is available after successful execution of that case.

But don't design code around a variable being available from an unsuccessful case.

---

# ⚠️ 39. Case Ordering Matters

Cases top-to-bottom evaluate hote hain.

Bad:

```python
match value:
    case _:
        print("anything")
    case 1:
        print("one")
```

`case 1` unreachable ho jayega.

Better:

```python
match value:
    case 1:
        print("one")
    case _:
        print("anything")
```

🧠 General rule:

```text
Specific patterns
      ↓
More general patterns
      ↓
Wildcard
```

---

# 🚨 40. Irrefutable Cases

Some patterns can match everything.

Examples:

```python
case _:
case x:
```

These are broadly irrefutable.

A broad case placed too early can make later cases unreachable.

---

# 🧪 41. Output Prediction #1

```python
x = 10

match x:
    case value:
        print("A", value)
    case 10:
        print("B")
```

Answer:

```text
A 10
```

Because:

```python
case value
```

capture pattern hai aur broadly matches.

---

# 🧪 42. Output Prediction #2

```python
x = [1, 2, 3]

match x:
    case [a, b]:
        print("two")
    case [a, *rest]:
        print("many", a, rest)
```

Answer:

```text
many 1 [2, 3]
```

---

# 🧪 43. Output Prediction #3

```python
data = {"name": "A", "age": 20}

match data:
    case {"name": name}:
        print(name)
```

Answer:

```text
A
```

Because extra `"age"` key doesn't prevent a mapping pattern from matching.

---

# 🏗️ 44. Production Example — Event Router

```python
def handle_event(event: dict) -> str:
    match event:
        case {"type": "login", "user_id": user_id}:
            return f"Login: {user_id}"

        case {"type": "logout", "user_id": user_id}:
            return f"Logout: {user_id}"

        case {
            "type": "message",
            "user_id": user_id,
            "text": text,
        } if text:
            return f"Message from {user_id}: {text}"

        case _:
            return "Unknown event"
```

Architecture:

```text
Incoming Event
      ↓
match
      ├── login
      ├── logout
      ├── message
      └── unknown
```

---

# 🛒 45. Production Example — API Response

```python
def parse_response(response: dict) -> str:
    match response:
        case {"ok": True, "data": data}:
            return f"Success: {data}"

        case {
            "ok": False,
            "error": {
                "code": code,
                "message": message,
            },
        }:
            return f"Error {code}: {message}"

        case _:
            return "Malformed response"
```

Nested mapping matching makes API parsing readable.

---

# 🧠 46. Production Example — Command Parser

```python
def parse_command(command: str) -> tuple[str, str | None]:
    parts = command.split()

    match parts:
        case ["quit"]:
            return ("quit", None)

        case ["echo", text]:
            return ("echo", text)

        case ["move", direction, distance]:
            return ("move", f"{direction}:{distance}")

        case _:
            return ("unknown", None)
```

Input:

```text
quit
echo hello
move north 10
```

Pattern directly command structure represent karta hai.

---

# 🤖 47. Production Example — AST-Like Structures

```python
@dataclass
class Number:
    value: int


@dataclass
class Add:
    left: object
    right: object
```

Evaluator:

```python
def evaluate(node):
    match node:
        case Number(value):
            return value

        case Add(left, right):
            return evaluate(left) + evaluate(right)

        case _:
            raise TypeError("unknown node")
```

🔥 Compiler/interpreter-style code me pattern matching very powerful hai.

---

# 🧬 48. Recursive Pattern Matching

Same `evaluate()` recursive structures ke saath:

```text
Add
 ├── Number
 └── Add
      ├── Number
      └── Number
```

Pattern:

```python
case Add(left, right):
```

then:

```python
evaluate(left)
evaluate(right)
```

---

# 🏛️ 49. Pattern Matching with Dataclass Hierarchy

```python
@dataclass
class Event:
    pass


@dataclass
class Login(Event):
    user_id: int


@dataclass
class Message(Event):
    user_id: int
    text: str
```

Then:

```python
match event:
    case Login(user_id):
        print("login", user_id)

    case Message(user_id, text):
        print("message", user_id, text)
```

Object type + structure dono match ho sakte hain.

---

# 🧠 50. Guards vs Separate Cases

Could write:

```python
match age:
    case x if x >= 18:
        ...
    case _:
        ...
```

instead of:

```python
if age >= 18:
    ...
```

Question always ask:

```text
Is this logic actually structural?
```

Agar nahi:

```text
if may be clearer.
```

---

# 🧩 51. Match `_` vs Named Capture

```python
case _:
```

means:

```text
match anything, don't capture
```

```python
case value:
```

means:

```text
match anything, capture into value
```

Difference:

```text
_       → discard
value   → capture
```

---

# 🎯 52. `match` Subject Can Be Any Object

```python
match user:
```

Subject can be:

```text
int
str
list
tuple
dict
object
dataclass
enum
custom class
```

Pattern determines how matching works.

---

# 🪄 53. Assignment vs Capture

Pattern matching:

```python
case x:
```

doesn't compare:

```python
x == value
```

Instead:

```text
value → x
```

This distinction is one of the biggest beginner traps.

---

# 🔥 54. Pattern Categories

```text
🎯 Literal
    ├── 10
    ├── "hello"
    ├── True
    └── None

🧩 Capture
    └── x

🔀 OR
    └── p1 | p2

🧵 Sequence
    ├── [a, b]
    └── [first, *rest]

🗂️ Mapping
    ├── {"id": id}
    └── {"user": {"name": name}}

🏛️ Class
    └── User(name, age)

🎛️ Guard
    └── case x if condition

🔗 AS
    └── (x, y) as point

🎯 Wildcard
    └── _
```

---

# ⚖️ 55. Pattern Matching vs Destructuring

Pattern matching is more than unpacking.

Normal unpacking:

```python
x, y = point
```

Pattern matching:

```python
match point:
    case (x, y):
        ...
```

Difference:

```text
unpacking
    ↓
assumes expected shape

match
    ↓
checks shape before destructuring
```

---

# 🧠 56. Pattern Matching vs Dictionary `.get()`

Traditional:

```python
name = data.get("name")
```

Pattern:

```python
match data:
    case {"name": name}:
        ...
```

Pattern version becomes more valuable when multiple structural fields matter:

```python
case {
    "type": "user",
    "user": {
        "name": name,
        "age": age,
    }
}
```

---

# 🛡️ 57. Validation Through Matching

Pattern matching can enforce structural requirements.

Example:

```python
match payload:
    case {
        "id": int(user_id),
        "name": str(name),
    }:
        print(user_id, name)
```

This uses **value/type patterns** to ensure the extracted values have expected runtime types.

If the actual value doesn't match, the case fails.

🔥 Useful lightweight runtime structural checks.

---

# 🧬 58. Type Patterns

Example:

```python
match value:
    case int(x):
        print("integer:", x)

    case str(text):
        print("string:", text)

    case _:
        print("other")
```

Conceptually:

```text
runtime type check
+
capture
```

---

# 🧠 59. Boolean vs Integer Awareness

Python's `bool` is closely related to `int` at runtime.

When using type patterns and literals, carefully consider case ordering and the actual matching semantics.

For example:

```python
match value:
    case bool(flag):
        ...
    case int(number):
        ...
```

can distinguish booleans before integers.

---

# 🧩 60. Type + Structure Pattern

```python
match data:
    case list([a, b]):
        print(a, b)
```

More commonly simply:

```python
case [a, b]:
```

But type patterns can be composed when explicit runtime types matter.

---

# 🎯 61. Guard with Captured Type

```python
match value:
    case int(number) if number > 100:
        print("large integer")
    case int(number):
        print("small integer")
    case _:
        print("other")
```

---

# 🧠 62. Exhaustiveness Thinking

Python doesn't enforce exhaustiveness the way some languages do.

Still, good design should consider:

```text
Did I handle every meaningful case?
```

For finite domains:

```python
match status:
    case Status.ACTIVE:
        ...
    case Status.BLOCKED:
        ...
    case Status.PENDING:
        ...
```

A final:

```python
case _:
```

can be useful for defensive behavior.

Static analyzers may provide additional unreachable/exhaustiveness diagnostics depending on configuration and type information.

---

# 🚨 63. Common Mistake — Using `if` Inside Every Case

Bad:

```python
match event:
    case event:
        if event["type"] == "login":
            ...
        elif event["type"] == "logout":
            ...
```

This defeats the structural benefit.

Better:

```python
match event:
    case {"type": "login"}:
        ...
    case {"type": "logout"}:
        ...
```

---

# 🚨 64. Common Mistake — Wildcard First

Bad:

```python
match value:
    case _:
        ...
    case 1:
        ...
```

Later cases can't meaningfully run.

---

# 🚨 65. Common Mistake — Bare Constant Name

Bad conceptual expectation:

```python
OK = 200

match status:
    case OK:
        ...
```

Remember:

```text
bare name → capture pattern
```

Use:

```python
case 200:
```

or:

```python
class Status:
    OK = 200

case Status.OK:
```

---

# 🚨 66. Common Mistake — Overusing Guards

This:

```python
match value:
    case x if x > 10:
        ...
```

may be perfectly valid.

But if the entire problem is just a boolean condition:

```python
if value > 10:
```

is often clearer.

Use pattern matching when structure is central.

---

# 🚨 67. Common Mistake — Huge Nested Patterns

Pattern matching powerful hai, but unreadable mega-pattern avoid karo.

Instead of:

```python
case {
    "a": {
        "b": {
            "c": {
                "d": ...
            }
        }
    }
}
```

Sometimes:

```text
validate boundary
    ↓
normalize data
    ↓
match smaller structure
```

is cleaner.

---

# 🧠 68. Best Practices

```text
✅ specific → general case ordering
✅ use `_` as fallback when appropriate
✅ use OR for same behavior
✅ use guards for extra conditions
✅ use class patterns for domain models
✅ use mapping patterns for event/API payloads
✅ use sequence patterns for commands/parser input
✅ keep patterns readable
✅ normalize highly messy external data first
✅ use if/elif when structure is not the main concern
```

---

# 🏭 69. Production Architecture Pattern

```text
External Input
      ↓
Validation / Normalization
      ↓
Pattern Matching
      ├── Event A
      ├── Event B
      ├── Event C
      └── Unknown
      ↓
Domain Action
      ↓
Response
```

Pattern matching is especially effective as a **boundary/router**.

---

# 🔥 70. Full Production Example

```python
from dataclasses import dataclass
from enum import Enum


class EventType(Enum):
    LOGIN = "login"
    LOGOUT = "logout"


@dataclass
class LoginEvent:
    user_id: int


@dataclass
class LogoutEvent:
    user_id: int


def handle_event(event: LoginEvent | LogoutEvent) -> str:
    match event:
        case LoginEvent(user_id):
            return f"User {user_id} logged in"

        case LogoutEvent(user_id):
            return f"User {user_id} logged out"

        case _:
            return "Unknown event"
```

Flow:

```text
Event object
    ↓
match
    ├── LoginEvent
    └── LogoutEvent
```

---

# 🧠 71. Pattern Matching Mental Model

```text
                 🎯 MATCH
                    │
                    ↓
                  value
                    │
         ┌──────────┼───────────┐
         ↓          ↓           ↓
      Literal    Structure     Type
         │          │           │
         │      ┌───┼────┐      │
         │      ↓   ↓    ↓      │
         │   List Dict Class     │
         │      │    │    │      │
         └──────┴────┴────┴──────┘
                    │
                    ↓
                 Capture
                    │
                    ↓
                  Guard
                    │
                    ↓
                 Action
```

---

# 🧠 72. One Sentence Mental Model

> **`match/case` Python me value ke structure aur pattern ko check karke, matching data ko destructure/capture karke, optional guard ke through correct branch execute karta hai.**

---

# 🎯 73. Quick Syntax Cheat Sheet

```python
# Literal
case 10:

# Wildcard
case _:

# Capture
case value:

# OR
case 1 | 2 | 3:

# Sequence
case [a, b]:

# Star sequence
case [first, *rest]:

# Mapping
case {"id": user_id}:

# Nested mapping
case {"user": {"name": name}}:

# Guard
case x if x > 10:

# AS
case (x, y) as point:

# Class
case User(name, age):

# Keyword class
case User(name=name, age=age):

# Type pattern
case int(value):

# Combined
case {
    "type": "user",
    "age": int(age),
} if age >= 18:
```

---

# 🏆 74. Mastery Checklist

```text
□ match
□ case
□ wildcard _
□ literal patterns
□ capture patterns
□ bare-name capture trap
□ qualified value patterns
□ OR patterns
□ sequence patterns
□ starred sequence patterns
□ nested sequence patterns
□ mapping patterns
□ **rest mapping capture
□ nested mappings
□ guards
□ as-pattern
□ class patterns
□ __match_args__
□ dataclass patterns
□ keyword class patterns
□ enum patterns
□ type patterns
□ type + guard
□ nested class patterns
□ recursive matching
□ event routing
□ API response parsing
□ command parsing
□ AST/interpreter matching
□ case ordering
□ unreachable broad cases
□ exhaustiveness thinking
□ match vs if/elif
□ production best practices
```

---

# 🚀 75. Final Master Flow

```text
                 INPUT VALUE
                      ↓
                   match
                      ↓
       ┌──────────────┼──────────────┐
       ↓              ↓              ↓
    Literal       Structure         Type
       │              │              │
       │        ┌─────┼─────┐        │
       │        ↓     ↓     ↓        │
       │     Sequence Map  Class      │
       │        │     │     │         │
       └────────┴─────┴─────┴─────────┘
                      ↓
                   Capture
                      ↓
                    Guard
                      ↓
                    Action
                      ↓
                    Result
```

### 🔥 Golden Rule

```text
if/elif  → condition-driven branching

match/case → structure-driven branching
```

Pattern matching ka real power tab aata hai jab input ka **shape + type + nested structure + values** branch decide karte hain.
