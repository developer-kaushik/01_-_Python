# ⚙️ Python Execution Model — Deep Dive

## 🎯 Goal

Python ko sirf syntax ki tarah nahi, **runtime process** ki tarah samajhna.

Master pipeline:

```text
📝 Source Code
   ↓
🔤 Tokenization
   ↓
🌳 Parsing / AST
   ↓
⚙️ Compilation
   ↓
🧬 Code Object
   ↓
▶️ Execution
   ↓
🖼️ Frame + Namespace
   ↓
🔎 Name Resolution
   ↓
🧮 Expression Evaluation
   ↓
☎️ Calls / 🔀 Control Flow
   ↓
↩️ Return / 🚨 Exception / ⏸️ Yield / ⏳ Await
```

---

# 🧠 1. Complete Concept Map

## 🟢 Beginner

- 📝 Source Code
- 🧱 Code Block
- ▶️ Top-Level Execution
- 🔀 Statement
- 🧩 Expression
- 🧮 Evaluation
- 🏷️ Name
- 📦 Object
- 🔗 Binding
- 🌍 Namespace
- 📍 Scope
- ☎️ Function Call
- ↩️ `return`
- 🚨 `raise`
- 📥 `import`

## 🟡 Intermediate

- 🧬 Code Object
- 🖼️ Execution Frame
- 🥞 Call Stack
- 🗂️ Local Namespace
- 🌍 Global Namespace
- 🐍 Builtins
- 🔎 Name Resolution
- 🔗 Closure
- 🧠 Free Variables
- 🪄 `global`
- 🪄 `nonlocal`
- 🔄 Iterator Protocol
- ⏸️ Generator Suspension
- 🚨 Exception Propagation
- 📦 Module Execution
- 🧪 `eval`
- 🧪 `exec`

## 🔴 Advanced

- ⚙️ Compilation
- 🔬 Bytecode
- 🧮 Evaluation Stack
- 🧬 Code/Frame Relationship
- 🖼️ Frame Lifecycle
- 🥞 Dynamic Call Stack
- 🧩 Descriptor Execution
- 🪄 Dynamic Dispatch
- 🧬 Closure Cells
- ⏸️ Suspended Generator State
- ⏳ Coroutine State
- 🚨 Exception Unwinding
- 📥 Import Machinery
- 🧠 Interpreter Runtime
- 🧪 Dynamic Code Execution
- 🧠 Recursion
- 🏛️ Class Creation
- 🪄 Metaclass Execution

---

# 🔥 2. The Big Picture

Suppose:

```python
x = 10

def add(a, b):
    return a + b

result = add(x, 20)

print(result)
```

Conceptually:

```text
Python source
    ↓
parse / compile
    ↓
module code object
    ↓
module execution starts
    ↓
x → integer object 10
    ↓
add → function object
    ↓
x resolved
    ↓
add called
    ↓
new execution frame
    ├── a → 10
    └── b → 20
    ↓
a + b evaluated
    ↓
30 returned
    ↓
callee frame exits
    ↓
result → 30
    ↓
print(result)
```

> **Execution model = code + state + control flow + name resolution.**

---

# 📝 3. Source Code

Source code is the text you write:

```python
name = "Kaushik"
print(name)
```

It is not itself a sequence of CPU instructions.

Python first has to understand its structure.

---

# 🔤 4. Tokenization

Source characters are recognized as lexical tokens.

Example:

```python
x = 10 + 20
```

Conceptually:

```text
NAME      x
OP        =
NUMBER    10
OP        +
NUMBER    20
```

Pipeline:

```text
characters
   ↓
tokens
```

---

# 🌳 5. Parsing and AST

Tokens are arranged into grammatical structure.

```python
x = 10 + 20
```

Conceptual AST:

```text
Assign
 ├── target: x
 └── value:
      BinOp
       ├── 10
       ├── +
       └── 20
```

Try:

```python
import ast

tree = ast.parse("x = 10 + 20")
print(ast.dump(tree, indent=2))
```

AST is about **structure**, not execution state.

---

# ⚙️ 6. Compilation

Python can compile source into a **code object**.

```python
source = "x = 10 + 20"

code = compile(
    source,
    "<demo>",
    "exec",
)

print(type(code))
```

Conceptual pipeline:

```text
Source
  ↓
Parse
  ↓
AST
  ↓
Compile
  ↓
Code Object
```

---

# 🧬 7. Code Object

Code object ko executable blueprint samjho.

```python
def add(a, b):
    return a + b
```

Related function internals can be inspected through:

```python
print(add.__code__)
print(add.__code__.co_name)
print(add.__code__.co_varnames)
print(add.__code__.co_consts)
```

Important:

```text
Code Object ≠ Function Object
```

Function object can carry code plus runtime metadata such as globals/defaults/closure information.

---

# 🧩 8. Code Object vs Frame

### 🧬 Code Object

"What code can execute?"

### 🖼️ Frame

"What execution is active right now?"

Mental model:

```text
Code Object
    ↓
execution of that code
    ↓
Frame
```

A single code object can be used by multiple function invocations, each with its own execution state.

---

# 🖼️ 9. Execution Frame

A frame represents active execution context.

Conceptually it includes access to:

