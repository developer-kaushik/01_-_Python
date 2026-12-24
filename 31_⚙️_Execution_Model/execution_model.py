"""
🐍 Python Execution Model — One-File Deep Dive Lab

Run:
    python execution_model.py

This lab demonstrates Python execution concepts with small runnable
experiments. Exact CPython internals and bytecode may vary by Python version.

Main topics:
- Source → AST → compile → code object
- Function objects and code objects
- Execution frames
- Call stack
- Namespaces and LEGB
- global / nonlocal
- Closures
- Evaluation order
- Binding vs mutation
- Function calls and argument binding
- Default arguments
- Operators / attributes / indexing
- for-loop iterator protocol
- generators and yield
- async/await
- return / raise / finally / with
- imports
- decorators
- class body execution
- eval / exec / compile
- bytecode with dis
- introspection
- output prediction
- production mental models

⚠️ This file is designed for learning. Do not use eval()/exec() on
untrusted input.
"""

from __future__ import annotations

import ast
import asyncio
import dis
import inspect
import sys
import textwrap
from pathlib import Path


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 82)
    print(title)
    print("=" * 82)


def show(label: str, value: object) -> None:
    print(f"{label:<46} → {value!r}")


def safe_frame_name(frame) -> str:
    return (
        frame.f_code.co_name
        if frame is not None
        else "<none>"
    )


# ============================================================
# 01. SOURCE -> AST
# ============================================================

def source_to_ast_demo() -> None:
    section("01 📝 Source → 🌳 AST")

    source = "x = 10 + 20"

    print("SOURCE:")
    print(source)

    tree = ast.parse(source)

    print("\nAST:")
    print(
        ast.dump(
            tree,
            indent=2,
        )
    )


# ============================================================
# 02. COMPILE TO CODE OBJECT
# ============================================================

def compile_demo() -> None:
    section("02 ⚙️ compile() → 🧬 Code Object")

    source = "x = 10 + 20"

    code = compile(
        source,
        "<execution-lab>",
        "exec",
    )

    show("type(code)", type(code))
    show("co_name", code.co_name)
    show("co_consts", code.co_consts)
    show("co_names", code.co_names)


# ============================================================
# 03. EXEC CODE OBJECT
# ============================================================

def exec_code_object_demo() -> None:
    section("03 ▶️ exec(code_object, namespace)")

    source = """
x = 10
y = 20
result = x + y
"""

    code = compile(
        source,
        "<execution-lab>",
        "exec",
    )

    namespace: dict[str, object] = {}

    exec(
        code,
        namespace,
    )

    show("namespace['x']", namespace["x"])
    show("namespace['y']", namespace["y"])
    show(
        "namespace['result']",
        namespace["result"],
    )


# ============================================================
# 04. FUNCTION VS CODE OBJECT
# ============================================================

def add(a: int, b: int) -> int:
    return a + b


def function_vs_code_demo() -> None:
    section("04 🧩 Function Object vs Code Object")

    show("function", add)
    show("function type", type(add).__name__)
    show("add.__code__", add.__code__)
    show(
        "code type",
        type(add.__code__).__name__,
    )
    show(
        "co_name",
        add.__code__.co_name,
    )
    show(
        "co_varnames",
        add.__code__.co_varnames,
    )


# ============================================================
# 05. FRAME BASICS
# ============================================================

def frame_basics_demo() -> None:
    section("05 🖼️ Execution Frame")

    value = 42
    frame = inspect.currentframe()

    show(
        "frame exists",
        frame is not None,
    )

    if frame is not None:
        show(
            "frame code",
            frame.f_code.co_name,
        )
        show(
            "frame locals",
            frame.f_locals,
        )
        show(
            "frame globals type",
            type(frame.f_globals).__name__,
        )


# ============================================================
# 06. FRAME CALLER CHAIN
# ============================================================

def inspect_frame_chain() -> None:
    frame = inspect.currentframe()

    names: list[str] = []

    while frame is not None:
        names.append(
            safe_frame_name(frame)
        )
        frame = frame.f_back

    print(
        " → ".join(names)
    )


def frame_chain_c() -> None:
    inspect_frame_chain()


def frame_chain_b() -> None:
    frame_chain_c()


def frame_chain_a() -> None:
    frame_chain_b()


def frame_chain_demo() -> None:
    section("06 🥞 Call Stack / Frame Chain")

    frame_chain_a()


# ============================================================
# 07. LOCAL NAMESPACE
# ============================================================

def local_namespace_demo() -> None:
    section("07 🗂️ Local Namespace")

    first = 10
    second = "hello"

    frame = inspect.currentframe()

    if frame is not None:
        show(
            "f_locals",
            frame.f_locals,
        )

    # Keep variables alive until inspection above.
    _ = (first, second)


# ============================================================
# 08. GLOBAL NAMESPACE
# ============================================================

GLOBAL_NUMBER = 100


