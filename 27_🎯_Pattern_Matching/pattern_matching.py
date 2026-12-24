"""
🐍 Python Pattern Matching — Deep Dive Runnable Lab

Run:
    python pattern_matching.py

Covers:
- match / case
- literal patterns
- wildcard
- capture patterns
- OR patterns
- sequence patterns
- starred sequence patterns
- mapping patterns
- nested mapping patterns
- guards
- as-pattern
- class patterns
- dataclass patterns
- enum patterns
- type patterns
- type + guard
- recursive AST-style matching
- event routing
- API response parsing
- command parsing
- common mistakes
- output prediction
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 76)
    print(title)
    print("=" * 76)


def attempt(label: str, func) -> None:
    try:
        result = func()
        print(f"{label}: {result}")
    except Exception as exc:
        print(f"{label}: {type(exc).__name__}: {exc}")


# ============================================================
# 01. BASIC MATCH / CASE
# ============================================================

def basic_match_demo() -> None:
    section("01 🎯 Basic match / case")

    for status in [200, 404, 500, 302]:
        match status:
            case 200:
                result = "OK"
            case 404:
                result = "Not Found"
            case 500:
                result = "Server Error"
            case _:
                result = "Other"

        print(status, "→", result)


# ============================================================
# 02. LITERAL PATTERNS
# ============================================================

def literal_demo() -> None:
    section("02 🔢 Literal Patterns")

    values = [0, 1, "yes", "no", True, False, None]

    for value in values:
        match value:
            case 0:
                result = "zero"
            case 1:
                result = "one"
            case "yes":
                result = "yes string"
            case "no":
                result = "no string"
            case True:
                result = "true"
            case False:
                result = "false"
            case None:
                result = "none"
            case _:
                result = "other"

        print(repr(value), "→", result)


# ============================================================
# 03. WILDCARD
# ============================================================

def wildcard_demo() -> None:
    section("03 🕳️ Wildcard _")

    for value in [10, "hello", [1, 2], None]:
        match value:
            case 10:
                print("specific:", value)
            case _:
                print("fallback matched")


# ============================================================
# 04. OR PATTERN
# ============================================================

def or_pattern_demo() -> None:
    section("04 🔀 OR Pattern")

    statuses = [200, 201, 204, 400, 401, 404, 500]

    for status in statuses:
        match status:
            case 200 | 201 | 204:
                result = "success"
            case 400 | 401 | 404:
                result = "client error"
            case 500:
                result = "server error"
            case _:
                result = "other"

        print(status, "→", result)


# ============================================================
# 05. CAPTURE PATTERN
# ============================================================

def capture_pattern_demo() -> None:
    section("05 🏷️ Capture Pattern")

    value = 42

    match value:
        case captured:
            print("captured:", captured)

    # Important:
    # `case captured:` captures the value.
    # It does NOT compare against an already-existing variable.


# ============================================================
# 06. BARE CONSTANT NAME TRAP
# ============================================================

OK = 200


class Status:
    OK = 200


def bare_name_trap_demo() -> None:
    section("06 ⚠️ Bare Name vs Qualified Value Pattern")

    status = 200

    print("Bare name `OK` is a capture pattern, so don't use it as if")
    print("it were an ordinary constant comparison.")

    # The following would make OK a capture pattern and can cause
    # unreachable / syntax-related pattern issues:
    #
    # match status:
    #     case OK:
    #         ...

    match status:
        case Status.OK:
            print("qualified constant matched")


# ============================================================
# 07. SEQUENCE PATTERN
# ============================================================

def sequence_demo() -> None:
    section("07 🧵 Sequence Patterns")

    values = [
        [1, 2],
        [1, 2, 3],
        ["a", "b"],
        [],
    ]

    for value in values:
        match value:
            case [1, 2]:
                result = "exact [1, 2]"
            case [1, 2, 3]:
                result = "exact triple"
            case [first, second]:
                result = f"two values: {first}, {second}"
            case []:
                result = "empty"
            case _:
                result = "other"

        print(value, "→", result)


# ============================================================
# 08. STARRED SEQUENCE
# ============================================================

def starred_sequence_demo() -> None:
    section("08 ⭐ Starred Sequence Pattern")

    values = [
        [1, 2, 3, 4],
        ["a"],
        [10, 20],
    ]

    for value in values:
        match value:
            case [first, *rest]:
                print(
                    f"{value} → first={first}, rest={rest}"
                )


# ============================================================
# 09. STARRED MIDDLE
# ============================================================

def starred_middle_demo() -> None:
    section("09 🪄 Starred Pattern in the Middle")

    values = [
        [1, 2, 3, 4, 5],
        ["first", "last"],
        [10, 20, 30],
    ]

    for value in values:
        match value:
            case [first, *middle, last]:
                print(
                    f"{value} → first={first}, "
                    f"middle={middle}, last={last}"
                )


# ============================================================
# 10. NESTED SEQUENCE
# ============================================================

def nested_sequence_demo() -> None:
    section("10 🪆 Nested Sequence Pattern")

    data = [
        [1, 2],
        [3, 4],
    ]

    match data:
        case [[x, y], [a, b]]:
            print("x =", x)
            print("y =", y)
            print("a =", a)
            print("b =", b)
        case _:
            print("no match")


# ============================================================
# 11. MAPPING PATTERN
# ============================================================

def mapping_demo() -> None:
    section("11 🗂️ Mapping Pattern")

    users = [
        {
            "name": "Kaushik",
            "age": 25,
        },
        {
            "name": "Aman",
            "age": 17,
            "city": "Delhi",
        },
        {
            "city": "Mumbai",
        },
    ]

    for user in users:
        match user:
            case {"name": name, "age": age}:
                print(
                    f"{user} → name={name}, age={age}"
                )
            case {"name": name}:
                print(
                    f"{user} → name only={name}"
                )
            case _:
                print(f"{user} → unknown")


# ============================================================
# 12. REST MAPPING
# ============================================================

def mapping_rest_demo() -> None:
    section("12 📦 Mapping **rest")

    data = {
        "name": "Kaushik",
        "age": 25,
        "city": "Delhi",
        "role": "admin",
    }

    match data:
        case {"name": name, **rest}:
            print("name:", name)
            print("rest:", rest)


# ============================================================
# 13. NESTED MAPPING
# ============================================================

def nested_mapping_demo() -> None:
    section("13 🪆 Nested Mapping")

    payload = {
        "user": {
            "name": "Kaushik",
            "age": 25,
        }
    }

    match payload:
        case {
            "user": {
                "name": name,
                "age": age,
            }
        }:
            print("name:", name)
            print("age:", age)
        case _:
            print("invalid payload")


# ============================================================
# 14. GUARD
# ============================================================

def guard_demo() -> None:
    section("14 🎛️ Guards")

    ages = [5, 17, 18, 25]

    for age in ages:
        match age:
            case value if value >= 18:
                result = "adult"
            case _:
                result = "minor"

        print(age, "→", result)


# ============================================================
# 15. PATTERN + GUARD
# ============================================================

def mapping_guard_demo() -> None:
    section("15 🛡️ Mapping + Guard")

    users = [
        {"name": "A", "age": 30},
        {"name": "B", "age": 15},
        {"name": "C"},
    ]

    for user in users:
        match user:
            case {"name": name, "age": age} if age >= 18:
                result = f"adult: {name}"
            case {"name": name, "age": age}:
                result = f"minor: {name}"
            case _:
                result = "unknown"

        print(user, "→", result)


# ============================================================
# 16. AS PATTERN
# ============================================================

def as_pattern_demo() -> None:
    section("16 🔗 as Pattern")

    point = (10, 20)

    match point:
        case (x, y) as original:
            print("original:", original)
            print("x:", x)
            print("y:", y)


# ============================================================
# 17. OR + CAPTURE
# ============================================================

def or_capture_demo() -> None:
    section("17 🔀 OR + Capture")

    values = [
        (1, 2),
        [3, 4],
        [5, 6, 7],
    ]

    for value in values:
        match value:
            case (x, y) | [x, y]:
                print(value, "→ pair:", x, y)
            case _:
                print(value, "→ not pair")


# ============================================================
# 18. TYPE PATTERNS
# ============================================================

def type_pattern_demo() -> None:
    section("18 🧬 Type Patterns")

    values = [10, "hello", 3.14, [1, 2], None]

    for value in values:
        match value:
            case int(number):
                result = f"int={number}"
            case str(text):
                result = f"str={text}"
            case float(number):
                result = f"float={number}"
            case list(items):
                result = f"list={items}"
            case None:
                result = "none"
            case _:
                result = "other"

        print(repr(value), "→", result)


# ============================================================
# 19. TYPE + GUARD
# ============================================================

def type_guard_demo() -> None:
    section("19 🧮 Type Pattern + Guard")

    values = [50, 101, "100", 3.5]

    for value in values:
        match value:
            case int(number) if number > 100:
                result = "large integer"
            case int(number):
                result = "small integer"
            case str(text) if text.isdigit():
                result = "numeric string"
            case _:
                result = "other"

        print(repr(value), "→", result)


# ============================================================
# 20. DATACLASS CLASS PATTERN
# ============================================================

@dataclass
class Point:
    x: int
    y: int


def dataclass_pattern_demo() -> None:
    section("20 📐 Dataclass Class Pattern")

    points = [
        Point(0, 0),
        Point(10, 0),
        Point(0, 20),
        Point(5, 7),
    ]

    for point in points:
        match point:
            case Point(0, 0):
                result = "origin"
            case Point(x, 0):
                result = f"x-axis at {x}"
            case Point(0, y):
                result = f"y-axis at {y}"
            case Point(x, y):
                result = f"point ({x}, {y})"

        print(point, "→", result)


# ============================================================
# 21. KEYWORD CLASS PATTERN
# ============================================================

def keyword_class_pattern_demo() -> None:
    section("21 🏷️ Keyword Class Pattern")

    point = Point(10, 20)

    match point:
        case Point(x=10, y=y):
            print("x is 10, y =", y)
        case _:
            print("other")


# ============================================================
# 22. NESTED CLASS PATTERN
# ============================================================

@dataclass
class Address:
    city: str


@dataclass
class User:
    name: str
    address: Address


def nested_class_pattern_demo() -> None:
    section("22 🪆 Nested Class Pattern")

    user = User(
        name="Kaushik",
        address=Address(city="Delhi"),
    )

    match user:
        case User(
            name=name,
            address=Address(city=city),
        ):
            print("name:", name)
            print("city:", city)
        case _:
            print("unknown")


# ============================================================
# 23. ENUM PATTERN
# ============================================================

class Status(Enum):
    ACTIVE = "active"
    BLOCKED = "blocked"
    PENDING = "pending"


def enum_pattern_demo() -> None:
    section("23 🏛️ Enum Pattern")

    statuses = [
        Status.ACTIVE,
        Status.BLOCKED,
        Status.PENDING,
    ]

    for status in statuses:
        match status:
            case Status.ACTIVE:
                result = "user can access"
            case Status.BLOCKED:
                result = "user blocked"
            case Status.PENDING:
                result = "awaiting approval"

        print(status, "→", result)


# ============================================================
# 24. EVENT ROUTER
# ============================================================

def handle_event(event: dict) -> str:
    match event:
        case {
            "type": "login",
            "user_id": user_id,
        }:
            return f"Login: {user_id}"

        case {
            "type": "logout",
            "user_id": user_id,
        }:
            return f"Logout: {user_id}"

        case {
            "type": "message",
            "user_id": user_id,
            "text": text,
        } if text:
            return f"Message from {user_id}: {text}"

        case _:
            return "Unknown event"


def event_router_demo() -> None:
    section("24 🚦 Production Event Router")

    events = [
        {"type": "login", "user_id": 10},
        {"type": "logout", "user_id": 10},
        {"type": "message", "user_id": 20, "text": "Hello"},
        {"type": "message", "user_id": 30, "text": ""},
        {"type": "unknown"},
    ]

    for event in events:
        print(event, "→", handle_event(event))


# ============================================================
# 25. API RESPONSE PARSER
# ============================================================

def parse_response(response: dict) -> str:
    match response:
        case {
            "ok": True,
            "data": data,
        }:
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


def api_response_demo() -> None:
    section("25 🌐 API Response Parsing")

    responses = [
        {
            "ok": True,
            "data": {"id": 1, "name": "Kaushik"},
        },
        {
            "ok": False,
            "error": {
                "code": 401,
                "message": "Unauthorized",
            },
        },
        {
            "unexpected": True,
        },
    ]

    for response in responses:
        print(response, "→", parse_response(response))


# ============================================================
# 26. COMMAND PARSER
# ============================================================

def parse_command(command: str) -> tuple[str, str | None]:
    parts = command.split()

    match parts:
        case ["quit"]:
            return "quit", None

        case ["echo", text]:
            return "echo", text

        case ["move", direction, distance]:
            return "move", f"{direction}:{distance}"

        case _:
            return "unknown", None


def command_parser_demo() -> None:
    section("26 ⌨️ Command Parser")

    commands = [
        "quit",
        "echo hello",
        "move north 10",
        "invalid command",
    ]

    for command in commands:
        print(command, "→", parse_command(command))


# ============================================================
# 27. LIGHTWEIGHT STRUCTURAL VALIDATION
# ============================================================

def validate_payload(payload: object) -> bool:
    match payload:
        case {
            "id": int(user_id),
            "name": str(name),
        } if user_id > 0 and name.strip():
            return True

        case _:
            return False


def structural_validation_demo() -> None:
    section("27 🛡️ Structural Validation")

    payloads: list[object] = [
        {"id": 1, "name": "Kaushik"},
        {"id": "1", "name": "Kaushik"},
        {"id": 0, "name": "Kaushik"},
        {"id": 2, "name": ""},
        {"name": "Kaushik"},
    ]

    for payload in payloads:
        print(payload, "→ valid:", validate_payload(payload))


# ============================================================
# 28. AST-LIKE DOMAIN MODEL
# ============================================================

@dataclass
class Number:
    value: int


@dataclass
class Add:
    left: object
    right: object


def evaluate(node: object) -> int:
    match node:
        case Number(value):
            return value

        case Add(left, right):
            return evaluate(left) + evaluate(right)

        case _:
            raise TypeError(
                f"Unknown node: {type(node).__name__}"
            )


def ast_pattern_demo() -> None:
    section("28 🌳 Recursive AST-Style Matching")

    expression = Add(
        Number(10),
        Add(
            Number(20),
            Number(30),
        ),
    )

    print("expression:", expression)
    print("result:", evaluate(expression))


# ============================================================
# 29. CASE ORDERING
# ============================================================

def case_ordering_demo() -> None:
    section("29 ⚠️ Case Ordering")

    value = 10

    match value:
        case 10:
            result = "specific case first"
        case _:
            result = "fallback"

    print("value:", value)
    print("result:", result)

    print(
        "\n🧠 General rule:"
        "\nSpecific patterns → general patterns → wildcard"
    )


# ============================================================
# 30. IF VS MATCH
# ============================================================

def if_vs_match_demo() -> None:
    section("30 ⚖️ if/elif vs match/case")

    age = 21

    # Condition-driven logic
    if age >= 18:
        condition_result = "adult"
    else:
        condition_result = "minor"

    # Pattern-driven logic
    match age:
        case value if value >= 18:
            pattern_result = "adult"
        case _:
            pattern_result = "minor"

    print("if/elif:", condition_result)
    print("match/case:", pattern_result)

    print(
        "\nUse if/elif when a simple condition is the main idea;"
        "\nuse match/case when structure and shape are central."
    )


# ============================================================
# 31. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("31 🎯 Output Prediction")

    print(
        """