```text
🧬 current code object
🗂️ local state
🌍 global namespace
🐍 builtins
🧮 execution position/state
🥞 caller relationship
```

Inspect:

```python
import inspect

def demo(x):
    frame = inspect.currentframe()

    if frame is not None:
        print(frame.f_code.co_name)
        print(frame.f_locals)
        print(frame.f_globals)

demo(42)
```

---

# 🥞 10. Call Stack

Nested calls:

```python
def c():
    return 3

def b():
    return c()

def a():
    return b()

a()
```

Conceptual stack:

```text
┌──────────────┐
│ frame: c()   │ ← currently active
├──────────────┤
│ frame: b()   │
├──────────────┤
│ frame: a()   │
├──────────────┤
│ module       │
└──────────────┘
```

Call:

```text
PUSH frame
```

Return:

```text
POP frame
```

---

# 🧠 11. Recursion

```python
def countdown(n):
    if n == 0:
        return
    countdown(n - 1)
```

For:

```python
countdown(3)
```

Stack conceptually grows:

```text
countdown(3)
countdown(2)
countdown(1)
countdown(0)
```

Then unwinds.

This is why excessive recursive depth can eventually fail.

---

# 📦 12. Object vs Name

Python variables are better understood as **names bound to objects**.

```python
x = 10
```

Mental model:

```text
x ───────→ integer object 10
```

Not:

```text
x = box containing 10
```

---

# 🔗 13. Binding

```python
x = 10
```

means roughly:

```text
evaluate RHS
   ↓
obtain object 10
   ↓
bind name x
```

Then:

```python
x = 20
```

rebinds `x`.

---

# 🌍 14. Namespace

Namespace is a mapping of names to objects.

Example:

```python
x = 10
name = "Alice"
```

Conceptual:

```text
"x"    → 10
"name" → "Alice"
```

Important namespaces:

```text
Local
Enclosing
Global
Builtins
```

---

# 🔎 15. Name Resolution — LEGB

Useful mental model:

```text
L → Local
E → Enclosing
G → Global
B → Builtins
```

Example:

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()

outer()
```

Lookup inside `inner()` finds local `x` first.

---

# 🪄 16. `global`

```python
count = 0

def increment():
    global count
    count += 1
```

`global` tells Python that the assignment refers to a module-level global binding.

It does not mean "make a variable globally accessible everywhere" in a vague sense; it changes binding behavior inside the current function scope.

---

# 🪄 17. `nonlocal`

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    return count
```

`nonlocal` targets a binding in an enclosing function scope.

---

# 🔗 18. Closure

```python
def outer(x):
    def inner():
        return x

    return inner
```

```python
f = outer(10)
print(f())
```

`inner` retains access to `x`.

Mental model:

```text
outer executes
    ↓
x = 10
    ↓
inner created
    ↓
inner keeps enclosing binding access
    ↓
outer returns
    ↓
f() still accesses x
```

---

# 🧬 19. Closure Cells

Inspect:

```python
def outer(x):
    def inner():
        return x
    return inner

f = outer(10)

print(f.__closure__)

if f.__closure__:
    print([
        cell.cell_contents
        for cell in f.__closure__
    ])
```

Conceptually:

```text
function
   ↓
closure
   ↓
cell
   ↓
captured object
```

---

# 🧩 20. Expression

Examples:

```python
10
x
x + 20
func()
obj.attr
items[0]
```

Expression evaluation usually produces a result or participates in a larger computation.

---

# 🔀 21. Statement

Examples:

```python
x = 10
if x:
    ...
for item in items:
    ...
return x
raise error
import math
```

Simplified:

```text
Expression → computation/value
Statement   → action/control/binding
```

Many statements contain expressions.

---

# 🧮 22. Evaluation Order

Consider:

```python
def first():
    print("first")
    return 1

def second():
    print("second")
    return 2

x = first() + second()
```

Evaluation proceeds left-to-right for the relevant operands:

```text
first()
  ↓
second()
  ↓
addition
  ↓
x binding
```

Output:

```text
first
second
```

Do not reduce all Python execution to naive physical line-by-line execution; control-flow constructs can change the path.

---

# ☎️ 23. Function Call Execution

For:

```python
result = add(10, 20)
```

Conceptual sequence:

```text
1. Resolve add
2. Evaluate argument 10
3. Evaluate argument 20
4. Prepare call
5. Enter callee execution state
6. Bind parameters
7. Execute body
8. Produce return value
9. Exit callee
10. Bind result
```

---

# 🧩 24. Parameter Binding

```python
def add(a, b):
    return a + b

add(10, 20)
```

Conceptually:

```text
10 → a
20 → b
```

Keyword arguments also require argument-to-parameter matching.

---

# 📦 25. `*args` and `**kwargs`

```python
def demo(*args, **kwargs):
    print(args)
    print(kwargs)
```

Call:

```python
demo(1, 2, x=10)
```

Conceptually:

```text
positional arguments
       ↓
args collection

keyword arguments
       ↓
kwargs mapping
```

---

# 🔄 26. `return`

```python
def add():
    return 10
```

Conceptual flow:

```text
evaluate 10
   ↓
return to caller
   ↓
current function execution ends
```

Compare:

```text
continue → next loop iteration
break    → exit current loop
return   → exit current function
raise    → exception control flow
```

---

# 🚨 27. `raise`

```python
raise ValueError("bad")
```

Execution does not simply move to the next line.

Conceptually:

```text
raise
  ↓
exception propagation
  ↓
search for handler
  ↓
unwind execution contexts
  ↓
handler or program-level failure
```

---

# 🌀 28. Exception Propagation

```python
def c():
    raise ValueError("bad")

def b():
    c()

def a():
    b()

a()
```

Conceptually:

```text
c raises
 ↓
c frame cannot handle
 ↓
b
 ↓
b cannot handle
 ↓
a
 ↓
a cannot handle
 ↓
caller / top-level
```

If a handler exists:

```text
raise
 ↓
unwind until handler
 ↓
except
 ↓
continue
```

---

# 🧹 29. `finally`

```python
try:
    work()
finally:
    cleanup()
```

Control path:

```text
try
 ↓
normal OR exceptional completion
 ↓
finally
 ↓
continue / return / propagate
```

Resource cleanup often relies on this mechanism and on context managers.

---

# 🔗 30. `with`

```python
with resource:
    work()
```

Mental model:

```text
enter
  ↓
body
  ↓
exit
```

If body raises:

```text
enter
 ↓
body raises
 ↓
exit gets exception information
 ↓
suppress OR propagate
```

---

# 📥 31. Import Is Executable

```python
import mymodule
```

Import is not simply "read text from disk".

Conceptually:

```text
request module
    ↓
import machinery
    ↓
find/load module
    ↓
initialize module state
    ↓
execute module top-level code
    ↓
module namespace available
    ↓
bind imported name
```

---

# 📦 32. Top-Level Module Execution

Suppose:

```python
# demo_module.py
print("module started")

x = 10
```

Then:

```python
import demo_module
```

can cause:

```text
module started
```

because top-level module code executes during initialization.

---

# 🛡️ 33. `if __name__ == "__main__"`

Pattern:

```python
def main():
    print("running")

if __name__ == "__main__":
    main()
```

Direct execution:

```text
python app.py
    ↓
__name__ == "__main__"
    ↓
main()
```

Import:

```text
import app
    ↓
__name__ == module name
    ↓
guard usually false
```

This separates reusable module setup from script entry behavior.

---

# 🔄 34. Import Caching Mental Model

Python import machinery keeps module state associated with `sys.modules`.

Conceptually:

```text
import X
   ↓
X already loaded?
 ┌──────┴──────┐
yes           no
 ↓             ↓
reuse         load/initialize
```

This is why importing an already-loaded module is not simply equivalent to executing its source from scratch every time.

---

# 🔁 35. Circular Imports

```text
A imports B
B imports A
```

Because module initialization is execution, circular imports can expose partially initialized module state.

Mental model:

```text
A starts
 ↓
A imports B
 ↓
B starts
 ↓
B imports A
 ↓
A is already being initialized
```

---

# 🏛️ 36. Class Definition Is Executable

```python
class User:
    x = 10

    def hello(self):
        return "hi"
```

Class statement execution roughly involves:

```text
create class-definition namespace
       ↓
execute class body
       ↓
collect resulting namespace
       ↓
create class object
       ↓
bind User
```

Method body itself does not normally execute merely because the class is defined.

---

# 🏛️ 37. Class Body vs Method Body

```python
class Demo:
    print("class body")

    def hello(self):
        print("method body")
```

During class definition:

```text
class body
```

runs.

Later:

```python
Demo().hello()
```

runs:

```text
method body
```

---

# 🪄 38. Metaclass Execution

Class creation may invoke metaclass machinery.

Conceptual:

```text
class statement
    ↓
metaclass selection
    ↓
class namespace preparation
    ↓
class body execution
    ↓
class object construction
```

This is one reason metaclasses are powerful.

---

# ➕ 39. Operators Can Execute Custom Behavior

```python
a + b
```

For user-defined objects, operator protocols may be involved.

Example:

```python
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(
            self.value + other.value
        )

a = Number(10)
b = Number(20)

c = a + b
```

Mental model:

```text
a + b
 ↓
operator dispatch
 ↓
__add__ / related protocol
```

Operators are syntax for behavior, not just primitive math.

---

# 📍 40. Attribute Access Can Execute

```python
obj.value
```

Attribute lookup can involve:

```text
__getattribute__
__getattr__
descriptors
properties
class lookup
instance lookup
```

Example:

```python
class Demo:
    @property
    def value(self):
        return 42

d = Demo()
print(d.value)
```

`d.value` executes property behavior.

---

# 🧩 41. Subscription Can Execute

```python
items[0]
```

For custom objects, `__getitem__` may handle the operation.

Assignment:

```python
items[0] = 100
```

may invoke subscription-assignment behavior.

---

# ☎️ 42. Callable Objects

```python
obj()
```

If the object is callable, call machinery is used.

Example:

```python
class Service:
    def __call__(self):
        return "executed"

service = Service()

print(service())
```

Conceptually:

```text
service()
  ↓
callable protocol
  ↓
__call__()
```

---

# 🧠 43. Bound Methods

```python
class User:
    def greet(self):
        return "hi"

u = User()
m = u.greet
```

