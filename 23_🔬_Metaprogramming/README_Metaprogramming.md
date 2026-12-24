# 🔬 Python Metaprogramming

> 🎯 **Goal:** Python metaprogramming ko deeply master karna — **code that inspects, modifies, generates, registers, or controls other code/objects at runtime**. Topics: introspection, dynamic attributes, decorators, descriptors, class creation, metaclasses, `type()`, `__prepare__`, `__new__`, `__init__`, `__init_subclass__`, `__class_getitem__`, dynamic class generation, registries, plugin systems, AST/code generation awareness, import machinery, proxies, `inspect`, `getattr`/`setattr`, and production design.

---

# 🗺️ Metaprogramming Learning Map

| # | 🔬 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Metaprogramming kya hai | Code about code |
| 02 | 🔍 Introspection | Runtime information |
| 03 | `type()` | Inspect/create types |
| 04 | `id()` | Identity inspection |
| 05 | `dir()` | Attribute discovery |
| 06 | `vars()` | Namespace inspection |
| 07 | `getattr()` | Dynamic attribute access |
| 08 | `setattr()` | Dynamic attribute assignment |
| 09 | `hasattr()` | Existence checks |
| 10 | `delattr()` | Dynamic deletion |
| 11 | 🧩 `__dict__` | Runtime namespaces |
| 12 | 🧬 `__class__` | Runtime type |
| 13 | `inspect` | Deep introspection |
| 14 | 🏷️ Signatures | Function metadata |
| 15 | 🪄 Decorators | Function transformation |
| 16 | 🏷️ `functools.wraps` | Metadata preservation |
| 17 | 🧠 Closures | Captured runtime state |
| 18 | 🪄 Descriptors | Attribute behavior |
| 19 | `__get__` | Descriptor reads |
| 20 | `__set__` | Descriptor writes |
| 21 | `__delete__` | Descriptor deletion |
| 22 | `__set_name__` | Class creation hook |
| 23 | 🏗️ Dynamic Classes | `type()` class factory |
| 24 | 🧬 Metaclasses | Classes that create classes |
| 25 | `type.__new__` | Class-object creation |
| 26 | `type.__init__` | Class-object initialization |
| 27 | `__prepare__` | Class namespace preparation |
| 28 | `__init_subclass__` | Subclass customization |
| 29 | `__class_getitem__` | Generic class syntax |
| 30 | 🏷️ `__instancecheck__` | Custom `isinstance` |
| 31 | 🏷️ `__subclasscheck__` | Custom `issubclass` |
| 32 | 🧭 MRO | Runtime method resolution |
| 33 | 🔗 Class Registration | Automatic registry |
| 34 | 📚 Plugin Systems | Dynamic components |
| 35 | 🧩 Auto-Discovery | Runtime registration |
| 36 | 🏭 Class Factories | Dynamic object creation |
| 37 | 🧰 Function Factories | Dynamic callables |
| 38 | 🔧 Runtime Mutation | Changing objects/classes |
| 39 | 🪞 Proxy Objects | Forwarding behavior |
| 40 | 🧠 `__getattr__` | Dynamic APIs |
| 41 | 🧠 `__getattribute__` | Attribute interception |
| 42 | 📝 `__setattr__` | Mutation interception |
| 43 | 📦 `__slots__` | Layout control |
| 44 | 🔌 Import Hooks | Import machinery |
| 45 | `importlib` | Programmatic imports |
| 46 | 🗃️ `sys.modules` | Import cache |
| 47 | 🔄 Module Generation | Dynamic modules |
| 48 | 🌳 AST | Syntax-tree inspection |
| 49 | 🛠️ AST Transformation | Code transformation |
| 50 | ⚙️ `compile()` | Source → code object |
| 51 | 🚀 `exec()` | Execute generated code |
| 52 | ⚠️ `eval()` | Evaluate expressions |
| 53 | 🔐 Dynamic Code Security | Trust boundaries |
| 54 | 🧠 `__code__` | Code objects |
| 55 | 🧩 Function Construction | Runtime functions |
| 56 | 🏗️ Framework Patterns | ORM/validation/CLI |
| 57 | 🧪 Testing Metaprogramming | Stable introspection |
| 58 | 📊 Performance | Runtime overhead |
| 59 | ⚠️ Common Mistakes | Complexity traps |
| 60 | 🧪 Prediction Practice | Trace creation |
| 61 | 🏆 Production Architecture | Safe metaprogramming |
| 62 | 🏆 Metaprogramming Mastery | Complete mental model |

