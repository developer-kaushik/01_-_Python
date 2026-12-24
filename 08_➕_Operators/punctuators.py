"""
🐍 Python Punctuators — Deep Dive Runnable Lab

Run:
    python punctuators.py

Covers:
- (), [], {}
- :, ,, ;, .
- =, :=, ->
- ...
- @
- arithmetic operators
- comparison operators
- bitwise operators
- augmented assignment
- / and * in function signatures
- *args / **kwargs
- iterable/dict unpacking
- indexing and slicing
- decorators
- matrix multiplication
- comprehensions
- f-strings
- match/case patterns
- tokenize module
- AST representation
- output prediction
- common mistakes
"""


from __future__ import annotations

import ast
import math
import tokenize
from dataclasses import dataclass
from io import BytesIO


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def attempt(label: str, func) -> None:
    try:
        result = func()
        print(f"{label}: {result}")
    except Exception as exc:
        print(f"{label}: {type(exc).__name__}: {exc}")


# ============================================================
# 01. PARENTHESES ()
# ============================================================

def parentheses_demo() -> None:
    section("01 🧩 Parentheses ()")

    grouped = (10 + 20) * 3
    tuple_value = (10, 20)

    def add(a: int, b: int) -> int:
        return a + b

    call_result = add(10, 20)

    print("grouped:", grouped)
    print("tuple:", tuple_value)
    print("function call:", call_result)


# ============================================================
# 02. COMMA CREATES TUPLE
# ============================================================

def comma_tuple_demo() -> None:
    section("02 🧠 Comma Creates Tuple")

    a = (10)
    b = (10,)

    print("a:", a, "type:", type(a).__name__)
    print("b:", b, "type:", type(b).__name__)

    c = 20,
    print("c:", c, "type:", type(c).__name__)


# ============================================================
# 03. SQUARE BRACKETS []
# ============================================================

def square_brackets_demo() -> None:
    section("03 🧩 Square Brackets []")

    items = ["python", "ai", "ml"]

    print("list:", items)
    print("index [0]:", items[0])
    print("slice [1:]:", items[1:])

    doubled = [
        item.upper()
        for item in items
    ]

    print("comprehension:", doubled)


# ============================================================
# 04. CURLY BRACES {}
# ============================================================

def curly_braces_demo() -> None:
    section("04 🧩 Curly Braces {}")

    mapping = {
        "name": "Kaushik",
        "age": 25,
    }

    unique = {
        "python",
        "ai",
        "python",
    }

    squares = {
        x: x * x
        for x in range(4)
    }

    print("dict:", mapping)
    print("set:", unique)
    print("dict comprehension:", squares)
    print("empty {} type:", type({}).__name__)
    print("empty set type:", type(set()).__name__)


# ============================================================
# 05. COLON :
# ============================================================

def colon_demo() -> None:
    section("05 🧠 Colon :")

    age = 25

    if age >= 18:
        print("if block starts after :")

    def greet(name: str) -> str:
        return f"Hello {name}"

    print(greet("Kaushik"))

    data = {
        "name": "Kaushik",
        "age": 25,
    }

    print("dict key/value:", data)

    values = [0, 1, 2, 3, 4]
    print("slice:", values[1:4])

    annotation: int = 100
    print("annotation value:", annotation)


# ============================================================
# 06. COMMA ,
# ============================================================

def comma_demo() -> None:
    section("06 🧩 Comma ,")

    values = [1, 2, 3]
    point = (10, 20)

    print("list separator:", values)
    print("tuple separator:", point)

    def add(a: int, b: int) -> int:
        return a + b

    print("function args:", add(1, 2))

    x, y = 10, 20
    print("multiple assignment:", x, y)


# ============================================================
# 07. SEMICOLON ;
# ============================================================

def semicolon_demo() -> None:
    section("07 🧩 Semicolon ;")

    x = 10; y = 20; result = x + y

    print("x:", x)
    print("y:", y)
    print("result:", result)

    print(
        "⚠️ Valid syntax, but separate lines are usually clearer."
    )