def global_namespace_demo() -> None:
    section("08 🌍 Global Namespace")

    frame = inspect.currentframe()

    if frame is not None:
        show(
            "GLOBAL_NUMBER",
            GLOBAL_NUMBER,
        )
        show(
            "f_globals contains GLOBAL_NUMBER",
            "GLOBAL_NUMBER" in frame.f_globals,
        )
        show(
            "f_globals['GLOBAL_NUMBER']",
            frame.f_globals["GLOBAL_NUMBER"],
        )


# ============================================================
# 09. LEGB
# ============================================================

LEGB_VALUE = "global"


def legb_demo() -> None:
    section("09 🔎 LEGB Name Resolution")

    LEGB_VALUE = "local"

    def outer() -> str:
        LEGB_VALUE = "enclosing"

        def inner() -> str:
            # Local is absent here.
            return LEGB_VALUE

        return inner()

    show("local", LEGB_VALUE)
    show("enclosing result", outer())
    show("global value", globals()["LEGB_VALUE"])

    builtin_name = len([1, 2, 3])
    show("builtin len()", builtin_name)


# ============================================================
# 10. GLOBAL
# ============================================================

global_counter = 0


def increment_global() -> None:
    global global_counter
    global_counter += 1


def global_demo() -> None:
    section("10 🪄 global")

    global_counter_before = global_counter

    increment_global()

    show(
        "before",
        global_counter_before,
    )
    show(
        "after",
        global_counter,
    )


# ============================================================
# 11. NONLOCAL
# ============================================================

def make_counter():
    count = 0

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def nonlocal_demo() -> None:
    section("11 🪄 nonlocal")

    counter = make_counter()

    show("call 1", counter())
    show("call 2", counter())
    show("call 3", counter())


# ============================================================
# 12. CLOSURE
# ============================================================

def make_multiplier(factor: int):
    def multiply(value: int) -> int:
        return value * factor

    return multiply


def closure_demo() -> None:
    section("12 🔗 Closure")

    double = make_multiplier(2)
    triple = make_multiplier(3)

    show("double(10)", double(10))
    show("triple(10)", triple(10))
    show(
        "double.__closure__",
        double.__closure__,
    )

    if double.__closure__:
        show(
            "captured values",
            [
                cell.cell_contents
                for cell in double.__closure__
            ],
        )


# ============================================================
# 13. OBJECT IDENTITY
# ============================================================

def identity_demo() -> None:
    section("13 🔗 Name → Object Identity")

    a = [1, 2, 3]
    b = a
    c = [1, 2, 3]

    print("a:", a)
    print("b:", b)
    print("c:", c)

    show("a is b", a is b)
    show("a == b", a == b)
    show("a is c", a is c)
    show("a == c", a == c)


# ============================================================
# 14. REBINDING VS MUTATION
# ============================================================

def mutate(values: list[int]) -> None:
    values.append(100)


def rebind(values: list[int]) -> None:
    values = [100]
    print("inside rebind:", values)


def binding_mutation_demo() -> None:
    section("14 🔄 Rebinding vs Mutation")

    values = [1, 2]

    mutate(values)
    show(
        "after mutate",
        values,
    )

    rebind(values)
    show(
        "after rebind",
        values,
    )


# ============================================================
# 15. ARGUMENT BINDING
# ============================================================

def show_arguments(
    a,
    b,
    *args,
    **kwargs,
):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("kwargs:", kwargs)


def argument_binding_demo() -> None:
    section("15 📦 Argument Binding")

    show_arguments(
        10,
        20,
        30,
        40,
        name="Kaushik",
        mode="deep",
    )


# ============================================================
# 16. EVALUATION ORDER
# ============================================================

def mark(label: str, value: int) -> int:
    print(f"evaluating {label}")
    return value


def evaluation_order_demo() -> None:
    section("16 🧮 Evaluation Order")

    result = (
        mark("A", 1)
        + mark("B", 2)
    )

    show("result", result)


# ============================================================
# 17. FUNCTION ARGUMENT EVALUATION
# ============================================================

def two_values(a, b):
    return a + b


def function_argument_evaluation_demo() -> None:
    section("17 ☎️ Function Argument Evaluation")

    result = two_values(
        mark("first argument", 10),
        mark("second argument", 20),
    )

    show("result", result)


# ============================================================
# 18. SHORT CIRCUIT
# ============================================================

def side_effect() -> bool:
    print("side_effect() executed")
    return True


def short_circuit_demo() -> None:
    section("18 ⚡ Short-Circuit Evaluation")

    print("False and side_effect():")
    result_a = False and side_effect()
    show("result", result_a)

    print("\nTrue or side_effect():")
    result_b = True or side_effect()
    show("result", result_b)

    print("\nTrue and side_effect():")
    result_c = True and side_effect()
    show("result", result_c)


# ============================================================
# 19. AND/OR RETURN OPERANDS
# ============================================================

def and_or_operands_demo() -> None:
    section("19 🧠 and/or Return Operands")

    show(
        '"hello" and 123',
        "hello" and 123,
    )

    show(
        '"" or 123',
        "" or 123,
    )

    show(
        '"x" or 123',
        "x" or 123,
    )