Attribute access creates a bound callable view with instance context.

```text
function on class
      ↓
attribute lookup
      ↓
bound method
      ↓
self = u
```

---

# 🔬 44. Descriptor Execution

Properties are a common descriptor example.

```python
class User:
    def __init__(self):
        self._name = "Kaushik"

    @property
    def name(self):
        return self._name
```

Then:

```python
u.name
```

runs property access logic.

---

# 🔄 45. `for` Loop Execution

```python
for item in items:
    print(item)
```

Mental model:

```text
iter(items)
   ↓
iterator
   ↓
next(iterator)
   ↓
item binding
   ↓
body
   ↓
next(iterator)
   ↓
...
   ↓
StopIteration
   ↓
loop ends
```

This is why `for` works with much more than lists.

---

# 🧵 46. Iterator Protocol

Conceptually:

```python
iterator = iter(obj)

while True:
    try:
        item = next(iterator)
    except StopIteration:
        break
```

A normal `for` loop hides this machinery.

---

# ⏸️ 47. Generator Execution

```python
def numbers():
    print("A")
    yield 1
    print("B")
    yield 2
```

Calling:

```python
g = numbers()
```

creates generator state.

It does not mean the whole body has completed.

Then:

```python
next(g)
```

starts/resumes execution until the next suspension point.

---

# ⏸️ 48. `yield` Means Suspend

Example:

```python
def demo():
    print("A")
    yield 1
    print("B")
    yield 2
```

Sequence:

```text
next()
 ↓
print A
 ↓
yield 1
 ↓
PAUSE
```

Next call:

```text
resume
 ↓
print B
 ↓
yield 2
 ↓
PAUSE
```

---

# 🧬 49. Generator State

Generator maintains resumable execution state conceptually containing:

```text
code/state
local bindings
suspension position
```

Mental model:

```text
Normal function:
call → run → return

Generator:
create → resume → yield → resume → yield → finish
```

---

# ⏳ 50. Coroutine Execution

```python
async def fetch():
    ...
```

Calling it produces a coroutine object.

Conceptual lifecycle:

```text
async function call
       ↓
coroutine object
       ↓
scheduled / awaited
       ↓
execute
       ↓
await
       ↓
suspend
       ↓
resume
       ↓
return
```

---

# ⏳ 51. `await`

`await` allows coroutine progress to suspend while an awaited operation is not ready to complete.

Mental model:

```text
coroutine
   ↓
await something
   ↓
suspend current coroutine
   ↓
other async work can progress
   ↓
resume later
```

`await` is not the same thing as blocking an OS thread.

---

# 🧠 52. Default Argument Evaluation

Classic example:

```python
def add(item, items=[]):
    items.append(item)
    return items
```

Calls:

```python
print(add(1))
print(add(2))
```

can produce:

```text
[1]
[1, 2]
```

Reason:

```text
default object
   ↓
created/associated at function definition time
   ↓
reused by calls that use that default
```

Safer:

```python
def add(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

---

# 🧠 53. Rebinding vs Mutation

```python
items = []

def rebind(items):
    items = [100]

def mutate(items):
    items.append(100)
```

Rebinding:

```text
local name → new object
```

Mutation:

```text
existing object changes
```

This distinction explains many Python bugs.

---

# 🔗 54. Argument Passing Mental Model

Better mental model:

> **Arguments provide object references that are bound to parameters.**

Example:

```python
items = [1, 2]

def add(items):
    items.append(3)

add(items)
```

Inside:

```text
items(parameter)
      │
      └────→ same list object
                     ↑
                   caller name
```

---

# 🧠 55. Closure Lifetime vs Frame Lifetime

```python
def outer():
    x = 10

    def inner():
        return x

    return inner
```

After:

```python
f = outer()
```

the `outer` invocation has completed.

Yet `inner` can still access `x`.

Thus:

```text
function frame lifetime
   ≠
captured object lifetime
```

---

# 🧠 56. Object Lifetime vs Frame Lifetime

```python
def make():
    values = [1, 2, 3]
    return values

result = make()
```

Function execution ends.

The list remains because `result` references it.

So:

```text
frame disappears
object survives
```

---

# 🧠 57. `and` / `or` Short-Circuit

```python
False and work()
```

The right side generally isn't evaluated because the left side determines the result.

```python
True or work()
```

Similarly, the right side can be skipped.

Mental model:

```text
evaluate left
   ↓
does left determine result?
  ├── yes → stop
  └── no  → evaluate right
```

Also:

```python
x = "hello" and 123
```

returns:

```text
123
```

`and`/`or` return operands, not guaranteed boolean values.

---

# 🔀 58. Conditional Expression

```python
result = 10 if condition else 20
```

Conceptual:

```text
condition
  ↓
True  → evaluate 10
False → evaluate 20
```

Only the selected branch expression needs to execute.

---

# 🔁 59. `break`

```python
for x in range(10):
    if x == 3:
        break
```

Control:

```text
0
1
2
3
↓
loop exits
```

---

# ⏭️ 60. `continue`

```python
for x in range(3):
    if x == 1:
        continue
    print(x)
```

At `x == 1`:

```text
skip rest of body
   ↓
