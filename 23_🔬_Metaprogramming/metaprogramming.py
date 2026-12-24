"""
🔬 Python Metaprogramming — Complete Practice
=============================================

Covers:
🧠 Metaprogramming basics
🔍 Introspection
type()
id()
dir()
vars()
getattr()
setattr()
hasattr()
delattr()
__dict__
__class__
inspect
🪄 Decorators
🧠 Closures
🪄 Descriptors
__get__
__set__
__delete__
__set_name__
🏗️ Dynamic classes with type()
🧬 Metaclasses
__prepare__
metaclass __new__
metaclass __init__
__init_subclass__
__class_getitem__
__instancecheck__
__subclasscheck__
🧭 MRO
📚 Registries
🧩 Plugin systems
🏭 Factories
🪞 Proxy objects
🔌 importlib
🗃️ sys.modules
📦 Dynamic modules
🌳 AST inspection
🛠️ AST transformation
⚙️ compile()
🚀 exec()
⚠️ eval()
🔐 Dynamic code security
🧠 __code__
🧩 Runtime FunctionType awareness
🏗️ Framework patterns
🧪 Testing
📊 Performance
⚠️ Common mistakes
🧪 Prediction practice
"""

from __future__ import annotations

import ast
import importlib
import inspect
import sys
import time
import types
from functools import wraps
from pathlib import Path
from typing import Any, Callable


# ============================================================
# 🧠 01 — Metaprogramming
# ============================================================

print("🔬 Python Metaprogramming")
print("=" * 90)

print(
    """
Metaprogramming means code that can:
🔍 inspect runtime objects
🪄 transform behavior
🏗️ generate classes/functions
📚 register components
🧬 control class creation
🌳 inspect/transform source syntax
"""
)


# ============================================================
# 🔍 02 — Basic Introspection
# ============================================================

number = 42
text = "Python"
items = [1, 2, 3]

print("\n🔍 BASIC INTROSPECTION")

for value in (number, text, items):
    print(
        f"📦 {value!r:15} | "
        f"type={type(value).__name__} | "
        f"id={id(value)}"
    )


# ============================================================
# 🔎 03 — dir()
# ============================================================

print("\n🔎 DIR()")

names = [
    name
    for name in dir(items)
    if not name.startswith("_")
]

print(
    f"📋 list public-ish names → "
    f"{names[:15]}"
)


# ============================================================
# 🗃️ 04 — vars()
# ============================================================

class User:
    role = "developer"

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age


user = User(
    "Kaushik",
    25,
)

print("\n🗃️ VARS()")

print(
    f"vars(user) → {vars(user)}"
)

print(
    f"'role' in vars(User) → "
    f"{'role' in vars(User)}"
)


# ============================================================
# 🎯 05 — getattr()
# ============================================================

print("\n🎯 GETATTR()")

attribute_name = "name"

print(
    f"getattr(user, 'name') → "
    f"{getattr(user, attribute_name)}"
)

print(
    f"getattr(user, 'missing', 'Guest') → "
    f"{getattr(user, 'missing', 'Guest')}"
)


# ============================================================
# 📝 06 — setattr()
# ============================================================

print("\n📝 SETATTR()")

setattr(
    user,
    "country",
    "India",
)

print(
    f"user.country → "
    f"{user.country}"
)


# ============================================================
# ✅ 07 — hasattr()
# ============================================================

print("\n✅ HASATTR()")

print(
    f"hasattr(user, 'name') → "
    f"{hasattr(user, 'name')}"
)

print(
    f"hasattr(user, 'missing') → "
    f"{hasattr(user, 'missing')}"
)


# ============================================================
# 🗑️ 08 — delattr()
# ============================================================

print("\n🗑️ DELATTR()")

delattr(
    user,
    "country",
)

print(
    f"hasattr(user, 'country') → "
    f"{hasattr(user, 'country')}"
)


# ============================================================
# 🧬 09 — __class__ / __dict__
# ============================================================

print("\n🧬 __CLASS__ / __DICT__")

print(
    f"user.__class__ → "
    f"{user.__class__}"
)

print(
    f"user.__dict__ → "
    f"{user.__dict__}"
)


# ============================================================
# 🧰 10 — inspect
# ============================================================

def calculate(
    value: int,
    multiplier: int = 2,
) -> int:
    return value * multiplier