Q1:
x = 10

match x:
    case value:
        print(value)
    case 10:
        print("ten")

→ 10

Q2:
data = {"name": "A", "age": 20}

match data:
    case {"name": name}:
        print(name)

→ A

Q3:
values = [1, 2, 3]

match values:
    case [first, *rest]:
        print(first, rest)

→ 1 [2, 3]

Q4:
Point(0, 0) matched against:
case Point(0, 0)

→ origin
"""
    )


# ============================================================
# 32. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("32 🚨 Common Mistakes")

    print(
        """
❌ Putting `case _` before specific cases.

❌ Thinking `case x:` compares against an existing x.
   It is a capture pattern.

❌ Treating bare names like constants.

❌ Replacing every if/elif with match.

❌ Building giant unreadable nested patterns.

❌ Forgetting that mapping patterns may allow extra keys.

❌ Forgetting that OR-pattern alternatives need compatible
   variable bindings.

❌ Assuming Python enforces exhaustive matching automatically.
"""
    )


# ============================================================
# 33. MASTER SUMMARY
# ============================================================

def mastery_summary() -> None:
    section("33 🏆 Pattern Matching Master Mental Model")

    print(
        """
match value
    ↓
case pattern
    │
    ├── 🎯 Literal
    ├── 🏷️ Capture
    ├── 🔀 OR
    ├── 🧵 Sequence
    ├── 🗂️ Mapping
    ├── 🏛️ Class
    ├── 🧬 Type
    ├── 🔗 AS
    └── 🎛️ Guard
          ↓
       Action

Golden rule:
if/elif  → condition-driven branching
match    → structure-driven branching
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    basic_match_demo()
    literal_demo()
    wildcard_demo()
    or_pattern_demo()
    capture_pattern_demo()
    bare_name_trap_demo()
    sequence_demo()
    starred_sequence_demo()
    starred_middle_demo()
    nested_sequence_demo()
    mapping_demo()
    mapping_rest_demo()
    nested_mapping_demo()
    guard_demo()
    mapping_guard_demo()
    as_pattern_demo()
    or_capture_demo()
    type_pattern_demo()
    type_guard_demo()
    dataclass_pattern_demo()
    keyword_class_pattern_demo()
    nested_class_pattern_demo()
    enum_pattern_demo()
    event_router_demo()
    api_response_demo()
    command_parser_demo()
    structural_validation_demo()
    ast_pattern_demo()
    case_ordering_demo()
    if_vs_match_demo()
    prediction_demo()
    common_mistakes_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