next iteration
```

---

# 🚨 61. `return` vs `break` vs `continue` vs `raise`

| Keyword | Control effect |
|---|---|
| `continue` | next loop iteration |
| `break` | exit current loop |
| `return` | exit current function |
| `raise` | transfer control through exception handling |

---

# 🎯 62. Function Definition vs Function Call

Definition:

```python
def greet():
    print("hello")
```

Normally creates a function object and binds the name.

Call:

```python
greet()
```

executes its body.

So:

```text
definition ≠ invocation
```

---

# 🪄 63. Decorator Execution

```python
@decorator
def greet():
    ...
```

Conceptually close to:

```python
def greet():
    ...

greet = decorator(greet)
```

The decorator application occurs around function definition time; the wrapped function body executes when called.

Stack:

```python
@a
@b
def f():
    pass
```

roughly becomes:

```python
f = a(b(f))
```

---

# 🧪 64. `exec()`

`exec()` supports execution of statement code.

```python
namespace = {}

exec(
    "x = 10\n"
    "y = 20",
    namespace,
)

print(namespace["x"])
print(namespace["y"])
```

Conceptually:

```text
source string
   ↓
compile/execute
   ↓
namespace changes
```

⚠️ Never execute untrusted input with `exec()`.

---

# 🧪 65. `eval()`

`eval()` evaluates an expression.

```python
result = eval("10 + 20")
print(result)
```

⚠️ Untrusted input to `eval()` can become arbitrary code execution.

---

# ⚙️ 66. `compile()`

```python
code = compile(
    "x = 10",
    "<string>",
    "exec",
)

namespace = {}
exec(code, namespace)

print(namespace["x"])
```

Pipeline:

```text
source
 ↓
compile
 ↓
code object
 ↓
exec
 ↓
namespace mutation
```

---

# 🔬 67. Bytecode

CPython uses a virtual-machine-style execution model involving bytecode/instructions.

Inspect:

```python
import dis

def add(a, b):
    return a + b

dis.dis(add)
```

Use bytecode to answer:

```text
What operations are performed?
Which values are loaded?
Where does control move?
```

---

# ⚠️ 68. Bytecode Is Not the Language Specification

Very important:

```text
Python language semantics
        ≠
specific CPython bytecode details
```

Instruction sets and implementation strategies can change.

So:

```text
learn semantics first
learn bytecode second
```

---

# 🧮 69. Evaluation Stack — Conceptual

For:

```python
10 + 20
```

A stack-oriented mental model can look like:

```text
push 10
push 20
perform addition
push 30
```

This is a teaching abstraction for understanding interpreter execution.

Do not assume every implementation/version uses exactly this internal sequence.

---

# 🔬 70. Evaluation Loop — Conceptual

A simplified virtual-machine mental model:

```text
while work remains:
    fetch next instruction
    dispatch operation
    manipulate runtime state
    continue
```

Real interpreter implementations are considerably more sophisticated.

---

# 🧠 71. Current Execution State

At any moment, ask:

```text
1. Which code is executing?
2. Which frame is active?
3. What are the local bindings?
4. Which globals are visible?
5. Which builtins are visible?
6. What expression is being evaluated?
7. Is execution inside a loop?
8. Is execution suspended?
9. Is an exception propagating?
```

This is the core debugger mindset.

---

# 🔍 72. Stack Traces

Suppose:

```python
def c():
    return 1 / 0

def b():
    c()

def a():
    b()

a()
```

Traceback represents the call path:

```text
a
 ↓
b
 ↓
c
 ↓
ZeroDivisionError
```

Read tracebacks from the bottom for the immediate failure site, while also using the higher frames to understand the caller chain.

---

# 🔬 73. Frame Inspection

```python
import inspect

def c():
    frame = inspect.currentframe()

    if frame is not None:
        print("current:", frame.f_code.co_name)

        caller = frame.f_back

        if caller is not None:
            print(
                "caller:",
                caller.f_code.co_name
            )

def b():
    c()

b()
```

This gives a direct feel for the runtime call chain.

---

# 🧪 74. `f_locals`

```python
import inspect

def demo():
    x = 10
    y = 20

    frame = inspect.currentframe()

    if frame is not None:
        print(frame.f_locals)

demo()
```

Use this for inspection/debugging.

Do not treat arbitrary mutation of `f_locals` as a reliable way to change live local variables.

---

# 🌍 75. `f_globals`

```python
x = 100

import inspect

def demo():
    frame = inspect.currentframe()

    if frame is not None:
        print(frame.f_globals["x"])

demo()
```

---

# 🧬 76. Function Metadata

Example:

```python
def add(a: int, b: int = 1) -> int:
    return a + b
```

Inspect:

```python
print(add.__name__)
print(add.__code__)
print(add.__defaults__)
print(add.__annotations__)
print(add.__globals__)
print(add.__closure__)
```

A function object is much richer than "just source code".

---

# 🏷️ 77. Name Binding Events

Names can be bound through:

```text
assignment
function definition
class definition
import
for target
with target
exception target
pattern matching
parameters
comprehensions
```

Example:

```python
for item in items:
    ...