# ============================================================
# 08. DOT .
# ============================================================

def dot_demo() -> None:
    section("08 🔗 Dot .")

    text = "python"

    print("method call:", text.upper())
    print("attribute example:", math.pi)

    user = {
        "name": "Kaushik"
    }

    print(
        "dictionary access uses []:",
        user["name"],
    )

    print(
        "\nDot is mainly attribute/qualified-name access in expressions."
    )


# ============================================================
# 09. ASSIGNMENT =
# ============================================================

def assignment_demo() -> None:
    section("09 📌 Assignment =")

    value = 10
    print("value:", value)

    values = [1, 2]
    alias = values

    alias.append(3)

    print("values:", values)
    print("alias:", alias)
    print("same object:", values is alias)


# ============================================================
# 10. EQUALITY ==
# ============================================================

def equality_demo() -> None:
    section("10 ⚖️ Equality ==")

    a = [1, 2]
    b = [1, 2]

    print("a == b:", a == b)
    print("a is b:", a is b)


# ============================================================
# 11. WALRUS :=
# ============================================================

def walrus_demo() -> None:
    section("11 🦦 Assignment Expression :=")

    numbers = [1, 2, 3, 4, 5]

    if (count := len(numbers)) > 3:
        print("count:", count)

    text = "Python"

    if (length := len(text)):
        print("length:", length)


# ============================================================
# 12. RETURN ARROW ->
# ============================================================

def arrow_demo() -> None:
    section("12 ➡️ Return Annotation ->")

    def multiply(
        a: int,
        b: int,
    ) -> int:
        return a * b

    print("result:", multiply(6, 7))
    print("annotations:", multiply.__annotations__)


# ============================================================
# 13. ELLIPSIS ...
# ============================================================

def ellipsis_demo() -> None:
    section("13 ... Ellipsis")

    value = ...

    print("value:", value)
    print("type:", type(value).__name__)
    print("is Ellipsis:", value is Ellipsis)

    def placeholder() -> None:
        ...

    print("placeholder function:", placeholder())


# ============================================================
# 14. DECORATOR @
# ============================================================

def decorator_demo() -> None:
    section("14 🪄 Decorator @")

    def logger(func):
        def wrapper(*args, **kwargs):
            print(
                f"calling {func.__name__}"
            )
            return func(*args, **kwargs)

        return wrapper

    @logger
    def greet(name: str) -> str:
        return f"Hello {name}"

    print(greet("Kaushik"))

    print(
        "\nConceptually:"
        "\n@logger + def greet(...)"
        "\n≈ greet = logger(greet)"
    )


# ============================================================
# 15. MATRIX MULTIPLICATION @
# ============================================================

def matrix_multiplication_demo() -> None:
    section("15 🧮 Matrix Multiplication @")

    try:
        import numpy as np
    except ImportError:
        print(
            "NumPy not installed; showing operator syntax concept only."
        )
        print("A @ B means matrix multiplication for compatible objects.")

        class Matrix:
            def __matmul__(self, other):
                return f"MATMUL({other})"

        print(Matrix() @ "B")
        return

    A = np.array([
        [1, 2],
        [3, 4],
    ])

    B = np.array([
        [5, 6],
        [7, 8],
    ])

    print("A:")
    print(A)

    print("B:")
    print(B)

    print("A @ B:")
    print(A @ B)


# ============================================================
# 16. ARITHMETIC OPERATORS
# ============================================================