---

# 🧠 01. Metaprogramming Kya Hai?

Metaprogramming = aisa code jo:

```text
🔍 code inspect kare
🪄 code/object modify kare
🏗️ classes/functions generate kare
📚 runtime registry build kare
🧬 class creation control kare
```

Mental model:

```text
                 🔬 METAPROGRAMMING
                        │
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
       🔍 Inspect     🪄 Modify     🏗️ Generate
          │             │             │
          └─────────────┼─────────────┘
                        ▼
                    ⚙️ Runtime
```

---

# 🧠 02. Code About Code

Normal code:

```python
user.save()
```

Metaprogramming:

```python
discover_methods(User)
generate_schema(User)
register_plugin(User)
```

It operates one level above ordinary business operations.

---

# 🔍 03. Introspection

Runtime object inspect:

```python
value = 10

print(type(value))
print(id(value))
print(dir(value))
```

Questions:

```text
❓ What type?
❓ Which attributes?
❓ Which methods?
❓ What metadata?
```

---

# 🧬 04. `type()`

Inspect:

```python
type(10)
```

Create simple dynamic class:

```python
User = type(
    "User",
    (),
    {
        "role": "developer",
    },
)
```

Now:

```python
user = User()
```

---

# 🔎 05. `dir()`

```python
class User:
    name = "Kaushik"


user = User()

print(dir(user))
```

Useful for exploration but `dir()` is not a perfect list of every semantically accessible attribute.

---

# 🗃️ 06. `vars()`

```python
class User:

    role = "developer"

    def __init__(self):
        self.name = "Kaushik"


user = User()

print(vars(user))
print(vars(User))
```

Typically:

```text
vars(obj)
→ obj.__dict__ when available
```

---

# 🎯 07. `getattr()`

Dynamic attribute access:

```python
attribute = "name"

value = getattr(
    user,
    attribute,
)

print(value)
```

Default:

```python
value = getattr(
    user,
    "missing",
    "Guest",
)
```

---

# 📝 08. `setattr()`

Dynamic assignment:

```python
setattr(
    user,
    "role",
    "admin",
)
```

Equivalent conceptually to:

```python
user.role = "admin"
```

---

# ✅ 09. `hasattr()`

```python
if hasattr(user, "name"):
    print("✅ Exists")
```

It internally involves attribute access semantics, so properties/dynamic attributes may execute code.

---

# 🗑️ 10. `delattr()`

```python
delattr(
    user,
    "name",
)
```

Dynamic deletion.

---

# 🧩 11. `__dict__`

Object namespace:

```python
print(user.__dict__)
```

Class namespace:

```python
print(User.__dict__)
```

Some objects use slots and don't have a normal instance `__dict__`.

---

# 🧬 12. `__class__`

```python
print(user.__class__)
```

Usually:

```python
type(user)
```

---

# 🧰 13. `inspect`

```python
import inspect


def add(a, b=10):
    return a + b


print(
    inspect.signature(add)
)
```

Useful APIs:

```text
inspect.signature()
inspect.getmembers()
inspect.isfunction()
inspect.ismethod()
inspect.isclass()
inspect.getsource()
```

Some operations may fail for built-ins or generated/dynamic objects.

---

# 🏷️ 14. Runtime Signatures