# ============================================================
# 20. CONDITIONAL EXPRESSION
# ============================================================

def conditional_expression_demo() -> None:
    section("20 🔀 Conditional Expression")

    condition = True

    result = (
        "YES"
        if condition
        else "NO"
    )

    show("result", result)


# ============================================================
# 21. OPERATOR DISPATCH
# ============================================================

class Number:
    def __init__(self, value: int):
        self.value = value

    def __add__(self, other: "Number") -> "Number":
        print("__add__ executed")
        return Number(
            self.value + other.value
        )

    def __repr__(self) -> str:
        return (
            f"Number({self.value})"
        )


def operator_dispatch_demo() -> None:
    section("21 ➕ Operator Dispatch")

    a = Number(10)
    b = Number(20)

    result = a + b

    show("result", result)


# ============================================================
# 22. ATTRIBUTE ACCESS
# ============================================================

class Traced:
    def __init__(self):
        self.value = 42

    def __getattribute__(self, name):
        print(
            f"__getattribute__({name!r})"
        )
        return object.__getattribute__(
            self,
            name,
        )


def attribute_execution_demo() -> None:
    section("22 📍 Attribute Access Is Execution")

    obj = Traced()

    result = obj.value

    show("result", result)


# ============================================================
# 23. PROPERTY DESCRIPTOR
# ============================================================

class User:
    def __init__(self, name: str):
        self._name = name

    @property
    def name(self) -> str:
        print("property getter executed")
        return self._name


def descriptor_demo() -> None:
    section("23 🧩 Property / Descriptor Execution")

    user = User("Kaushik")

    show("user.name", user.name)


# ============================================================
# 24. INDEXING / __getitem__
# ============================================================

class Indexed:
    def __init__(self):
        self.data = [
            "zero",
            "one",
            "two",
        ]

    def __getitem__(self, index):
        print(
            f"__getitem__({index!r})"
        )
        return self.data[index]


def indexing_demo() -> None:
    section("24 🧩 Subscription Execution")

    obj = Indexed()

    show("obj[1]", obj[1])


# ============================================================
# 25. CALLABLE OBJECT
# ============================================================

class Service:
    def __call__(self, value: int) -> int:
        print("__call__ executed")
        return value * 2


def callable_demo() -> None:
    section("25 ☎️ Callable Object")

    service = Service()

    show(
        "callable(service)",
        callable(service),
    )
    show(
        "service(21)",
        service(21),
    )


# ============================================================
# 26. BOUND METHOD
# ============================================================

class Greeter:
    def greet(self, name: str) -> str:
        return f"Hello {name}"


def bound_method_demo() -> None:
    section("26 🔗 Bound Method")

    greeter = Greeter()
    method = greeter.greet

    show("method", method)
    show("method type", type(method).__name__)
    show(
        "method('Bro')",
        method("Bro"),
    )


# ============================================================
# 27. DEFAULT ARGUMENT
# ============================================================

def append_item(
    item,
    items=[],
):
    items.append(item)
    return items


def default_argument_demo() -> None:
    section("27 🧠 Default Argument Evaluation")

    first = append_item("A")
    second = append_item("B")

    show("first", first)
    show("second", second)

    print(
        "\n⚠️ Mutable defaults are reused across calls."
    )


# ============================================================
# 28. SAFE DEFAULT
# ============================================================

def safe_append_item(
    item,
    items=None,
):
    if items is None:
        items = []

    items.append(item)

    return items


def safe_default_demo() -> None:
    section("28 ✅ Safe Mutable Default Pattern")

    show(
        "call 1",
        safe_append_item("A"),
    )
    show(
        "call 2",
        safe_append_item("B"),
    )


# ============================================================
# 29. FOR LOOP / ITERATOR PROTOCOL
# ============================================================

class TracedIterable:
    def __iter__(self):
        print("__iter__ executed")

        for value in [1, 2, 3]:
            print(
                f"yielding {value}"
            )
            yield value


def iterator_protocol_demo() -> None:
    section("29 🔄 for Loop / Iterator Protocol")

    for value in TracedIterable():
        print(
            f"body received {value}"
        )


# ============================================================
# 30. MANUAL ITERATOR MODEL
# ============================================================

def manual_iterator_demo() -> None:
    section("30 🔬 Manual iter()/next() Model")

    items = ["A", "B", "C"]

    iterator = iter(items)

    while True:
        try:
            value = next(iterator)
            print("received:", value)
        except StopIteration:
            print("StopIteration → loop ends")
            break


# ============================================================
# 31. GENERATOR CREATION
# ============================================================

def simple_generator():
    print("generator body: start")
    yield 1
    print("generator body: middle")
    yield 2
    print("generator body: end")


def generator_creation_demo() -> None:
    section("31 🧵 Generator Creation vs Execution")

    generator = simple_generator()

    print(
        "After simple_generator(): "
        "generator object created."
    )

    show(
        "type",
        type(generator).__name__,
    )

    print(
        "Body has not run until iteration/resume."
    )