```

`item` is a binding target.

---

# 🧩 78. Comprehension Execution

```python
values = [
    x * 2
    for x in range(5)
]
```

Conceptually:

```text
create/obtain iterable
    ↓
iterate
    ↓
bind x
    ↓
evaluate x * 2
    ↓
collect result
```

Comprehensions have their own scoping details; don't treat them as pure textual macro expansion of a `for` loop.

---

# 🧠 79. Late Binding in Closures

Classic example:

```python
funcs = []

for i in range(3):
    funcs.append(
        lambda: i
    )

print([f() for f in funcs])
```

The lambdas refer to the later-resolved name `i`, so the common result is:

```text
[2, 2, 2]
```

A common capture pattern:

```python
funcs = []

for i in range(3):
    funcs.append(
        lambda i=i: i
    )
```

Now each function receives its own default-bound value.

---

# 🧠 80. Type Hints and Execution

```python
x: int = "hello"
```

An annotation does not by itself mean Python will perform automatic runtime type enforcement.

Static tools may analyze this code:

```text
Python runtime → executes
Type checker   → analyzes
```

Keep these worlds distinct.

---

# 🌐 81. Process vs Runtime vs Python Code

Useful hierarchy:

```text
Operating System Process
        ↓
Python Runtime
        ↓
Interpreter
        ↓
Code Objects / Frames
        ↓
Objects / Namespaces
```

A Python process can contain much more than a single user function executing.

---

# 🧠 82. Execution Model + Backend

Consider:

```python
user = repository.get_user(user_id)
```

One source line may trigger:

```text
name lookup
 ↓
attribute lookup
 ↓
method binding
 ↓
function call
 ↓
new frame
 ↓
query creation
 ↓
DB I/O
 ↓
object/result creation
 ↓
return
```

So:

> **One source line ≠ one runtime operation.**

---

# 🏗️ 83. Web Request Mental Model

For a typical Python web service:

```text
HTTP Request
    ↓
framework routing
    ↓
handler lookup
    ↓
handler call
    ↓
handler frame
    ↓
service calls
    ↓
repository calls
    ↓
I/O
    ↓
return / exception
    ↓
serialization
    ↓
HTTP Response
```

This helps connect language execution to production backend systems.

---

# 🧵 84. Worker Mental Model

```python
def handle(job):
    data = decode(job)
    result = process(data)
    save(result)
```

Execution:

```text
worker
 ↓
handle() frame
 ↓
decode() frame
 ↓
return
 ↓
process() frame
 ↓
return / exception
 ↓
save() frame
 ↓
return
 ↓
handle() return
```

Tracebacks expose these relationships when things fail.

---

# 🧠 85. Debugger Mental Model

Debugger features map naturally onto execution concepts:

```text
breakpoint → stop execution
step over  → execute current line/call boundary
step into  → enter called function
step out   → return from current function
locals     → inspect current namespace/state
stack      → inspect frame chain
```

---

# 🎯 86. Output Prediction #1 — Scope

```python
x = 10

def demo():
    x = 20
    print(x)

demo()
print(x)
```

Output:

```text
20
10
```

Reason:

```text
function x → local
module x   → global
```

---

# 🎯 87. Output Prediction #2 — Global Lookup

```python
x = 10

def demo():
    print(x)

x = 20
demo()
```

Output:

```text
20
```

`demo()` performs the lookup when called.

---

# 🎯 88. Output Prediction #3 — Closure

```python
def outer():
    x = 10

    def inner():
        return x + 5

    return inner

f = outer()

print(f())
```

Output:

```text
15
```

---

# 🎯 89. Output Prediction #4 — Mutation

```python
items = []

def add():
    items.append(1)

add()

print(items)
```

Output:

```text
[1]
```

The function mutates the existing object.

---

# 🎯 90. Output Prediction #5 — Rebinding

```python
items = []

def replace():
    items = [1]

replace()

print(items)
```

Output:

```text
[]
```

The function created a local binding.

---

# 🎯 91. Output Prediction #6 — Generator

```python
def gen():
    print("A")
    yield 1
    print("B")
    yield 2

g = gen()

print("C")
print(next(g))
print("D")
print(next(g))
```

Output:

```text
C
A
1
D
B
2
```

Key:

```text
gen() → generator object
next() → execute until yield
```

---

# 🎯 92. Output Prediction #7 — Default Argument

```python
def add(item, items=[]):
    items.append(item)
    return items

print(add(1))
print(add(2))
```

Output:

```text
[1]
[1, 2]
```

---

# 🎯 93. Output Prediction #8 — Evaluation Order

```python
def f(label, value):
    print(label)
    return value

x = f("A", 1) + f("B", 2)
```

Output:

```text
A
B
```

Final:

```text
x == 3
```

---

# 🎯 94. Output Prediction #9 — Exception

```python
def demo():
    print("A")
    raise ValueError("oops")
    print("B")

demo()
```

Output before failure:

```text
A
```

`"B"` is not reached.

---

# 🎯 95. Output Prediction #10 — finally

```python
try:
    print("A")
    1 / 0
except ZeroDivisionError:
    print("B")
finally:
    print("C")
```

Output:

```text
A
B
C
```

---

# 🎯 96. Output Prediction #11 — Context Manager

```python
class Demo:
    def __enter__(self):
        print("enter")
        return self

    def __exit__(self, *args):
        print("exit")