```python
signature = inspect.signature(add)

for parameter in signature.parameters.values():
    print(
        parameter.name,
        parameter.kind,
        parameter.default,
    )
```

Frameworks use this kind of metadata for:

```text
🧩 Dependency injection
🌐 Routing
✅ Validation
🧪 Test tooling
```

---

# 🪄 15. Decorators as Metaprogramming

Decorator transforms callable behavior:

```python
def log_call(function):

    def wrapper(*args, **kwargs):
        print("📞 Calling")
        return function(
            *args,
            **kwargs,
        )

    return wrapper
```

This is metaprogramming because:

```text
function
 ↓
runtime transformation
 ↓
new callable
```

---

# 🧠 16. `functools.wraps`

Always preserve metadata when transparency is intended:

```python
from functools import wraps


def decorator(function):

    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(
            *args,
            **kwargs,
        )

    return wrapper
```

---

# 🧠 17. Closures

Runtime state capture:

```python
def make_validator(limit):

    def validate(value):
        return value <= limit

    return validate
```

`validate` remembers:

```text
limit
```

This is one of the foundations of decorator factories.

---

# 🪄 18. Descriptors

Descriptor class-level attribute behavior control karta hai.

Core hooks:

```text
__get__
__set__
__delete__
__set_name__
```

---

# 🔎 19. `__get__`

```python
class Field:

    def __get__(
        self,
        instance,
        owner,
    ):
        ...
```

Attribute read control.

---

# 📝 20. `__set__`

```python
class Field:

    def __set__(
        self,
        instance,
        value,
    ):
        ...
```

Assignment control.

---

# 🗑️ 21. `__delete__`

```python
class Field:

    def __delete__(
        self,
        instance,
    ):
        ...
```

Deletion control.

---

# 🏷️ 22. `__set_name__`

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name
```

Python class creation ke time descriptor ko assigned attribute name provide karta hai.

---

# 🏗️ 23. Dynamic Class with `type()`

Normal:

```python
class User:
    role = "developer"
```

Dynamic:

```python
User = type(
    "User",
    (),
    {
        "role": "developer",
    },
)
```

Same conceptual result:

```text
🏛️ Class Object
```

---

# 🧬 24. Metaclass

Metaclass = class whose instances are classes.

```python
class Meta(type):
    pass


class User(metaclass=Meta):
    pass
```

Relationship:

```text
👤 user
   ↓ instance of
🏛️ User
   ↓ instance of
🧬 Meta
```

---

# 🏗️ 25. Metaclass `__new__`

```python
class Meta(type):

    def __new__(
        mcls,
        name,
        bases,
        namespace,
        **kwargs,
    ):
        namespace["created_by"] = "Meta"

        return super().__new__(
            mcls,
            name,
            bases,
            namespace,
            **kwargs,
        )
```

Can transform class namespace before class object creation.

---

# ⚙️ 26. Metaclass `__init__`

```python
class Meta(type):

    def __init__(
        cls,
        name,
        bases,
        namespace,
        **kwargs,
    ):
        super().__init__(
            name,
            bases,
            namespace,
            **kwargs,
        )
```

Runs after class object creation.

---

# 🧰 27. `__prepare__`

```python
class Meta(type):

    @classmethod
    def __prepare__(
        mcls,
        name,
        bases,
        **kwargs,
    ):
        return {}
```

Controls mapping used for class body execution.

Useful for advanced:

```text
📚 Ordered declarations
🔎 Validation
🧪 Class-body inspection
```

---

# 🏗️ 28. `__init_subclass__`

Often simpler than metaclasses:

```python
class PluginBase:

    registry = []

    def __init_subclass__(
        cls,
        **kwargs,
    ):
        super().__init_subclass__(
            **kwargs
        )

        PluginBase.registry.append(
            cls
        )
```

Then:

```python
class PaymentPlugin(
    PluginBase
):
    pass