# ============================================================
# 32. GENERATOR SUSPENSION
# ============================================================

def generator_suspension_demo() -> None:
    section("32 ⏸️ Generator yield / Resume")

    generator = simple_generator()

    print("next #1")
    show(
        "value",
        next(generator),
    )

    print("\nnext #2")
    show(
        "value",
        next(generator),
    )

    print("\nnext #3")
    try:
        next(generator)
    except StopIteration:
        print(
            "generator finished → StopIteration"
        )


# ============================================================
# 33. GENERATOR SEND
# ============================================================

def echo_generator():
    received = yield "ready"

    while True:
        received = yield (
            f"received={received!r}"
        )


def generator_send_demo() -> None:
    section("33 🧵 Generator send()")

    generator = echo_generator()

    show(
        "initial next",
        next(generator),
    )

    show(
        "send('hello')",
        generator.send("hello"),
    )

    show(
        "send('world')",
        generator.send("world"),
    )


# ============================================================
# 34. GENERATOR RETURN VALUE
# ============================================================

def generator_with_return():
    yield 1
    return 99


def generator_return_demo() -> None:
    section("34 ↩️ Generator return")

    generator = generator_with_return()

    show(
        "first value",
        next(generator),
    )

    try:
        next(generator)
    except StopIteration as exc:
        show(
            "StopIteration.value",
            exc.value,
        )


# ============================================================
# 35. ASYNC COROUTINE
# ============================================================

async def async_task(name: str, delay: float) -> str:
    print(
        f"{name}: start"
    )

    await asyncio.sleep(delay)

    print(
        f"{name}: resume"
    )

    return name


def coroutine_object_demo() -> None:
    section("35 ⏳ async def Creates Coroutine")

    async def local_coroutine():
        return 42

    coroutine = local_coroutine()

    show(
        "coroutine type",
        type(coroutine).__name__,
    )

    # A coroutine that has not been awaited should be closed to avoid
    # runtime-warning noise in this demonstration.
    coroutine.close()


# ============================================================
# 36. ASYNC EXECUTION
# ============================================================

async def async_execution_main() -> None:
    section("36 ⏳ async/await Execution")

    result_a, result_b = await asyncio.gather(
        async_task("A", 0.01),
        async_task("B", 0.01),
    )

    show("result A", result_a)
    show("result B", result_b)


def async_execution_demo() -> None:
    asyncio.run(
        async_execution_main()
    )


# ============================================================
# 37. RETURN CONTROL FLOW
# ============================================================

def early_return_demo() -> None:
    section("37 ↩️ return Control Flow")

    def demo():
        print("before return")
        return 42
        print("unreachable")

    result = demo()

    show("result", result)


# ============================================================
# 38. BREAK
# ============================================================

def break_demo() -> None:
    section("38 🛑 break")

    for number in range(5):
        print("number:", number)

        if number == 2:
            break


# ============================================================
# 39. CONTINUE
# ============================================================

def continue_demo() -> None:
    section("39 ⏭️ continue")

    for number in range(5):
        if number == 2:
            continue

        print("number:", number)


# ============================================================
# 40. EXCEPTION PROPAGATION
# ============================================================

def exception_c() -> None:
    raise ValueError("failure from c")


def exception_b() -> None:
    exception_c()


def exception_a() -> None:
    exception_b()


def exception_propagation_demo() -> None:
    section("40 🚨 Exception Propagation")

    try:
        exception_a()
    except ValueError as exc:
        show(
            "caught exception",
            repr(exc),
        )


# ============================================================
# 41. EXCEPTION FINALLY
# ============================================================

def exception_finally_demo() -> None:
    section("41 🧹 try / except / finally")

    try:
        print("try")
        raise RuntimeError("demo")
    except RuntimeError:
        print("except")
    finally:
        print("finally")


# ============================================================
# 42. CONTEXT MANAGER
# ============================================================

class DemoContext:
    def __enter__(self):
        print("__enter__")
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("__exit__")
        print(
            "exception type:",
            exc_type.__name__
            if exc_type
            else None,
        )

        # False means do not suppress.
        return False


def context_manager_demo() -> None:
    section("42 🔗 with / Context Manager")

    try:
        with DemoContext():
            print("body")
            raise ValueError("inside body")
    except ValueError:
        print("exception propagated")


# ============================================================
# 43. IMPORT AS EXECUTION
# ============================================================

def import_demo() -> None:
    section("43 📥 import Is Executable Behavior")

    import math

    show(
        "math module",
        math,
    )

    show(
        "math.sqrt(25)",
        math.sqrt(25),
    )

    print(
        "Imported modules are associated with sys.modules."
    )

    show(
        "'math' in sys.modules",
        "math" in sys.modules,
    )


# ============================================================
# 44. MAIN GUARD
# ============================================================