print("\n🧰 INSPECT")

print(
    f"signature → "
    f"{inspect.signature(calculate)}"
)

print(
    f"isfunction → "
    f"{inspect.isfunction(calculate)}"
)

print(
    f"members sample → "
    f"{inspect.getmembers(calculate)[:3]}"
)


# ============================================================
# 🏷️ 11 — Signature Parameters
# ============================================================

print("\n🏷️ SIGNATURE PARAMETERS")

signature = inspect.signature(
    calculate
)

for parameter in signature.parameters.values():
    print(
        f"📌 {parameter.name} | "
        f"kind={parameter.kind} | "
        f"default={parameter.default}"
    )


# ============================================================
# 🪄 12 — Decorator as Metaprogramming
# ============================================================

def log_call(
    function: Callable[..., Any],
):
    @wraps(function)
    def wrapper(
        *args,
        **kwargs,
    ):
        print(
            f"📞 {function.__name__}"
        )

        result = function(
            *args,
            **kwargs,
        )

        print(
            f"📤 result → {result}"
        )

        return result

    return wrapper


@log_call
def add(a: int, b: int) -> int:
    return a + b


print("\n🪄 DECORATOR")
print(add(10, 20))

print(
    f"🏷️ preserved name → "
    f"{add.__name__}"
)


# ============================================================
# 🧠 13 — Closure
# ============================================================

def make_validator(limit: int):
    def validate(value: int) -> bool:
        return value <= limit

    return validate


validate_100 = make_validator(100)

print("\n🧠 CLOSURE")

print(
    f"validate_100(80) → "
    f"{validate_100(80)}"
)

print(
    f"validate_100(120) → "
    f"{validate_100(120)}"
)


# ============================================================
# 🪄 14 — Descriptor
# ============================================================

class Field:
    """🏷️ Simple descriptor storing values per instance."""

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name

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

    def __delete__(
        self,
        instance,
    ):
        instance.__dict__.pop(
            self.name,
            None,
        )


class Model:
    name = Field()
    age = Field()


model = Model()

print("\n🪄 DESCRIPTOR")

model.name = "Kaushik"
model.age = 25

print(f"model.name → {model.name}")
print(f"model.age  → {model.age}")

print(
    f"Field name → "
    f"{Model.__dict__['name'].name}"
)

del model.age

print(
    f"model.age after delete → "
    f"{model.age}"
)


# ============================================================
# 🏷️ 15 — Metadata from Descriptor
# ============================================================

class SchemaField:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name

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


class Account:

    account_id = SchemaField()
    balance = SchemaField()


print("\n🏷️ SCHEMA METADATA")

for name, member in vars(Account).items():
    if isinstance(member, SchemaField):
        print(
            f"📦 Field → {name}"
        )


# ============================================================
# 🏗️ 16 — Dynamic Class with type()
# ============================================================

print("\n🏗️ DYNAMIC CLASS")

DynamicUser = type(
    "DynamicUser",
    (),
    {
        "role": "dynamic",
        "greet": lambda self: "👋 Hello",
    },
)

dynamic_user = DynamicUser()

print(
    f"DynamicUser.role → "
    f"{DynamicUser.role}"
)

print(
    f"dynamic_user.greet() → "
    f"{dynamic_user.greet()}"
)


# ============================================================
# 🧬 17 — Metaclass
# ============================================================

class AuditMeta(type):
    """🧬 Metaclass injecting metadata during class creation."""

    def __new__(
        mcls,
        name,
        bases,
        namespace,
        **kwargs,
    ):
        print(
            f"🏗️ AuditMeta.__new__ → {name}"
        )

        namespace["created_by_meta"] = True

        return super().__new__(
            mcls,
            name,
            bases,
            namespace,
            **kwargs,
        )

    def __init__(
        cls,
        name,
        bases,
        namespace,
        **kwargs,
    ):
        print(
            f"⚙️ AuditMeta.__init__ → {name}"
        )

        super().__init__(
            name,
            bases,
            namespace,
            **kwargs,
        )


class AuditedUser(
    metaclass=AuditMeta
):
    pass


print("\n🧬 METACLASS")

print(
    f"AuditedUser.created_by_meta → "
    f"{AuditedUser.created_by_meta}"
)

print(
    f"type(AuditedUser) → "
    f"{type(AuditedUser).__name__}"
)