with Demo():
    print("body")
```

Output:

```text
enter
body
exit
```

---

# 🎯 97. Output Prediction #12 — Class Body

```python
class Demo:
    print("class")

    def method(self):
        print("method")

print("after")
```

Output:

```text
class
after
```

`method` body does not execute during class definition.

---

# 🎯 98. Output Prediction #13 — Decorator Timing

```python
def deco(fn):
    print("decorate")
    return fn

@deco
def hello():
    print("hello")

print("ready")
hello()
```

Order:

```text
decorate
ready
hello
```

Decorator application happens before the later function call.

---

# 🎯 99. Output Prediction #14 — Short Circuit

```python
def work():
    print("work")
    return True

False and work()
True or work()
```

`work()` is not called.

Why?

```text
False and X → already determined
True or X   → already determined
```

---

# 🎯 100. Output Prediction #15 — Call Stack

```python
def a():
    return b()

def b():
    return c()

def c():
    return 42

print(a())
```

Execution path:

```text
a
 ↓
b
 ↓
c
 ↓
42
 ↑
b
 ↑
a
 ↑
print
```

---

# 🔬 101. Tiny Execution Experiment

```python
import inspect

def c():
    frame = inspect.currentframe()

    if frame is not None:
        while frame:
            print(frame.f_code.co_name)
            frame = frame.f_back

def b():
    c()

def a():
    b()

a()
```

Goal:

```text
observe active call chain
```

---

# 🔬 102. Bytecode Experiment

```python
import dis

def calculate(a, b):
    return a * 2 + b

dis.dis(calculate)
```

Questions:

```text
Which values are loaded?
Where does multiplication happen?
Where does addition happen?
Where is the result returned?
```

Exact instruction names depend on Python implementation/version.

---

# 🧪 103. Compile/Exec Experiment

```python
source = """
x = 10
y = 20
result = x + y
"""

code = compile(
    source,
    "<experiment>",
    "exec",
)

namespace = {}

exec(code, namespace)

print(namespace["result"])
```

Mental pipeline:

```text
source
 ↓
code object
 ↓
exec
 ↓
namespace
 ↓
result
```

---

# 🧪 104. Closure Experiment

```python
def outer(x):
    def inner():
        return x
    return inner

f = outer(100)

print(f())
print(f.__closure__)
```

Observe how runtime state survives the outer call.

---

# 🧪 105. Generator Experiment

```python
def stream():
    print("start")
    yield 1
    print("middle")
    yield 2
    print("end")

g = stream()

print("created")
print(next(g))
print("between")
print(next(g))
```

Predict before running.

---

# 🧠 106. Execution State Checklist

At any confusing line, ask:

```text
☐ Which frame is active?
☐ Which code object is executing?
☐ What are local bindings?
☐ What are enclosing bindings?
☐ What are global bindings?
☐ Which builtins are available?
☐ Which object does this name reference?
☐ What expression is evaluated first?
☐ Could attribute access execute code?
☐ Could operator dispatch execute code?
☐ Could this call create a new frame?
☐ Could an exception change control flow?
☐ Is execution suspended?
☐ Is module initialization involved?
```

---

# 🔥 107. The Ultimate Execution Diagram

```text
                         📝 SOURCE
                            │
                            ▼
                        🔤 TOKENS
                            │
                            ▼
                         🌳 AST
                            │
                            ▼
                       ⚙️ COMPILE
                            │
                            ▼
                    🧬 CODE OBJECT
                            │
                            ▼
                     ▶️ EXECUTION
                            │
                            ▼
                      🖼️ FRAME
                            │
            ┌───────────────┼────────────────┐
            ▼               ▼                ▼
         🗂️ LOCALS       🌍 GLOBALS       🐍 BUILTINS
            │               │                │
            └───────────────┼────────────────┘
                            ▼
                       🔎 NAME LOOKUP
                            │
                            ▼
                     🧮 EVALUATION
                            │
       ┌────────────────────┼────────────────────┐
       ▼                    ▼                    ▼
   ➕ OPERATORS          ☎️ CALLS             📍 ATTRIBUTES
       │                    │                    │
       ▼                    ▼                    ▼
    protocols          new frame            descriptors
                            │
                            ▼
                       🥞 STACK
                            │
          ┌─────────────────┼──────────────────┐
          ▼                 ▼                  ▼
       ↩️ RETURN         🚨 RAISE          ⏸️ SUSPEND
          │                 │                  │
          ▼                 ▼                  ▼
      frame exit          unwind          yield/await
          │                 │                  │
          └─────────────────┼──────────────────┘
                            ▼
                      ▶️ CONTINUE / EXIT