def main_guard_demo() -> None:
    section("44 🛡️ __name__ == '__main__'")

    show(
        "__name__",
        __name__,
    )

    print(
        """
When this file is run directly:
    __name__ == "__main__"

When imported:
    __name__ is normally the module name.
"""
    )


# ============================================================
# 45. CLASS BODY EXECUTION
# ============================================================

def class_body_demo() -> None:
    section("45 🏛️ Class Body Is Executable")

    class Demo:
        print("class body executing")
        x = 10

        def method(self):
            print("method body executing")

    show(
        "Demo.x",
        Demo.x,
    )

    print(
        "Defining Demo did not call Demo().method()."
    )

    Demo().method()


# ============================================================
# 46. DECORATOR TIMING
# ============================================================

def decorator_timing_demo() -> None:
    section("46 🪄 Decorator Definition-Time Execution")

    def decorator(function):
        print(
            "decorator applied to",
            function.__name__,
        )

        def wrapper():
            print("wrapper executing")
            return function()

        return wrapper

    @decorator
    def hello():
        print("hello body")

    print("before calling hello")
    hello()


# ============================================================
# 47. DECORATOR STACK
# ============================================================

def decorator_stack_demo() -> None:
    section("47 🪄 Multiple Decorators")

    def a(function):
        print("apply A")
        return function

    def b(function):
        print("apply B")
        return function

    @a
    @b
    def function():
        print("body")

    function()


# ============================================================
# 48. EVAL
# ============================================================

def eval_demo() -> None:
    section("48 🧪 eval()")

    expression = "10 + 20 * 2"

    result = eval(
        expression,
    )

    show(
        "expression",
        expression,
    )
    show(
        "result",
        result,
    )

    print(
        "⚠️ Never eval untrusted input."
    )


# ============================================================
# 49. EXEC
# ============================================================

def exec_demo() -> None:
    section("49 🧪 exec()")

    namespace: dict[str, object] = {}

    exec(
        "x = 10\n"
        "y = 20\n"
        "result = x + y",
        namespace,
    )

    show(
        "namespace",
        namespace,
    )

    show(
        "result",
        namespace["result"],
    )


# ============================================================
# 50. COMPILE -> EXEC
# ============================================================

def compile_exec_demo() -> None:
    section("50 ⚙️ compile() → exec()")

    source = """
number = 7
square = number * number
"""

    code = compile(
        source,
        "<square>",
        "exec",
    )

    namespace: dict[str, object] = {}

    exec(
        code,
        namespace,
    )

    show(
        "square",
        namespace["square"],
    )


# ============================================================
# 51. BYTECODE
# ============================================================

def bytecode_demo() -> None:
    section("51 🔬 CPython Bytecode / dis")

    def calculate(a, b):
        return a * 2 + b

    print(
        "Disassembly:"
    )

    dis.dis(calculate)

    print(
        """
⚠️ Exact bytecode instructions can change between Python versions.
Treat this as a CPython implementation-inspection tool, not the language spec.
"""
    )


# ============================================================
# 52. CODE OBJECT METADATA
# ============================================================

def code_metadata_demo() -> None:
    section("52 🧬 Code Object Metadata")

    def calculate(a, b=10):
        constant = 5
        return a + b + constant

    code = calculate.__code__

    show(
        "co_name",
        code.co_name,
    )
    show(
        "co_varnames",
        code.co_varnames,
    )
    show(
        "co_consts",
        code.co_consts,
    )
    show(
        "co_names",
        code.co_names,
    )
    show(
        "co_freevars",
        code.co_freevars,
    )
    show(
        "__defaults__",
        calculate.__defaults__,
    )


# ============================================================
# 53. CLOSURE CODE METADATA
# ============================================================

def closure_metadata_demo() -> None:
    section("53 🧬 Closure Code Metadata")

    def outer(x):
        def inner():
            return x
        return inner

    function = outer(99)
    code = function.__code__

    show(
        "co_freevars",
        code.co_freevars,
    )
    show(
        "__closure__",
        function.__closure__,
    )

    if function.__closure__:
        show(
            "closure contents",
            [
                cell.cell_contents
                for cell in function.__closure__
            ],
        )


# ============================================================
# 54. FUNCTION GLOBALS
# ============================================================

def function_globals_demo() -> None:
    section("54 🌍 Function __globals__")

    def calculate():
        return GLOBAL_NUMBER + 1

    show(
        "__globals__ is dict",
        isinstance(
            calculate.__globals__,
            dict,
        ),
    )

    show(
        "GLOBAL_NUMBER through globals",
        calculate.__globals__["GLOBAL_NUMBER"],
    )

    show(
        "calculate()",
        calculate(),
    )


# ============================================================
# 55. CURRENT FRAME WITH sys._getframe
# ============================================================

def sys_getframe_demo() -> None:
    section("55 🔬 sys._getframe()")

    frame = sys._getframe()

    show(
        "frame",
        frame,
    )
    show(
        "function",
        frame.f_code.co_name,
    )

    print(
        "Leading underscore means this is a lower-level API."
    )


# ============================================================
# 56. FRAME LOCALS
# ============================================================