# ============================================================
# 🧰 18 — __prepare__
# ============================================================

class PrepareMeta(type):

    @classmethod
    def __prepare__(
        mcls,
        name,
        bases,
        **kwargs,
    ):
        print(
            f"🧰 PrepareMeta.__prepare__ → {name}"
        )

        return {}


class PreparedClass(
    metaclass=PrepareMeta
):
    value = 10


print("\n🧰 __PREPARE__")

print(
    f"PreparedClass.value → "
    f"{PreparedClass.value}"
)


# ============================================================
# 🏗️ 19 — __init_subclass__
# ============================================================

class PluginBase:

    registry: dict[str, type] = {}

    def __init_subclass__(
        cls,
        plugin_name: str | None = None,
        **kwargs,
    ):
        super().__init_subclass__(
            **kwargs
        )

        key = (
            plugin_name
            or cls.__name__.lower()
        )

        PluginBase.registry[
            key
        ] = cls


class PaymentPlugin(
    PluginBase,
    plugin_name="payment",
):
    def run(self):
        return "💳 Payment"


class SearchPlugin(
    PluginBase,
    plugin_name="search",
):
    def run(self):
        return "🔎 Search"


print("\n🏗️ __INIT_SUBCLASS__")

for key, plugin_cls in PluginBase.registry.items():
    print(
        f"🔑 {key} → "
        f"{plugin_cls.__name__}"
    )


# ============================================================
# 🏷️ 20 — __class_getitem__
# ============================================================

class Box:

    @classmethod
    def __class_getitem__(
        cls,
        item,
    ):
        return (
            f"{cls.__name__}"
            f"[{getattr(item, '__name__', item)}]"
        )


print("\n🏷️ __CLASS_GETITEM__")

print(
    f"Box[int] → "
    f"{Box[int]}"
)


# ============================================================
# 🧪 21 — __instancecheck__ / __subclasscheck__
# ============================================================

class SpecialMeta(type):

    def __instancecheck__(
        cls,
        instance,
    ):
        return getattr(
            instance,
            "special",
            False,
        )

    def __subclasscheck__(
        cls,
        subclass,
    ):
        return getattr(
            subclass,
            "special_class",
            False,
        )


class Special(
    metaclass=SpecialMeta
):
    pass


class SpecialObject:
    special = True


class SpecialChild:
    special_class = True


print("\n🧪 CUSTOM TYPE CHECKS")

print(
    f"isinstance(SpecialObject(), Special) → "
    f"{isinstance(SpecialObject(), Special)}"
)

print(
    f"issubclass(SpecialChild, Special) → "
    f"{issubclass(SpecialChild, Special)}"
)


# ============================================================
# 🧭 22 — MRO
# ============================================================

class A:
    def source(self):
        return "A"


class B(A):
    def source(self):
        return "B"


class C(B):
    pass


print("\n🧭 MRO")

print(
    f"C.__mro__ → "
    f"{C.__mro__}"
)

print(
    f"C().source() → "
    f"{C().source()}"
)


# ============================================================
# 📚 23 — Registry Pattern
# ============================================================

registry: dict[str, type] = {}


def register(name: str):
    def decorator(cls: type):
        registry[name] = cls
        return cls

    return decorator


@register("email")
class EmailNotifier:

    def send(self, message: str):
        return f"📧 {message}"


@register("sms")
class SMSNotifier:

    def send(self, message: str):
        return f"📱 {message}"


print("\n📚 REGISTRY")

for name, cls in registry.items():
    print(
        f"🔑 {name} → "
        f"{cls().__class__.__name__}"
    )

print(
    registry["email"]().send(
        "Hello"
    )
)


# ============================================================
# 🧩 24 — Plugin Factory
# ============================================================

def create_plugin(
    name: str,
    message: str,
):
    def run(self):
        return message

    return type(
        name,
        (),
        {
            "run": run,
        },
    )


GeneratedPlugin = create_plugin(
    "GeneratedPlugin",
    "🚀 Generated plugin running",
)

generated_plugin = GeneratedPlugin()

print("\n🧩 CLASS FACTORY")

print(
    generated_plugin.run()
)


# ============================================================
# 🪞 25 — Proxy
# ============================================================

