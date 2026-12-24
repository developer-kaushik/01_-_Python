"""
🐍 Python Language Internals — Runnable Learning Lab

Run: python -X utf8 language_internals.py
Python: 3.11+

Topics:
01. Source AST and code object
02. Bytecode inspection
03. Closures retain bindings
04. Function signature and binding

AST syntax structure hai; code object executable representation hai. Bytecode CPython/version-specific hai. Fixed demonstration source ke alawa exec input trust mat karo.
"""

from __future__ import annotations

import ast
import dis
import inspect


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. SOURCE AST AND CODE OBJECT
# ============================================================

def demo_01() -> None:
    section('01 🧪 Source AST and code object')
    source = "answer = 6 * 7"
    tree = ast.parse(source)
    print(ast.dump(tree, indent=2))
    code = compile(tree, "<lesson>", "exec")
    namespace: dict[str, object] = {}
    exec(code, namespace)  # Fixed local source; never execute untrusted input.
    print(namespace["answer"])


# ============================================================
# 02. BYTECODE INSPECTION
# ============================================================

def demo_02() -> None:
    section('02 🧪 Bytecode inspection')
    def add(left: int, right: int) -> int:
        return left + right

    dis.dis(add)
    print("Local names:", add.__code__.co_varnames)


# ============================================================
# 03. CLOSURES RETAIN BINDINGS
# ============================================================

def demo_03() -> None:
    section('03 🧪 Closures retain bindings')
    def outer(value: int):
        def inner() -> int:
            return value
        return inner

    function = outer(42)
    print("Free variables:", function.__code__.co_freevars)
    print("Cell contents:", [cell.cell_contents for cell in function.__closure__])


# ============================================================
# 04. FUNCTION SIGNATURE AND BINDING
# ============================================================

def demo_04() -> None:
    section('04 🧪 Function signature and binding')
    def greet(name: str, *, punctuation: str = "!") -> str:
        return f"Hello {name}{punctuation}"

    signature = inspect.signature(greet)
    bound = signature.bind("Python", punctuation=".")
    print(signature, bound.arguments)
    print(greet(*bound.args, **bound.kwargs))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()
    demo_03()
    demo_04()


if __name__ == "__main__":
    main()