def frame_locals_demo() -> None:
    section("56 🧪 frame.f_locals")

    x = 10
    y = 20

    frame = inspect.currentframe()

    if frame is not None:
        show(
            "locals snapshot",
            frame.f_locals,
        )

    _ = (x, y)


# ============================================================
# 57. FRAME GLOBALS
# ============================================================

def frame_globals_demo() -> None:
    section("57 🌍 frame.f_globals")

    frame = inspect.currentframe()

    if frame is not None:
        show(
            "module name",
            frame.f_globals.get(
                "__name__"
            ),
        )
        show(
            "has sys",
            "sys" in frame.f_globals,
        )


# ============================================================
# 58. F_BACK
# ============================================================

def f_back_demo() -> None:
    section("58 🔗 frame.f_back")

    def child():
        frame = inspect.currentframe()

        if frame is not None:
            caller = frame.f_back

            show(
                "current frame",
                safe_frame_name(frame),
            )
            show(
                "caller frame",
                safe_frame_name(caller),
            )

    def parent():
        child()

    parent()


# ============================================================
# 59. COMPREHENSION EXECUTION
# ============================================================

def comprehension_demo() -> None:
    section("59 🧩 Comprehension Execution")

    values = [
        x * 2
        for x in range(5)
    ]

    show("values", values)

    print(
        """
Conceptual steps:

iterable
   ↓
iterate x
   ↓
evaluate x * 2
   ↓
collect result
"""
    )


# ============================================================
# 60. NESTED FUNCTION FRAME
# ============================================================

def nested_call_demo() -> None:
    section("60 🥞 Nested Function Frames")

    def inner(value):
        frame = inspect.currentframe()

        if frame is not None:
            print(
                "inner frame:",
                frame.f_code.co_name,
            )

            if frame.f_back:
                print(
                    "caller:",
                    frame.f_back.f_code.co_name,
                )

        return value * 2

    def outer(value):
        return inner(value)

    show(
        "outer(10)",
        outer(10),
    )


# ============================================================
# 61. EXCEPTION STACK VISUALIZATION
# ============================================================

def exception_stack_demo() -> None:
    section("61 🚨 Exception + Stack Trace")

    def level_three():
        raise RuntimeError(
            "deep failure"
        )

    def level_two():
        level_three()

    def level_one():
        level_two()

    try:
        level_one()
    except RuntimeError as exc:
        print(
            "Caught:",
            exc,
        )

        print(
            "Traceback object available:"
        )
        print(
            exc.__traceback__
        )


# ============================================================
# 62. GENERATOR FRAME
# ============================================================

def generator_frame_demo() -> None:
    section("62 🧵 Generator Frame Introspection")

    def generator():
        value = 10

        yield value

        value += 1

        yield value

    g = generator()

    show(
        "before start",
        g.gi_frame,
    )

    show(
        "first",
        next(g),
    )

    if g.gi_frame:
        show(
            "after first yield",
            g.gi_frame.f_locals,
        )

    show(
        "second",
        next(g),
    )

    show(
        "after second yield frame",
        g.gi_frame,
    )


# ============================================================
# 63. ASYNC OBJECT INTROSPECTION
# ============================================================

async def async_value():
    return 10


def async_introspection_demo() -> None:
    section("63 ⏳ Coroutine Introspection")

    coroutine = async_value()

    show(
        "coroutine",
        coroutine,
    )
    show(
        "is coroutine",
        inspect.iscoroutine(coroutine),
    )

    coroutine.close()


# ============================================================
# 64. FUNCTION DEFAULTS
# ============================================================

def defaults_demo() -> None:
    section("64 🧠 Function Defaults")

    def demo(value=100):
        return value

    show(
        "__defaults__",
        demo.__defaults__,
    )

    show(
        "demo()",
        demo(),
    )


# ============================================================
# 65. KW DEFAULTS
# ============================================================

def kwdefaults_demo() -> None:
    section("65 🏷️ Keyword Defaults")

    def demo(*, mode="deep"):
        return mode

    show(
        "__kwdefaults__",
        demo.__kwdefaults__,
    )

    show(
        "demo()",
        demo(),
    )


# ============================================================
# 66. ANNOTATIONS
# ============================================================

def annotations_demo() -> None:
    section("66 📝 Function Annotations")

    def add(
        a: int,
        b: int,
    ) -> int:
        return a + b

    show(
        "__annotations__",
        add.__annotations__,
    )

    show(
        "add(2,3)",
        add(2, 3),
    )

    print(
        "Annotations do not automatically enforce runtime types."
    )


# ============================================================
# 67. OBJECT LIFETIME AFTER FRAME EXIT
# ============================================================

def object_outlives_frame_demo() -> None:
    section("67 📦 Object Can Outlive Function Frame")

    def make_list():
        values = [
            1,
            2,
            3,
        ]
        return values

    result = make_list()

    show(
        "result",
        result,
    )

    print(
        """
Conceptual:

function frame exits
       ↓
list object remains referenced by `result`
"""
    )