class Proxy:

    def __init__(self, target):
        object.__setattr__(
            self,
            "_target",
            target,
        )

    def __getattr__(
        self,
        name,
    ):
        print(
            f"🪞 Proxy forwarding → {name}"
        )

        return getattr(
            self._target,
            name,
        )


proxied_user = Proxy(
    User("Kaushik", 25)
)

print("\n🪞 PROXY")

print(
    proxied_user.name
)

print(
    proxied_user.age
)


# ============================================================
# 🔬 26 — __getattribute__ Interception
# ============================================================

class Traced:

    def __init__(self):
        self.value = 42

    def __getattribute__(
        self,
        name,
    ):
        print(
            f"🔬 Access → {name}"
        )

        return object.__getattribute__(
            self,
            name,
        )


traced = Traced()

print("\n🔬 __GETATTRIBUTE__")

print(
    traced.value
)


# ============================================================
# 📝 27 — __setattr__ Interception
# ============================================================

class Audited:

    def __setattr__(
        self,
        name,
        value,
    ):
        print(
            f"📝 Set {name} = {value!r}"
        )

        object.__setattr__(
            self,
            name,
            value,
        )


audited = Audited()

print("\n📝 __SETATTR__")

audited.name = "Kaushik"
audited.active = True


# ============================================================
# 🧷 28 — Dynamic Import
# ============================================================

print("\n🧷 DYNAMIC IMPORT")

module_name = "statistics"

statistics = importlib.import_module(
    module_name
)

print(
    f"📦 module → "
    f"{statistics.__name__}"
)

print(
    f"📊 mean → "
    f"{statistics.mean([10, 20, 30])}"
)


# ============================================================
# 🗃️ 29 — sys.modules
# ============================================================

print("\n🗃️ SYS.MODULES")

print(
    f"statistics cached → "
    f"{'statistics' in sys.modules}"
)

print(
    f"math cached → "
    f"{'math' in sys.modules}"
)


# ============================================================
# 📦 30 — Dynamic Module
# ============================================================

print("\n📦 DYNAMIC MODULE")

generated_module = types.ModuleType(
    "generated_runtime_module"
)

generated_module.VALUE = 100


def generated_function():
    return "✅ Generated module function"


generated_module.generated_function = (
    generated_function
)

sys.modules[
    "generated_runtime_module"
] = generated_module

import generated_runtime_module

print(
    f"VALUE → "
    f"{generated_runtime_module.VALUE}"
)

print(
    generated_runtime_module.generated_function()
)


# ============================================================
# 🌳 31 — AST Parsing
# ============================================================

print("\n🌳 AST")

source_code = """
x = 10 + 20

def greet(name):
    return "Hello " + name
"""

tree = ast.parse(
    source_code
)

print(
    ast.dump(
        tree,
        indent=2,
    )
)


# ============================================================
# 🔎 32 — AST Walk
# ============================================================

print("\n🔎 AST WALK")

node_types = []

for node in ast.walk(tree):
    node_types.append(
        type(node).__name__
    )

print(
    f"Node types → "
    f"{node_types[:20]}"
)


# ============================================================
# 🛠️ 33 — AST Transformation
# ============================================================

class RenameVariable(
    ast.NodeTransformer
):

    def visit_Name(self, node):
        if node.id == "x":
            node.id = "result"

        return self.generic_visit(node)


transformed_tree = RenameVariable().visit(
    tree
)

ast.fix_missing_locations(
    transformed_tree
)

print("\n🛠️ AST TRANSFORMATION")

print(
    ast.unparse(
        transformed_tree
    )
)


# ============================================================
# ⚙️ 34 — compile()
# ============================================================

print("\n⚙️ COMPILE")

compiled = compile(
    "result = 10 + 20",
    "<generated>",
    "exec",
)

namespace: dict[str, Any] = {}

exec(
    compiled,
    namespace,
)

print(
    f"📦 result → "
    f"{namespace['result']}"
)


# ============================================================
# 🚀 35 — exec()
# ============================================================

print("\n🚀 EXEC")

dynamic_namespace: dict[str, Any] = {}

exec(
    """
name = "Kaushik"
value = 42

def greet():
    return f"👋 Hello {name}"
""",
    dynamic_namespace,
)

print(
    f"name → "
    f"{dynamic_namespace['name']}"
)

print(
    dynamic_namespace["greet"]()
)