def arithmetic_demo() -> None:
    section("16 ➕ Arithmetic Operators")

    a = 10
    b = 3

    print("+ :", a + b)
    print("- :", a - b)
    print("* :", a * b)
    print("/ :", a / b)
    print("//:", a // b)
    print("% :", a % b)
    print("**:", a ** b)


# ============================================================
# 17. UNARY + AND -
# ============================================================

def unary_demo() -> None:
    section("17 ➕➖ Unary + / -")

    x = 10

    print("+x:", +x)
    print("-x:", -x)


# ============================================================
# 18. COMPARISON OPERATORS
# ============================================================

def comparison_demo() -> None:
    section("18 ⚖️ Comparison Operators")

    a = 10
    b = 20

    print("a == b:", a == b)
    print("a != b:", a != b)
    print("a < b :", a < b)
    print("a > b :", a > b)
    print("a <= b:", a <= b)
    print("a >= b:", a >= b)


# ============================================================
# 19. BITWISE OPERATORS
# ============================================================

def bitwise_demo() -> None:
    section("19 🔢 Bitwise Operators")

    a = 5
    b = 3

    print("a & b :", a & b)
    print("a | b :", a | b)
    print("a ^ b :", a ^ b)
    print("~a    :", ~a)
    print("a << 1:", a << 1)
    print("a >> 1:", a >> 1)


# ============================================================
# 20. AUGMENTED ASSIGNMENT
# ============================================================

def augmented_assignment_demo() -> None:
    section("20 🔄 Augmented Assignment")

    x = 10

    x += 2
    print("+= :", x)

    x -= 1
    print("-= :", x)

    x *= 2
    print("*= :", x)

    x /= 2
    print("/= :", x)

    x //= 2
    print("//=:", x)

    x %= 2
    print("%= :", x)

    x += 10
    x **= 2
    print("**=:", x)


# ============================================================
# 21. AUGMENTED BITWISE ASSIGNMENT
# ============================================================

def augmented_bitwise_demo() -> None:
    section("21 🔧 Augmented Bitwise Assignment")

    x = 5

    x &= 3
    print("&= :", x)

    x |= 8
    print("|= :", x)

    x ^= 2
    print("^= :", x)

    x <<= 1
    print("<<=:", x)

    x >>= 1
    print(">>=:", x)


# ============================================================
# 22. *args
# ============================================================

def star_args_demo() -> None:
    section("22 ⭐ *args")

    def total(*numbers: int) -> int:
        return sum(numbers)

    print(total(1, 2, 3, 4))

    values = [10, 20, 30]

    print(
        "unpacked:",
        total(*values),
    )


# ============================================================
# 23. **kwargs
# ============================================================

def double_star_demo() -> None:
    section("23 ⭐ **kwargs")

    def show(**kwargs) -> None:
        print("kwargs:", kwargs)

    show(
        name="Kaushik",
        role="developer",
    )

    data = {
        "name": "Kaushik",
        "role": "developer",
    }

    show(**data)


# ============================================================
# 24. ITERABLE UNPACKING *
# ============================================================

def iterable_unpacking_demo() -> None:
    section("24 📦 Iterable Unpacking *")

    values = [1, 2, 3]

    combined = [
        0,
        *values,
        4,
    ]

    print("combined:", combined)

    first, *middle, last = [
        10,
        20,
        30,
        40,
        50,
    ]

    print("first:", first)
    print("middle:", middle)
    print("last:", last)


# ============================================================
# 25. DICT UNPACKING **
# ============================================================

def dict_unpacking_demo() -> None:
    section("25 📦 Dictionary Unpacking **")

    defaults = {
        "theme": "dark",
        "language": "python",
    }

    overrides = {
        "theme": "light",
    }

    config = {
        **defaults,
        **overrides,
    }

    print("config:", config)


# ============================================================
# 26. POSITIONAL-ONLY /
# ============================================================

def positional_only_demo() -> None:
    section("26 🧭 Positional-Only /")

    def add(a: int, b: int, /) -> int:
        return a + b

    print("add(10, 20):", add(10, 20))

    attempt(
        "keyword call",
        lambda: add(**{"a": 10, "b": 20}),  # type: ignore[call-arg]
    )


# ============================================================
# 27. KEYWORD-ONLY *
# ============================================================

def keyword_only_demo() -> None:
    section("27 🧭 Keyword-Only *")

    def configure(
        name: str,
        *,
        debug: bool = False,
    ) -> str:
        return f"{name}, debug={debug}"

    print(
        configure(
            "app",
            debug=True,
        )
    )

    attempt(
        "keyword debug",
        lambda: configure("app", debug=True),
    )


# ============================================================
# 28. / + *
# ============================================================

def parameter_separator_demo() -> None:
    section("28 🧩 / + * Function Signature")

    def function(
        a,
        /,
        b,
        *,
        c,
    ):
        return a, b, c

    print(
        function(
            1,
            2,
            c=3,
        )
    )

    print(
        """
a → positional-only
b → positional or keyword
c → keyword-only
"""
    )


# ============================================================
# 29. INDEXING + SLICING
# ============================================================

def indexing_slicing_demo() -> None:
    section("29 🔎 Indexing + Slicing")

    items = [
        "a",
        "b",
        "c",
        "d",
        "e",
    ]

    print("[0]:", items[0])
    print("[-1]:", items[-1])
    print("[1:4]:", items[1:4])
    print("[:3]:", items[:3])
    print("[2:]:", items[2:])
    print("[::2]:", items[::2])
    print("[::-1]:", items[::-1])


# ============================================================
# 30. NESTED ACCESS
# ============================================================

def nested_access_demo() -> None:
    section("30 🪆 Nested Access")

    users = [
        {
            "profile": {
                "name": "Kaushik",
            }
        }
    ]

    print(
        users[0]["profile"]["name"]
    )


# ============================================================
# 31. F-STRING PUNCTUATION
# ============================================================

def f_string_demo() -> None:
    section("31 📝 f-String Punctuation")

    name = "Kaushik"
    age = 25

    message = f"{name} is {age} years old"

    print(message)

    value = 1234.5678

    print(
        f"formatted: {value:.2f}"
    )


# ============================================================
# 32. LAMBDA COLON
# ============================================================

def lambda_punctuation_demo() -> None:
    section("32 🪄 Lambda + Colon")

    square = lambda x: x * x

    print("square:", square(6))


# ============================================================
# 33. COMPREHENSION PUNCTUATION
# ============================================================

def comprehension_punctuation_demo() -> None:
    section("33 🧩 Comprehension Syntax")

    values = [1, 2, 3, 4, 5]

    doubled = [
        value * 2
        for value in values
        if value % 2 == 0
    ]

    print("doubled evens:", doubled)

    mapping = {
        value: value * value
        for value in values
    }

    print("mapping:", mapping)


# ============================================================
# 34. MATCH / CASE PUNCTUATION
# ============================================================

def match_punctuation_demo() -> None:
    section("34 🎯 match / case Punctuation")

    value = [10, 20]

    match value:
        case [x, y]:
            print("pair:", x, y)

        case _:
            print("other")


# ============================================================
# 35. MAPPING PATTERN
# ============================================================

def mapping_pattern_demo() -> None:
    section("35 🗂️ Mapping Pattern")

    data = {
        "name": "Kaushik",
        "age": 25,
    }

    match data:
        case {
            "name": name,
            "age": age,
        }:
            print(name, age)

        case _:
            print("unknown")


# ============================================================
# 36. AS PATTERN
# ============================================================

def as_pattern_demo() -> None:
    section("36 🔗 as Pattern")

    point = (10, 20)

    match point:
        case (x, y) as original:
            print("original:", original)
            print("x:", x)
            print("y:", y)


# ============================================================
# 37. TOKENIZE SYMBOLS
# ============================================================

def tokenize_demo() -> None:
    section("37 🔬 tokenize — Symbol Tokens")

    source = b"""
x = user.age + 10
value := 20
"""

    for item in tokenize.tokenize(
        BytesIO(source).readline
    ):
        if item.type in {
            tokenize.NAME,
            tokenize.OP,
            tokenize.NUMBER,
            tokenize.NEWLINE,
        }:
            print(
                f"type={tokenize.tok_name[item.type]:<10}"
                f" string={item.string!r}"
            )


# ============================================================
# 38. AST REPRESENTATION
# ============================================================

def ast_demo() -> None:
    section("38 🌳 AST — Punctuation Becomes Structure")

    source = """
result = user.age + 10
"""

    tree = ast.parse(source)

    print(
        ast.dump(
            tree,
            indent=2,
        )
    )

    print(
        "\n🧠 Parser uses punctuation/operators to construct "
        "semantic AST structure."
    )


# ============================================================
# 39. OPERATOR PRECEDENCE
# ============================================================

def precedence_demo() -> None:
    section("39 🧠 Operator Precedence")

    result_a = 2 + 3 * 4
    result_b = (2 + 3) * 4

    print("2 + 3 * 4:", result_a)
    print("(2 + 3) * 4:", result_b)


# ============================================================
# 40. CUSTOM OPERATOR OVERLOADING
# ============================================================

@dataclass
class Vector:
    x: int
    y: int

    def __add__(self, other: "Vector") -> "Vector":
        return Vector(
            self.x + other.x,
            self.y + other.y,
        )

    def __matmul__(self, other: "Vector") -> int:
        return (
            self.x * other.x
            + self.y * other.y
        )


def custom_operator_demo() -> None:
    section("40 🧩 Operator Overloading")

    a = Vector(1, 2)
    b = Vector(3, 4)

    print("a + b:", a + b)
    print("a @ b:", a @ b)


# ============================================================
# 41. BOOLEAN WORD OPERATORS VS SYMBOLS
# ============================================================

def boolean_operator_demo() -> None:
    section("41 🧠 Word Operators")

    print("not True:", not True)
    print("True and False:", True and False)
    print("False or 'Guest':", False or "Guest")

    print(
        "\nPython uses words `and`, `or`, `not`, not `&&`, `||`, `!`."
    )


# ============================================================
# 42. MEMBERSHIP + IDENTITY
# ============================================================

def membership_identity_demo() -> None:
    section("42 🔎 in / is")

    values = [1, 2, 3]

    print("2 in values:", 2 in values)
    print("5 not in values:", 5 not in values)

    value = None

    print("value is None:", value is None)
    print("value is not None:", value is not None)


# ============================================================
# 43. LINE CONTINUATION VIA BRACKETS
# ============================================================

def implicit_line_continuation_demo() -> None:
    section("43 🧱 Bracket-Based Line Continuation")

    values = [
        1,
        2,
        3,
        4,
    ]

    result = (
        values[0]
        + values[1]
        + values[2]
        + values[3]
    )

    print("result:", result)

    print(
        "🧠 Inside (), [], {}, physical newlines can often be "
        "used without backslash continuation."
    )


# ============================================================
# 44. ESCAPE / STRINGS NOTE
# ============================================================

def string_punctuation_demo() -> None:
    section("44 🔤 String Syntax Symbols")

    print("normal:", "hello")
    print("single:", 'hello')
    print("triple:", """multi
line""")

    print("newline escape:", "a\nb")
    print("tab escape:", "a\tb")


# ============================================================
# 45. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("45 🎯 Output Prediction")

    print(
        """
Q1:
x = (10)
→ int

Q2:
x = (10,)
→ tuple

Q3:
a = [1, 2]
b = a
b.append(3)
→ a becomes [1, 2, 3]

Q4:
a = [1, 2]
b = [1, 2]
a == b → True
a is b → False

Q5:
{} → empty dict
set() → empty set

Q6:
7 // 2 → 3
7 % 2  → 1
2 ** 3 → 8

Q7:
!x is not Python's general NOT syntax.
Use:
not x

Q8:
f(a, /, b, *, c)
→ a positional-only
→ b positional-or-keyword
→ c keyword-only
"""
    )


# ============================================================
# 46. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("46 🚨 Common Punctuation Mistakes")

    print(
        """
❌ `=` instead of `==`
❌ `==` when identity (`is`) is intended
❌ `!value` instead of `not value`
❌ thinking `(10)` is a tuple
❌ thinking `{}` is an empty set
❌ forgetting comma in `(10,)`
❌ assuming `*` only means multiplication
❌ assuming `**` only means power
❌ using `;` everywhere
❌ forgetting `/` means positional-only in signatures
❌ forgetting `*` means keyword-only after it in signatures
❌ assuming `->` enforces runtime return types
"""
    )


# ============================================================
# 47. SYMBOL MASTER TABLE
# ============================================================

def master_table_demo() -> None:
    section("47 📚 Symbol Master Table")

    symbols = {
        "()": "grouping / call / tuple / parameters",
        "[]": "list / indexing / slicing / comprehension / pattern",
        "{}": "dict / set / comprehension / mapping pattern",
        ":": "block / slice / dict pair / annotation / lambda",
        ",": "separator / tuple formation",
        ".": "attribute access",
        ";": "same-line simple statements",
        "=": "assignment",
        ":=": "assignment expression",
        "->": "return annotation / function-type syntax",
        "...": "Ellipsis",
        "@": "decorator / matrix multiplication",
        "*": "multiply / unpack / *args / starred pattern",
        "**": "power / **kwargs / dict unpack",
        "/": "division / positional-only separator",
        "//": "floor division",
        "%": "modulo",
        "==": "equality",
        "!=": "not equal",
        "< > <= >=": "comparisons",
        "& | ^ ~": "bitwise operators",
        "<< >>": "bit shifts",
        "+= ... @=": "augmented assignment",
    }

    for symbol, meaning in symbols.items():
        print(f"{symbol:<12} → {meaning}")


# ============================================================
# 48. MASTER SUMMARY
# ============================================================

def mastery_summary() -> None:
    section("48 🏆 Punctuator Master Mental Model")

    print(
        """
                     ✍️ PYTHON SYMBOL
                            │
          ┌─────────────────┼─────────────────┐
          ↓                 ↓                 ↓
       Grouping          Structure          Operation
          │                 │                 │
      () [] {}          : , ; .          + - * / %
                                           == !=
                                           & | ^

                            ↓
                      Special Syntax
                            │
               ┌────────────┼────────────┐
               ↓            ↓            ↓
               =            :=           @
               ->           ...          *
               ↓             ↓           **
           annotations     Ellipsis     unpacking

                            ↓
                       Tokenizer
                            ↓
                          Parser
                            ↓
                           AST
                            ↓
                         Execute

🧠 Golden rule:
symbol + context = meaning
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    parentheses_demo()
    comma_tuple_demo()
    square_brackets_demo()
    curly_braces_demo()
    colon_demo()
    comma_demo()
    semicolon_demo()
    dot_demo()
    assignment_demo()
    equality_demo()
    walrus_demo()
    arrow_demo()
    ellipsis_demo()
    decorator_demo()
    matrix_multiplication_demo()
    arithmetic_demo()
    unary_demo()
    comparison_demo()
    bitwise_demo()
    augmented_assignment_demo()
    augmented_bitwise_demo()
    star_args_demo()
    double_star_demo()
    iterable_unpacking_demo()
    dict_unpacking_demo()
    positional_only_demo()
    keyword_only_demo()
    parameter_separator_demo()
    indexing_slicing_demo()
    nested_access_demo()
    f_string_demo()
    lambda_punctuation_demo()
    comprehension_punctuation_demo()
    match_punctuation_demo()
    mapping_pattern_demo()
    as_pattern_demo()
    tokenize_demo()
    ast_demo()
    precedence_demo()
    custom_operator_demo()
    boolean_operator_demo()
    membership_identity_demo()
    implicit_line_continuation_demo()
    string_punctuation_demo()
    prediction_demo()
    common_mistakes_demo()
    master_table_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