```

Automatically registers subclass.

---

# 🏷️ 29. `__class_getitem__`

```python
class Box:

    @classmethod
    def __class_getitem__(
        cls,
        item,
    ):
        return (
            f"Box[{item.__name__}]"
        )
```

Usage:

```python
Box[int]
```

Useful in generic/type-oriented APIs.

---

# 🧪 30. `__instancecheck__`

Metaclass can customize:

```python
isinstance(
    obj,
    MyType,
)
```

Example:

```python
class Meta(type):

    def __instancecheck__(
        cls,
        instance,
    ):
        return getattr(
            instance,
            "special",
            False,
        )
```

Advanced feature.

---

# 🧪 31. `__subclasscheck__`

Similarly:

```python
issubclass(
    SomeClass,
    MyType,
)
```

can be customized through a metaclass.

---

# 🧭 32. MRO and Metaprogramming

Inheritance lookup:

```python
class A:
    pass


class B(A):
    pass
```

Inspect:

```python
print(B.__mro__)
```

Metaclasses and multiple inheritance make understanding MRO essential.

---

# 🔗 33. Automatic Class Registration

```python
registry = {}


class PluginBase:

    def __init_subclass__(
        cls,
        **kwargs,
    ):
        super().__init_subclass__(
            **kwargs
        )

        registry[
            cls.__name__
        ] = cls
```

Now:

```python
class SearchPlugin(
    PluginBase
):
    pass
```

Registry:

```text
registry
  ↓
"SearchPlugin"
  ↓
SearchPlugin class
```

---

# 📚 34. Plugin System

```python
registry = {}


def register(name):

    def decorator(cls):
        registry[name] = cls
        return cls

    return decorator
```

Usage:

```python
@register("payment")
class PaymentProcessor:
    ...
```

Later:

```python
processor = registry[
    "payment"
]
```

---

# 🧩 35. Auto-Discovery

Possible architecture:

```text
📂 plugins/
   ├── payment.py
   ├── search.py
   └── analytics.py

      ↓

🔎 Discover modules
      ↓
📥 Import
      ↓
📚 Registration
      ↓
🚀 Runtime registry
```

This is common in plugin frameworks.

---

# 🏭 36. Class Factory

```python
def create_model(name):

    return type(
        name,
        (),
        {
            "kind": "dynamic",
        },
    )
```

Use:

```python
User = create_model(
    "User"
)
```

---

# 🧰 37. Function Factory

```python
def make_multiplier(
    factor,
):

    def multiply(value):
        return value * factor

    return multiply
```

Metaprogramming isn't only classes; runtime function creation/transformations also count.

---

# 🔧 38. Runtime Mutation

Python classes/objects can often be modified dynamically:

```python
class User:
    pass


User.role = "developer"

user = User()

user.name = "Kaushik"
```

This is powerful but can reduce predictability.

Use explicit mutation only when the architecture benefits from it.

---

# 🪞 39. Proxy Objects

Proxy forwards operations to another object.

```python
class Proxy:

    def __init__(self, target):
        self._target = target

    def __getattr__(self, name):
        return getattr(
            self._target,
            name,
        )
```

Useful for:

```text
🪵 Logging
🧭 Lazy loading
🔐 Access policies
📊 Metrics
```

---

# 🧠 40. `__getattr__`

Dynamic fallback API:

```python
class Config:

    def __getattr__(
        self,
        name,
    ):
        return "default"
```

Only triggered after normal lookup fails.

---

# 🔬 41. `__getattribute__`

Intercept almost every attribute access:

```python
class Traced:

    def __getattribute__(
        self,
        name,
    ):
        print(
            f"🔎 {name}"
        )

        return object.__getattribute__(
            self,
            name,
        )