# ============================================================
# 68. CLOSURE OUTLIVES OUTER INVOCATION
# ============================================================

def closure_lifetime_demo() -> None:
    section("68 🔗 Closure State Outlives Outer Call")

    def outer():
        message = "still here"

        def inner():
            return message

        return inner

    function = outer()

    show(
        "function()",
        function(),
    )

    if function.__closure__:
        show(
            "captured contents",
            [
                cell.cell_contents
                for cell in function.__closure__
            ],
        )


# ============================================================
# 69. CLASS NAMESPACE
# ============================================================

def class_namespace_demo() -> None:
    section("69 🏛️ Class Namespace")

    class Demo:
        x = 10

        def hello(self):
            return "hello"

    show(
        "Demo.__dict__ type",
        type(Demo.__dict__).__name__,
    )

    show(
        "Demo.x",
        Demo.x,
    )

    show(
        "Demo.hello",
        Demo.hello,
    )


# ============================================================
# 70. MODULE NAMESPACE
# ============================================================

def module_namespace_demo() -> None:
    section("70 📦 Module Namespace")

    module_globals = globals()

    interesting = [
        "__name__",
        "__file__",
        "add",
        "GLOBAL_NUMBER",
    ]

    for name in interesting:
        print(
            f"{name:<18} → "
            f"{module_globals.get(name)!r}"
        )


# ============================================================
# 71. IMPORT CACHE
# ============================================================

def import_cache_demo() -> None:
    section("71 📥 Import Cache")

    import math

    first = sys.modules.get(
        "math"
    )

    import math as math_again

    second = sys.modules.get(
        "math"
    )

    show(
        "module object reused",
        first is second,
    )
    show(
        "same local import object",
        math is math_again,
    )


# ============================================================
# 72. PATH OF CURRENT FILE
# ============================================================

def file_execution_location_demo() -> None:
    section("72 📍 __file__ and Execution Location")

    current_file = Path(__file__).resolve()

    show(
        "current file",
        current_file,
    )
    show(
        "parent",
        current_file.parent,
    )


# ============================================================
# 73. NO LINE-BY-LINE OVERSIMPLIFICATION
# ============================================================

def line_by_line_demo() -> None:
    section("73 🧠 Why 'Line by Line' Is Incomplete")

    print(
        """
Python follows language-defined syntax, evaluation and control-flow rules.

Examples that break a simplistic physical-line model:

- function calls
- branches
- loops
- exceptions
- returns
- short-circuiting
- imports
- generators
- async/await
- descriptors
- decorators
- context managers
"""
    )


# ============================================================
# 74. PRODUCTION REQUEST FLOW
# ============================================================

def production_request_flow_demo() -> None:
    section("74 🚀 Production HTTP Request Execution Model")

    print(
        """
HTTP Request
    ↓
Framework routing
    ↓
Handler lookup
    ↓
Handler call
    ↓
Handler frame
    ↓
Service call
    ↓
Repository call
    ↓
DB / Cache / Network I/O
    ↓
Return or exception
    ↓
Serialization
    ↓
HTTP Response

Every function boundary is an execution boundary.
"""
    )


# ============================================================
# 75. PRODUCTION WORKER FLOW
# ============================================================

def production_worker_flow_demo() -> None:
    section("75 🚀 Production Worker Execution Model")

    print(
        """
Queue
  ↓
Worker receives job
  ↓
handle(job)
  ↓
decode()
  ↓
process()
  ↓
save()
  ↓
return

If process() raises:
  ↓
exception propagation
  ↓
caller handler / retry policy / failure
"""
    )


# ============================================================
# 76. MASTER CONTROL FLOW MAP
# ============================================================

def control_flow_map_demo() -> None:
    section("76 🧭 Master Control Flow Map")

    print(
        """
Normal:
    statement → next statement

if:
    condition → selected branch

loop:
    body → next iteration → ...

continue:
    skip remaining body → next iteration

break:
    exit loop

return:
    exit function → caller

raise:
    exception propagation → handler / top level

yield:
    suspend generator → resume later

await:
    suspend coroutine → resume later
"""
    )


# ============================================================
# 77. EXECUTION EXPERIMENT
# ============================================================

def execution_experiment_demo() -> None:
    section("77 🧪 Tiny Execution Experiment")

    source = textwrap.dedent(
        """
        x = 10

        def add(a, b):
            return a + b

        result = add(x, 20)
        """
    )

    print("Source:")
    print(source)

    tree = ast.parse(source)

    print("AST node type:")
    show(
        "root",
        type(tree).__name__,
    )

    code = compile(
        source,
        "<tiny-experiment>",
        "exec",
    )

    namespace: dict[str, object] = {}

    exec(
        code,
        namespace,
    )

    show(
        "result",
        namespace["result"],
    )


# ============================================================
# 78. OUTPUT PREDICTION
# ============================================================