```

---

# 🏆 108. Master Table

| Concept | Meaning | Mental Question |
|---|---|---|
| Source | Python text | What did I write? |
| Token | lexical unit | How is text divided? |
| AST | syntax structure | What is the program structure? |
| Code object | compiled executable representation | What code can run? |
| Frame | active execution state | What is running now? |
| Namespace | name → object mapping | What does this name refer to? |
| Scope | name-resolution/binding rules | Where is Python looking? |
| Call stack | active frame chain | Who called whom? |
| Expression | computable construct | What value/result is produced? |
| Statement | action/control/binding | What execution step occurs? |
| Iterator | next-value provider | What value comes next? |
| Generator | resumable execution | Where did we pause? |
| Coroutine | async resumable state | Where do we await? |
| Exception | non-local control flow | Where is it handled? |
| Import | module initialization/loading | What code executes? |
| Descriptor | attribute protocol | What runs on access? |
| Bytecode | implementation detail | How might CPython execute it? |

---

# 🚨 109. Common Mistakes

## ❌ "Variable is a box"

Think:

```text
name → object
```

---

## ❌ "Function definition executes the body"

No.

```text
define
  ↓
function object

call
  ↓
body execution
```

---

## ❌ "`for` is only an array loop"

No.

Python's iteration protocol supports many iterable types.

---

## ❌ "Exception just prints an error"

No.

Exception changes control flow and can unwind multiple frames.

---

## ❌ "`yield` is same as `return`"

No.

```text
yield → suspend/resume
return → function exit
```

---

## ❌ "`await` means sleep"

No.

It represents asynchronous suspension/coordination.

---

## ❌ "Import only loads text"

No.

Module initialization can execute top-level code.

---

## ❌ "Class definition only declares a structure"

No.

Class body itself executes.

---

## ❌ "Bytecode never changes"

Implementation details can change.

---

## ❌ "Type hint guarantees runtime type safety"

Not automatically.

---

## ❌ "One line means one operation"

One line may trigger many nested calls, lookups and protocols.

---

# 🧠 110. Production Debugging Formula

When a runtime bug appears:

```text
BUG
 ↓
Which code block?
 ↓
Which frame?
 ↓
Which caller?
 ↓
Which name?
 ↓
Which object?
 ↓
Which operation?
 ↓
Which protocol?
 ↓
Which control flow?
 ↓
Return or exception?
```

This is an excellent mental model for debugging Python services.

---

# 🚀 111. Python Mastery Path

```text
01 📝 Syntax
      ↓
02 🔤 Tokens
      ↓
03 🌳 AST
      ↓
04 ⚙️ Compilation
      ↓
05 🧬 Code Objects
      ↓
06 🖼️ Frames
      ↓
07 🥞 Call Stack
      ↓
08 🗂️ Namespaces
      ↓
09 🔎 Name Resolution
      ↓
10 🧮 Evaluation Order
      ↓
11 🔄 Iterators
      ↓
12 🚨 Exceptions
      ↓
13 📥 Imports
      ↓
14 🪄 Decorators
      ↓
15 🧩 Descriptors
      ↓
16 ⏸️ Generators
      ↓
17 ⏳ Async / Await
      ↓
18 🔬 Bytecode
      ↓
19 🐍 Python Runtime
      ↓
20 🏆 Language Mastery
```

---

# 🎯 112. 20 Mastery Questions

1. What is a code object?
2. What is an execution frame?
3. What is the difference between code and execution?
4. Why does a function call create new execution state?
5. What is a namespace?
6. What is the difference between a name and an object?
7. What is LEGB?
8. How does a closure survive the outer call?
9. Why does `for` use `iter()` / `next()` semantics?
10. How does `yield` suspend execution?
11. How does `await` suspend a coroutine?
12. How does an exception propagate through frames?
13. Why can importing a module execute code?
14. Why is a class definition executable?
15. Why can `obj.attr` run custom code?
16. Why can `a + b` invoke a protocol?
17. Why can mutable default arguments persist?
18. Why is `eval()` dangerous with untrusted input?
19. Why can bytecode change while language semantics remain stable?
20. How would you explain the call stack of a nested function?

---

# 🏁 113. Final Mental Model

Remember these six lines:

```text
🧬 Code Object
→ what code can execute

🖼️ Frame
→ what execution is active now

🗂️ Namespace
→ what names point to

📍 Scope
→ where names are resolved

🥞 Call Stack
→ who called whom

🔀 Control Flow
→ where execution goes next
```

And the complete idea:

```text
SOURCE
  ↓
COMPILE
  ↓
CODE OBJECT
  ↓
FRAME
  ↓
NAMESPACES
  ↓
EVALUATION
  ↓
CALL / LOOP / BRANCH
  ↓
RETURN / EXCEPTION / YIELD / AWAIT
  ↓
CONTINUE / EXIT
```

> 🏆 **Python execution ko deeply samajh liya = Python ke functions, scope, OOP, decorators, exceptions, generators, async aur runtime internals samajhne ki foundation strong ho gayi.**

---

# 📚 114. Official References

- Python Execution Model:
  https://docs.python.org/3/reference/executionmodel.html

- Expressions:
  https://docs.python.org/3/reference/expressions.html

- Simple Statements:
  https://docs.python.org/3/reference/simple_stmts.html

- Import System:
  https://docs.python.org/3/reference/import.html

- `inspect`:
  https://docs.python.org/3/library/inspect.html

- `dis`:
  https://docs.python.org/3/library/dis.html

- `compile()`:
  https://docs.python.org/3/library/functions.html#compile

- `eval()`:
  https://docs.python.org/3/library/functions.html#eval

- `exec()`:
  https://docs.python.org/3/library/functions.html#exec