```

Powerful and easy to make recursive.

---

# 📝 42. `__setattr__`

```python
class Tracked:

    def __setattr__(
        self,
        name,
        value,
    ):
        print(
            f"🏷️ {name} = {value}"
        )

        object.__setattr__(
            self,
            name,
            value,
        )
```

---

# 📦 43. `__slots__`

Metaprogramming/object-layout technique:

```python
class Point:

    __slots__ = (
        "x",
        "y",
    )
```

Can:

```text
💾 Reduce per-instance overhead in suitable layouts
🛡️ Restrict dynamic instance attributes
```

---

# 🔌 44. Import Hooks

Python import machinery can be customized using:

```text
importlib.abc
importlib.machinery
meta_path
path_hooks
```

Very advanced.

Use only when the import architecture genuinely requires it.

---

# 🧩 45. `importlib`

Dynamic import:

```python
import importlib

module = importlib.import_module(
    "math"
)

print(module.sqrt(16))
```

Plugin systems can combine:

```text
🔎 discovery
   ↓
📥 importlib
   ↓
📚 registry
```

---

# 🗃️ 46. `sys.modules`

Imported modules live in the interpreter's module cache:

```python
import sys
import math

print(
    sys.modules["math"]
)
```

Advanced systems can inspect or manage modules through this mapping, but mutating it directly is easy to misuse.

---

# 🔄 47. Dynamic Module Generation

A module object can be created programmatically:

```python
import types

module = types.ModuleType(
    "generated_module"
)

module.VALUE = 100

print(
    module.VALUE
)
```

This is useful in controlled runtime tooling/tests, but normal packages should use actual package/module files where possible.

---

# 🌳 48. AST

AST = Abstract Syntax Tree.

```python
import ast

tree = ast.parse(
    "x = 10 + 20"
)

print(
    ast.dump(
        tree,
        indent=2,
    )
)
```

Pipeline:

```text
📝 Source
  ↓
🌳 AST
  ↓
🔬 Inspect / Transform
  ↓
⚙️ Compile
```

---

# 🛠️ 49. AST Transformation

```python
import ast


source = "x = 10 + 20"

tree = ast.parse(source)

for node in ast.walk(tree):
    print(
        type(node).__name__
    )
```

AST transformations can power:

```text
🧪 Linters
🔧 Code generators
📚 Static analysis
🛠️ Source transformations
```

---

# ⚙️ 50. `compile()`

```python
source = "x = 10 + 20"

code_object = compile(
    source,
    "<generated>",
    "exec",
)
```

Then:

```python
namespace = {}

exec(
    code_object,
    namespace,
)

print(namespace["x"])
```

---

# 🚀 51. `exec()`

Executes dynamically generated code:

```python
namespace = {}

exec(
    "result = 10 + 20",
    namespace,
)

print(
    namespace["result"]
)
```

### ⚠️ Huge security rule

Never execute untrusted source with `exec()`.

---

# ⚠️ 52. `eval()`

Expression evaluation:

```python
result = eval(
    "10 + 20"
)

print(result)
```

Powerful but dangerous with untrusted input.

Avoid using it as a shortcut for data parsing.

---

# 🔐 53. Dynamic Code Security

Never treat:

```python
eval(user_input)
exec(user_input)
```

as safe.

Danger:

```text
🌐 Untrusted input
       ↓
⚙️ Code execution
       ↓
🚨 Complete process compromise possible
```

Use:

```text
✅ Data parsers
✅ Allowlisted operations
✅ Safe interpreters when truly needed
✅ Restricted DSLs
```

Even "restricted" `eval` patterns can be difficult to secure correctly.

---

# 🧠 54. `__code__`

Python function has a code object:

```python
def add(a, b):
    return a + b


print(
    add.__code__
)