def output_prediction_demo() -> None:
    section("78 🎯 Output Prediction")

    print(
        """
Q1:
x = 10
def f():
    x = 20
    print(x)
f()
print(x)

→ 20, then 10

Q2:
def gen():
    print("A")
    yield 1

g = gen()
print("B")
print(next(g))

→ B
  A
  1

Q3:
False and side_effect()

→ side_effect() is skipped

Q4:
True or side_effect()

→ side_effect() is skipped

Q5:
def add(x, items=[]):
    items.append(x)
    return items

add(1)
add(2)

→ shared default list behavior

Q6:
obj.attribute

→ attribute lookup may execute descriptors/custom hooks

Q7:
a + b for custom objects

→ operator protocol may execute

Q8:
raise exception

→ control can unwind multiple frames

Q9:
import module

→ module initialization may execute top-level code

Q10:
@decorator
def f():
    ...

→ decorator application happens around function definition
"""
    )


# ============================================================
# 79. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("79 🚨 Common Execution-Model Mistakes")

    mistakes = [
        (
            "Variable is a box",
            "Think: name → object binding."
        ),
        (
            "Function definition runs body",
            "Body normally runs when function is called."
        ),
        (
            "for only works on lists",
            "for uses iteration protocols."
        ),
        (
            "yield == return",
            "yield suspends; return exits."
        ),
        (
            "await == thread sleep",
            "await is coroutine suspension/coordination."
        ),
        (
            "import only reads a file",
            "module initialization can execute code."
        ),
        (
            "class only declares structure",
            "class body itself executes."
        ),
        (
            "type hints enforce runtime types",
            "annotations alone do not automatically enforce them."
        ),
        (
            "bytecode is language specification",
            "bytecode is implementation detail."
        ),
        (
            "one line == one runtime operation",
            "one line can trigger many lookups/calls/protocols."
        ),
    ]

    for mistake, correction in mistakes:
        print(f"❌ {mistake}")
        print(f"   ✅ {correction}")


# ============================================================
# 80. FINAL MENTAL MODEL
# ============================================================

def final_mental_model_demo() -> None:
    section("80 🏆 Final Execution Model")

    print(
        """
SOURCE
  ↓
TOKENIZATION
  ↓
AST
  ↓
COMPILATION
  ↓
CODE OBJECT
  ↓
EXECUTION
  ↓
FRAME
  ↓
NAMESPACES
  ↓
NAME RESOLUTION
  ↓
EXPRESSION EVALUATION
  ↓
CALLS / CONTROL FLOW
  ↓
RETURN / RAISE / YIELD / AWAIT
  ↓
CONTINUE / EXIT

Remember:

🧬 Code Object
    = what code can execute

🖼️ Frame
    = what execution is active now

🗂️ Namespace
    = which names point to which objects

📍 Scope
    = where name resolution looks

🥞 Call Stack
    = who called whom

🔀 Control Flow
    = where execution goes next
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    source_to_ast_demo()
    compile_demo()
    exec_code_object_demo()
    function_vs_code_demo()
    frame_basics_demo()
    frame_chain_demo()
    local_namespace_demo()
    global_namespace_demo()
    legb_demo()
    global_demo()
    nonlocal_demo()
    closure_demo()
    identity_demo()
    binding_mutation_demo()
    argument_binding_demo()
    evaluation_order_demo()
    function_argument_evaluation_demo()
    short_circuit_demo()
    and_or_operands_demo()
    conditional_expression_demo()
    operator_dispatch_demo()
    attribute_execution_demo()
    descriptor_demo()
    indexing_demo()
    callable_demo()
    bound_method_demo()
    default_argument_demo()
    safe_default_demo()
    iterator_protocol_demo()
    manual_iterator_demo()
    generator_creation_demo()
    generator_suspension_demo()
    generator_send_demo()
    generator_return_demo()
    coroutine_object_demo()
    async_execution_demo()
    early_return_demo()
    break_demo()
    continue_demo()
    exception_propagation_demo()
    exception_finally_demo()
    context_manager_demo()
    import_demo()
    main_guard_demo()
    class_body_demo()
    decorator_timing_demo()
    decorator_stack_demo()
    eval_demo()
    exec_demo()
    compile_exec_demo()
    bytecode_demo()
    code_metadata_demo()
    closure_metadata_demo()
    function_globals_demo()
    sys_getframe_demo()
    frame_locals_demo()
    frame_globals_demo()
    f_back_demo()
    comprehension_demo()
    nested_call_demo()
    exception_stack_demo()
    generator_frame_demo()
    async_introspection_demo()
    defaults_demo()
    kwdefaults_demo()
    annotations_demo()
    object_outlives_frame_demo()
    closure_lifetime_demo()
    class_namespace_demo()
    module_namespace_demo()
    import_cache_demo()
    file_execution_location_demo()
    line_by_line_demo()
    production_request_flow_demo()
    production_worker_flow_demo()
    control_flow_map_demo()
    execution_experiment_demo()
    output_prediction_demo()
    common_mistakes_demo()
    final_mental_model_demo()


if __name__ == "__main__":
    main()