# ============================================================
# ⚠️ 36 — eval()
# ============================================================

print("\n⚠️ EVAL")

expression = "10 * 20"

evaluated = eval(
    expression
)

print(
    f"eval({expression!r}) → "
    f"{evaluated}"
)

print(
    "🔐 Never evaluate untrusted input with eval()."
)


# ============================================================
# 🔐 37 — Dynamic Code Security
# ============================================================

print("\n🔐 DYNAMIC CODE SECURITY")

print(
    """
❌ eval(user_input)
❌ exec(user_input)
❌ blindly import(user_input)

These can become arbitrary-code-execution risks.

✅ Prefer:
• JSON/data parsers
• allowlists
• explicit registries
• validated DSLs
• trusted generated code only
"""
)


# ============================================================
# 🧠 38 — Function __code__
# ============================================================

print("\n🧠 FUNCTION __CODE__")

print(
    f"calculate.__code__ → "
    f"{calculate.__code__}"
)

print(
    f"co_varnames → "
    f"{calculate.__code__.co_varnames}"
)

print(
    f"co_names → "
    f"{calculate.__code__.co_names}"
)


# ============================================================
# 🧩 39 — FunctionType Awareness
# ============================================================

print("\n🧩 FUNCTIONTYPE")

print(
    "types.FunctionType exists → "
    f"{hasattr(types, 'FunctionType')}"
)

print(
    "⚠️ Constructing functions manually requires "
    "compatible code/globals/closure semantics; "
    "normal function factories are usually simpler."
)


# ============================================================
# 🏷️ 40 — Runtime Metadata Decorator
# ============================================================

def endpoint(
    method: str,
    path: str,
):
    def decorator(function):
        function.endpoint = {
            "method": method,
            "path": path,
        }

        return function

    return decorator


@endpoint(
    "GET",
    "/users",
)
def get_users():
    return [
        "Kaushik",
        "Alex",
    ]


print("\n🏷️ RUNTIME METADATA")

print(
    f"get_users.endpoint → "
    f"{get_users.endpoint}"
)


# ============================================================
# 🌐 41 — Framework-Style Route Discovery
# ============================================================

def discover_routes(
    namespace: dict[str, Any],
):
    routes = []

    for name, value in namespace.items():

        metadata = getattr(
            value,
            "endpoint",
            None,
        )

        if metadata is not None:
            routes.append(
                {
                    "name": name,
                    **metadata,
                }
            )

    return routes


print("\n🌐 ROUTE DISCOVERY")

print(
    discover_routes(
        globals()
    )
)


# ============================================================
# 🏗️ 42 — Framework-Style Schema Metadata
# ============================================================

class RequiredField:

    def __set_name__(
        self,
        owner,
        name,
    ):
        self.name = name

        fields = owner.__dict__.get(
            "__required_fields__"
        )

        if fields is None:
            fields = []
            setattr(
                owner,
                "__required_fields__",
                fields,
            )

        fields.append(name)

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


class APIRequest:

    username = RequiredField()
    email = RequiredField()


print("\n🏗️ FRAMEWORK-STYLE METADATA")

print(
    f"APIRequest.__required_fields__ → "
    f"{APIRequest.__required_fields__}"
)


# ============================================================
# 📊 43 — Performance Awareness
# ============================================================

print("\n📊 PERFORMANCE")

@log_call
def tiny():
    return 42


start = time.perf_counter()

for _ in range(5_000):
    # Avoid excessive logging; measure a simple decorated wrapper
    # with a dedicated no-op decorator below instead.
    pass