print(
    add.__code__.co_varnames
)
```

Useful metadata:

```text
co_argcount
co_varnames
co_names
co_consts
```

Exact fields depend on Python version.

---

# 🧩 55. Runtime Function Construction

Advanced:

```python
import types
```

A function object can be constructed using:

```python
types.FunctionType(
    code,
    globals_dict,
)
```

This requires a valid code object and compatible globals/closure semantics.

Very advanced; usually prefer normal function definitions/factories.

---

# 🏗️ 56. Framework Patterns

Metaprogramming is heavily used in frameworks:

```text
🌐 Web frameworks
🗃️ ORMs
✅ Validation libraries
🧪 Test frameworks
📚 Serialization systems
🧩 Dependency injection
```

Common techniques:

```text
decorators
descriptors
class creation hooks
metaclasses
introspection
registries
import discovery
```

---

# 🗃️ 57. ORM-Style Example

Conceptual:

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name


class User:

    id = Field()
    name = Field()
```

Framework can inspect:

```python
User.__dict__
```

and generate:

```text
🗄️ Database schema
🧾 Serialization schema
✅ Validation rules
```

---

# ✅ 58. Validation Metadata

Decorator:

```python
def required(function):

    function.required = True

    return function
```

Then framework:

```python
for name, member in vars(
    User
).items():

    if getattr(
        member,
        "required",
        False,
    ):
        ...
```

Runtime metadata can drive framework behavior.

---

# 🧪 59. Testing Metaprogramming

Good tests verify:

```text
✅ Generated class behavior
✅ Registry contents
✅ Metadata
✅ Descriptor semantics
✅ MRO behavior
✅ Import boundaries
✅ Dynamic dispatch
```

Avoid tests that depend on:

```text
❌ implementation-specific memory addresses
❌ unstable internal ordering without contract
```

---

# 📊 60. Performance

Metaprogramming can add:

```text
🔍 Introspection
🪄 Wrappers
🧬 Dynamic lookup
🏗️ Class-generation work
```

Usually setup-time cost matters more than hot-loop costs, but dynamic attribute hooks can affect frequent access.

Measure:

```python
time.perf_counter()
```

before optimizing.

---

# ⚠️ 61. Common Mistakes

## ❌ Metaclass for everything

Before metaclass, consider:

```text
decorator
class decorator
__init_subclass__
descriptor
composition
factory
registry
```

---

## ❌ Hidden runtime mutation

```python
User.new_method = ...
```

can surprise maintainers.

---

## ❌ Giant magical framework layer

Too much dynamic behavior makes debugging difficult.

---

## ❌ Dynamic code with untrusted input

```python
eval()
exec()
```

can become arbitrary code execution.

---

## ❌ Uncontrolled import hooks

Import system hacks can make applications extremely hard to reason about.

---

## ❌ Ignoring metadata preservation

Decorators without:

```python
functools.wraps
```

can break tooling/introspection.

---

# 🧠 62. Metaprogramming Decision Tree

```text
Need runtime inspection?
        ↓
🔍 introspection / inspect

Need function behavior wrapping?
        ↓
🪄 decorator

Need attribute behavior?
        ↓
🪄 descriptor

Need subclass registration/config?
        ↓
🏗️ __init_subclass__

Need class creation control?
        ↓
🧬 metaclass

Need dynamic class?
        ↓
🏭 type()

Need source transformation?
        ↓
🌳 AST

Need dynamic execution?
        ↓
⚙️ compile/exec
        │
        └── ⚠️ trusted code only
```

---

# 🧪 63. Prediction Practice

### Challenge 1

```python
class Meta(type):

    def __new__(
        mcls,
        name,
        bases,
        namespace,
    ):
        print("A")
        return super().__new__(
            mcls,
            name,
            bases,
            namespace,
        )


class User(metaclass=Meta):
    print("B")
```

What executes first?

---

### Challenge 2

```python
class Base:

    def __init_subclass__(cls):
        print("A")


class Child(Base):
    print("B")
```

Trace class creation order.

---

### Challenge 3

```python
User = type(
    "User",
    (),
    {"role": "developer"},
)

user = User()

print(user.role)
```

What created the class?

---

### Challenge 4

```python
class Descriptor:

    def __set_name__(
        self,
        owner,
        name,
    ):
        print(name)


class User:
    age = Descriptor()
    name = Descriptor()
```

When are the names printed?

---

# 🧪 64. Complete Registry Pattern

```python
registry = {}


class PluginBase:

    def __init_subclass__(
        cls,
        **kwargs,
    ):
        super().__init_subclass__(
            **kwargs
        )

        registry[
            cls.__name__
        ] = cls


class PaymentPlugin(
    PluginBase
):
    def run(self):
        return "💳 payment"


class SearchPlugin(
    PluginBase
):
    def run(self):
        return "🔎 search"


for name, plugin_cls in registry.items():

    instance = plugin_cls()

    print(
        name,
        "→",
        instance.run(),
    )
```

---

# 🧪 65. Complete Descriptor + Metadata Pattern

```python
class Field:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name

        if not hasattr(
            owner,
            "__fields__",
        ):
            owner.__fields__ = []

        owner.__fields__.append(
            name
        )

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
        instance.__dict__[
            self.name
        ] = value


class User:

    name = Field()
    age = Field()


user = User()

user.name = "Kaushik"
user.age = 25

print(
    User.__fields__
)

print(
    user.name,
    user.age,
)
```

This resembles the foundation of ORM/schema-style framework machinery.

---

# 🏗️ 66. Production Metaprogramming Architecture

```text
                         🔬 METAPROGRAMMING
                                  │
             ┌────────────────────┼────────────────────┐
             ▼                    ▼                    ▼
          🔍 Inspect           🪄 Transform          🏗️ Generate
             │                    │                    │
          inspect             decorators             type()
          getattr             descriptors             classes
          vars                wrappers                modules
             │                    │                    │
             └────────────────────┼────────────────────┘
                                  ▼
                             📚 Registry
                                  │
                           ┌──────┴──────┐
                           ▼             ▼
                       🧩 Plugins     🏗️ Framework
                           │             │
                           ▼             ▼
                       Runtime       Generated API
```

---

# 🧠 67. Metaclass Architecture

```text
                  🧬 METACLASS
                       │
             controls class creation
                       │
             ┌─────────┼─────────┐
             ▼         ▼         ▼
         __prepare__  __new__  __init__
             │         │         │
             ▼         ▼         ▼
        class body   create    initialize
        namespace    class       class
                       │
                       ▼
                  🏛️ CLASS OBJECT
                       │
                       ▼
                  👤 INSTANCES
```

---

# 🧠 68. Full Metaprogramming Mental Model

```text
📝 Source Code
     │
     ├── 🌳 AST
     │
     └── ⚙️ Runtime Objects
              │
      ┌───────┼────────┐
      ▼       ▼        ▼
   📦 object 🏛️ class 🧩 function
      │       │        │
      │       │        ├── decorators
      │       │        └── __code__
      │       │
      │       ├── descriptors
      │       ├── __init_subclass__
      │       └── metaclass
      │
      └── introspection
              │
          🔍 inspect
              │
          🪄 transform
              │
          🚀 runtime behavior
```

---

# 🏆 69. Metaprogramming Mastery Standard

Tumhe explain karna chahiye:

```python
class Meta(type):

    def __new__(
        mcls,
        name,
        bases,
        namespace,
        **kwargs,
    ):
        namespace["registered"] = True

        return super().__new__(
            mcls,
            name,
            bases,
            namespace,
            **kwargs,
        )


class User(metaclass=Meta):
    pass
```

Flow:

```text
class User
   ↓
🧬 choose metaclass Meta
   ↓
🧰 __prepare__
   ↓
⚙️ execute class body
   ↓
🧬 Meta.__new__
   ↓
🏛️ User class object
   ↓
⚙️ Meta.__init__
```

And:

```python
user = User()
```