def noop_decorator(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


@noop_decorator
def fast_function(value):
    return value + 1


start = time.perf_counter()

for number in range(50_000):
    fast_function(number)

elapsed = (
    time.perf_counter()
    - start
)

print(
    f"⏱️ 50,000 wrapped calls → "
    f"{elapsed:.6f}s"
)

print(
    "🧠 Dynamic hooks/wrappers can add runtime overhead; measure hot paths."
)


# ============================================================
# 🧪 44 — Metaprogramming Prediction
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

print(
    """
Challenge 1:
class Meta(type):
    def __new__(...):
        print("A")
        return super().__new__(...)

class User(metaclass=Meta):
    print("B")

Question:
What runs first?

Challenge 2:
@A
@B
def test():
    pass

Equivalent:
test = A(B(test))

Challenge 3:
User = type(
    "User",
    (),
    {"role": "developer"},
)

Question:
Which object created the class?

Challenge 4:
class Field:
    def __set_name__(self, owner, name):
        print(name)

class User:
    age = Field()
    name = Field()

Question:
When are the names printed?
"""
)


# ============================================================
# ⚠️ 45 — Common Mistakes
# ============================================================

print("\n⚠️ COMMON MISTAKES")

print("1️⃣ ❌ Use metaclass for every problem.")
print("2️⃣ ❌ Hide too much behavior in magic hooks.")
print("3️⃣ ❌ Execute untrusted eval/exec input.")
print("4️⃣ ❌ Blindly import arbitrary user-controlled modules.")
print("5️⃣ ❌ Forget functools.wraps in transparent decorators.")
print("6️⃣ ❌ Create descriptor recursion accidentally.")
print("7️⃣ ❌ Mutate classes globally without a clear lifecycle.")
print("8️⃣ ❌ Build giant dynamic frameworks when explicit code is simpler.")
print("9️⃣ ❌ Assume __dict__ exists on every object.")
print("🔟 ❌ Ignore runtime cost of hot attribute hooks.")


# ============================================================
# 🧠 46 — Metaprogramming Decision Tree
# ============================================================

print("\n🧠 DECISION TREE")

print(
    """
Need runtime inspection?
→ 🔍 inspect / vars / getattr

Need function wrapping?
→ 🪄 decorator

Need attribute protocol?
→ 🪄 descriptor

Need subclass registration?
→ 🏗️ __init_subclass__

Need class creation control?
→ 🧬 metaclass

Need dynamic class?
→ 🏭 type()

Need source transformation?
→ 🌳 AST

Need dynamic trusted code?
→ ⚙️ compile / exec

Need dynamic module?
→ 🧷 importlib / types.ModuleType

Need dynamic plugin?
→ 📚 registry + controlled discovery
"""
)


# ============================================================
# 🧠 47 — Full Architecture
# ============================================================

print("\n" + "=" * 90)
print("🧠 METAPROGRAMMING MASTER ARCHITECTURE")
print("=" * 90)

print(
    """
📝 Source
   │
   ├── 🌳 AST
   │     └── transform/analyze
   │
   └── ⚙️ Runtime
          │
      ┌───┼───────────┐
      ▼   ▼           ▼
    📦 obj 🏛️ class 🧩 function
      │   │           │
      │   ├── metaclass
      │   ├── descriptor
      │   └── __init_subclass__
      │
      ├── 🔍 introspection
      ├── 🪞 proxy
      └── 🏷️ metadata
             │
             ▼
         📚 Registry
             │
          🧩 Plugins
             │
             ▼
         🚀 Runtime System
"""
)


# ============================================================
# 🎯 48 — Checklist
# ============================================================

checklist = [
    "🧠 Metaprogramming",
    "🔍 Introspection",
    "type()",
    "id()",
    "dir()",
    "vars()",
    "getattr()",
    "setattr()",
    "hasattr()",
    "delattr()",
    "__dict__",
    "__class__",
    "inspect",
    "signatures",
    "🪄 Decorators",
    "functools.wraps",
    "🧠 Closures",
    "🪄 Descriptors",
    "__get__",
    "__set__",
    "__delete__",
    "__set_name__",
    "🏗️ type() dynamic classes",
    "🧬 Metaclasses",
    "__prepare__",
    "Metaclass __new__",
    "Metaclass __init__",
    "__init_subclass__",
    "__class_getitem__",
    "__instancecheck__",
    "__subclasscheck__",
    "🧭 MRO",
    "📚 Registries",
    "🧩 Plugin systems",
    "🏭 Class factories",
    "🪞 Proxies",
    "🧷 importlib",
    "🗃️ sys.modules",
    "📦 Dynamic modules",
    "🌳 AST",
    "🛠️ AST transformation",
    "compile()",
    "exec()",
    "eval() awareness",
    "🔐 Dynamic-code security",
    "__code__",
    "FunctionType awareness",
    "Framework patterns",
    "Testing",
    "Performance",
    "Common mistakes",
    "Prediction practice",
]

print("\n🎯 METAPROGRAMMING CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 90)
print("🚀 Python Metaprogramming practice completed successfully!")
print("=" * 90)