Flow:

```text
User()
  ↓
🧬 metaclass call machinery
  ↓
🏗️ __new__
  ↓
📦 instance
  ↓
⚙️ __init__
```

---

# 🎯 70. Metaprogramming Checklist

```text
☐ Metaprogramming definition
☐ Code about code
☐ Introspection
☐ type()
☐ id()
☐ dir()
☐ vars()
☐ getattr()
☐ setattr()
☐ hasattr()
☐ delattr()
☐ __dict__
☐ __class__
☐ inspect
☐ signatures
☐ Decorators
☐ functools.wraps
☐ Closures
☐ Descriptors
☐ __get__
☐ __set__
☐ __delete__
☐ __set_name__
☐ Dynamic classes
☐ type() class factory
☐ Metaclasses
☐ Metaclass __new__
☐ Metaclass __init__
☐ __prepare__
☐ __init_subclass__
☐ __class_getitem__
☐ __instancecheck__
☐ __subclasscheck__
☐ MRO
☐ Registries
☐ Plugin systems
☐ Auto-discovery
☐ Class factories
☐ Function factories
☐ Runtime mutation
☐ Proxies
☐ __getattr__
☐ __getattribute__
☐ __setattr__
☐ __slots__
☐ Import hooks
☐ importlib
☐ sys.modules
☐ Dynamic modules
☐ AST
☐ AST transformation
☐ compile()
☐ exec()
☐ eval()
☐ Dynamic code security
☐ __code__
☐ FunctionType
☐ Framework patterns
☐ Testing
☐ Performance
☐ Production architecture
☐ Prediction practice
```

---

# 🔥 Golden Rules

```text
1️⃣ 🔬 Metaprogramming = runtime par code/objects/classes ko inspect, transform, generate ya control karna.

2️⃣ 🔍 Introspection usually simplest metaprogramming tool hai.

3️⃣ 🪄 Function behavior wrap karna ho → decorator.

4️⃣ 🪄 Attribute access customize karna ho → descriptor.

5️⃣ 🏗️ Subclass registration/configuration ho → __init_subclass__ often simplest.

6️⃣ 🧬 Actual class-creation control chahiye → metaclass.

7️⃣ 🏭 Dynamic class banana ho → type().

8️⃣ 🧰 Runtime metadata → inspect / vars / getattr.

9️⃣ 🏷️ Decorators mein functools.wraps use karo.

🔟 🔗 Registry/plugin architecture metaprogramming ka strong production use-case hai.

1️⃣1️⃣ 🔌 Dynamic imports → importlib; but keep module discovery controlled.

1️⃣2️⃣ 🌳 AST source-level transformation ke liye powerful hai.

1️⃣3️⃣ ⚙️ compile()/exec()/eval() trusted code ke liye hi treat karo.

1️⃣4️⃣ 🔐 Untrusted code ko eval/exec se run karna arbitrary code execution risk hai.

1️⃣5️⃣ ⚠️ Metaclass first solution nahi hona chahiye.

1️⃣6️⃣ 🧠 Hidden magic debugging aur maintenance expensive bana sakti hai.

1️⃣7️⃣ 📊 Runtime hooks ke performance impact ko measure karo.

1️⃣8️⃣ 🧩 Framework-level metaprogramming ko stable contracts aur tests chahiye.

1️⃣9️⃣ 🏗️ Prefer explicitness when dynamic behavior doesn't provide a clear architectural benefit.

2️⃣0️⃣ 🔥 Best metaprogramming = powerful but unsurprising.
```

---

# 🚀 Next

➡️ **24_🧬_Descriptors**

<div align="center">

### 🐍 Python Language Learning

**Metaprogramming → Descriptors → Type Hints → Dataclasses → Pattern Matching**

🔥 **Metaprogramming samajh aata hai jab runtime objects ko code ki tarah inspect aur transform karna natural lagne lage.**

</div>
