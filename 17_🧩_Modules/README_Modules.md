# 🧩 Python Modules

> 🎯 **Goal:** Python modules aur packages ko deeply understand karna — `import`, module namespace, `__name__`, `__main__`, `sys.path`, packages, relative/absolute imports, import caching, `importlib`, circular imports, `__all__`, virtual environments, `pyproject.toml` aur production package architecture.

---

# 🗺️ Modules Learning Map

| # | 🧩 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Module | `.py` file as module |
| 02 | 📦 Package | Related modules organization |
| 03 | `import` | Module loading |
| 04 | `from ... import` | Specific names |
| 05 | 🏷️ Aliases | `as` |
| 06 | 🧠 Module Namespace | Names inside module |
| 07 | `dir()` | Inspection |
| 08 | `__name__` | Module identity |
| 09 | `__main__` | Direct execution |
| 10 | `if __name__ == "__main__"` | Entry-point guard |
| 11 | `__file__` | Module path |
| 12 | `sys.path` | Import search path |
| 13 | 🔎 Import Search | Resolution flow |
| 14 | 📦 Package Structure | Project organization |
| 15 | `__init__.py` | Package initialization |
| 16 | 📁 Subpackages | Nested package tree |
| 17 | `from .` | Relative import |
| 18 | `from ..` | Parent relative import |
| 19 | 🌍 Absolute Imports | Project-wide imports |
| 20 | 🧩 Namespace Packages | Split package trees |
| 21 | `sys.modules` | Import cache |
| 22 | 🔄 Repeated Imports | Cached module reuse |
| 23 | `importlib` | Dynamic import APIs |
| 24 | `reload()` | Module reload |
| 25 | ⚙️ Import Execution | Top-level code |
| 26 | ⚠️ Import Side Effects | Hidden runtime work |
| 27 | 🔗 Circular Imports | Dependency cycles |
| 28 | 🛠️ Cycle Fixes | Better dependency design |
| 29 | `__all__` | Public exports |
| 30 | 🧰 Standard Library | Built-in modules |
| 31 | 📦 Third-Party Packages | External dependencies |
| 32 | 🐍 Virtual Environments | Dependency isolation |
| 33 | 📜 `pyproject.toml` | Project metadata |
| 34 | 🚀 Entry Points | CLI/app startup |
| 35 | 🧪 Import-Safe Modules | Safe reusable code |
| 36 | 🔒 Import Security | Trust + code execution |
| 37 | 🏗️ Dependency Graph | Architecture |
| 38 | ⚠️ Common Mistakes | Import bugs |
| 39 | 🧪 Prediction | Import tracing |
| 40 | 🏆 Mastery | Complete mental model |

---

# 🧠 01. Module Kya Hai?

A `.py` file can be imported as a Python **module**.

```text
📄 math_utils.py
      ↓
🧩 Module
      ↓
📦 Reusable namespace
```

Example:

```python
# math_utils.py

def add(a, b):
    return a + b
```

```python
# app.py

import math_utils

print(math_utils.add(10, 20))
```

---

# 📦 02. Package Kya Hai?

Package related modules ko directory hierarchy mein organize karta hai.

```text
myapp/
├── __init__.py
├── users.py
├── payments.py
└── utils.py
```

Modern namespace packages mein `__init__.py` mandatory nahi hota.

---

# `import` 03. Basic Import

```python
import math

print(math.sqrt(16))
```

Mental model:

```text
import math
   ↓
🔎 Resolve
   ↓
⚙️ Load/execute if needed
   ↓
🗃️ Cache
   ↓
📦 Bind module name
```

---

# `from ... import` 04. Specific Import

```python
from math import sqrt

print(sqrt(16))
```

Now `sqrt` current namespace mein available hai.

---

# 🏷️ 05. Aliases

```python
import numpy as np
from datetime import datetime as dt
```

Alias readability/convention ke liye useful hai.

---

# 🧠 06. Module Namespace

```python
# settings.py

PORT = 8000


def get_port():
    return PORT
```

Import:

```python
import settings

print(settings.PORT)
print(settings.get_port())
```

Mental model:

```text
📦 settings
 ├── PORT
 └── get_port
```

---

# 🔍 07. `dir()`

```python
import math

print(dir(math))
```

Useful for exploration/debugging.

---

# 🧠 08. `__name__`

```python
import math

print(math.__name__)
```

For imported modules, `__name__` generally corresponds to the module's import name.

---

# 🚀 09. `__main__`

Directly run:

```bash
python app.py
```

Then inside `app.py`:

```python
print(__name__)
```

usually:

```text
__main__
```

---

# 🧩 10. `if __name__ == "__main__"`

Best common entry pattern:

```python
def main():
    print("🚀 Application started")


if __name__ == "__main__":
    main()
```

Direct run:

```text
__name__ == "__main__"
→ ✅ main()
```

Import:

```python
import app
```

```text
__name__ == "app"
→ ❌ main block skipped
```

---

# 📍 11. `__file__`

File-backed module ka location:

```python
from pathlib import Path

module_path = Path(__file__).resolve()

print(module_path)
```

Useful for locating resources relative to module code.

---

# 🧭 12. `sys.path`

```python
import sys

for path in sys.path:
    print(path)
```

Mental model:

```text
import package
      ↓
🧭 Search import locations
      ↓
📦 Find module/package
```

---

# 🔎 13. Import Search

High-level:

```text
import myapp.users.service
          ↓
🔎 Find module spec
          ↓
🧭 Search import machinery/path
          ↓
📦 Locate package/module
          ↓
⚙️ Load/execute when needed
          ↓
🗃️ sys.modules
```

Behind this is Python's import machinery implemented through `importlib`, finders and loaders.

---

# 📦 14. Production Package Structure

```text
myapp/
├── pyproject.toml
├── src/
│   └── myapp/
│       ├── __init__.py
│       ├── main.py
│       ├── users/
│       │   ├── __init__.py
│       │   ├── service.py
│       │   └── repository.py
│       └── payments/
│           ├── __init__.py
│           ├── service.py
│           └── gateway.py
└── tests/
```

Import:

```python
from myapp.users.service import UserService
```

---

# 🧩 15. `__init__.py`

Example:

```python
# myapp/users/__init__.py

from .service import UserService

__all__ = ["UserService"]
```

Then:

```python
from myapp.users import UserService
```

Use it for package initialization or deliberate re-exports.

---

# 📁 16. Subpackages

```text
myapp/
├── users/
│   ├── __init__.py
│   ├── service.py
│   └── repository.py
└── payments/
    ├── __init__.py
    ├── service.py
    └── gateway.py
```

---

# `from .` 17. Relative Imports

Inside `users/service.py`:

```python
from .repository import UserRepository
```

`.` = current package.

---

# `from ..` 18. Parent Relative Import

```python
from ..config import settings
```

`..` = parent package.

---

# 🌍 19. Absolute Imports

```python
from myapp.config import settings
from myapp.users.repository import UserRepository
```

Large projects mein explicit dependency path often easier to understand hota hai.

---

# 🧩 20. Namespace Packages

Namespace package multiple locations/distributions se namespace contribute kar sakta hai.

Conceptually:

```text
📁 location-A/company/users/
📁 location-B/company/payments/
```

Dono:

```text
company/
```

namespace ka part ho sakte hain.

---

# 🗃️ 21. `sys.modules`

Imported modules cache mein available hote hain:

```python
import sys
import math

print(sys.modules["math"])
```

Mental model:

```text
sys.modules
   ↓
"math" → 📦 module object
```

---

# 🔄 22. Repeated Imports

```python
import math
import math
```

Normally module source ek interpreter/module-cache lifetime mein repeatedly execute nahi hota; later imports cached module reuse karte hain.

```text
1st import → ⚙️ load/execute + cache
2nd import → 🗃️ reuse
```

---

# 🧩 23. `importlib`

Dynamic import:

```python
import importlib

module = importlib.import_module("math")

print(module.sqrt(16))
```

Useful for plugins and controlled dynamic components.

---

# 🔄 24. `importlib.reload()`

```python
import importlib
import config

importlib.reload(config)
```

Caution:

```text
⚠️ Existing references can still point to older objects.
⚠️ Module state may not behave like a clean process restart.
```

---

# ⚙️ 25. Import Executes Top-Level Code

```python
# config.py

print("⚙️ Loading config")

PORT = 8000
```

```python
import config
```

Import can execute:

```text
print(...)
PORT binding
```

before returning the module.

---

# ⚠️ 26. Import Side Effects

Avoid modules that unexpectedly do:

```text
❌ Database connection
❌ Network request
❌ Email
❌ Server startup
❌ Heavy computation
```

Prefer:

```python
def start():
    ...


if __name__ == "__main__":
    start()
```

Keep imported modules lightweight and predictable.

---

# 🔗 27. Circular Imports

Problem:

```text
a.py ───► b.py
 ▲         │
 └─────────┘
```

Meaning:

```text
a imports b
b imports a
```

Partially initialized modules can cause confusing import failures.

---

# 🛠️ 28. Fix Circular Imports

Prefer:

```text
A ──┐
    ▼
 common
    ▲
B ──┘
```

Strategies:

```text
✅ Extract shared dependency
✅ Improve layer direction
✅ Reduce mutual coupling
⚠️ Local import only when intentionally justified
```

---

# 🏷️ 29. `__all__`

```python
__all__ = [
    "User",
    "create_user",
]
```

Can define intended exports for wildcard imports and document the module's public surface.

Avoid wildcard imports in most application code.

---

# 🧰 30. Standard Library

Examples:

```python
import pathlib
import json
import csv
import math
import sys
import os
import logging
import tempfile
import itertools
import functools
import collections
```

Think:

```text
🐍 Python
  ↓
🧰 Standard Library
  ↓
📦 Reusable modules
```

---

# 📦 31. Third-Party Packages

Example:

```python
import requests
```

Architecture:

```text
🐍 Standard Library
      +
📦 Third-Party Dependencies
      +
🧩 Your Modules
```

---

# 🐍 32. Virtual Environments

Create:

```bash
python -m venv .venv
```

Benefits:

```text
✅ Dependency isolation
✅ Project-specific environments
✅ Fewer version conflicts
```

Mental model:

```text
Machine Python
   ├── Project A → .venv A
   └── Project B → .venv B
```

---

# 📜 33. `pyproject.toml`

Modern project metadata/configuration:

```toml
[project]
name = "myapp"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
    "requests",
]
```

Build backend/tool configuration can also live here.

---

# 🚀 34. Entry Points

Application:

```python
def main():
    print("🚀 Start")


if __name__ == "__main__":
    main()
```

Packaged CLI entry points can map a command to a Python callable through project metadata.

Concept:

```text
⌨️ Command
   ↓
🚀 Entry Point
   ↓
main()
```

---

# 🧪 35. Import-Safe Module

```python
# calculator.py

def add(a, b):
    return a + b


if __name__ == "__main__":
    print(add(10, 20))
```

Import:

```python
from calculator import add
```

Only the definition is imported; the demo block doesn't run.

---

# 🔒 36. Import Security

Importing Python code means executing Python code.

Therefore:

```text
⚠️ Untrusted module = untrusted code execution risk
```

Be careful with:

```text
📦 Dependencies
🧩 Dynamic imports
🔌 Plugins
🌐 Untrusted package sources
```

Don't dynamically import arbitrary user-controlled module names without a strict allowlist/validation strategy.

---

# 🏗️ 37. Dependency Graph

Healthy:

```text
🚀 main
  ↓
🧩 services
  ↓
🗃️ repositories / gateways
  ↓
🛠️ common
```

Avoid:

```text
A ↔ B ↔ C ↔ A
```

Aim for:

```text
✅ Directed dependency flow
✅ Low coupling
✅ Clear public APIs
❌ Unnecessary cycles
```

---

# 🧠 38. Module API Design

A module should make clear:

```text
📥 Inputs
⚙️ Behavior
📤 Public API
🔒 Internal helpers
```

Convention:

```python
def create_user(...):
    ...


def _normalize_name(...):
    ...
```

Leading `_` is a convention for non-public names, not a strict access modifier.

---

# 📌 39. Module Constants

Common convention:

```python
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30
API_VERSION = "v1"
```

Uppercase communicates intended constants but doesn't make them immutable.

---

# ⚠️ 40. Common Mistakes

## ❌ Module name collision

Don't casually name your file:

```text
json.py
logging.py
random.py
typing.py
email.py
```

because it may shadow an intended standard-library module depending on import resolution.

## ❌ Wildcard imports

```python
from module import *
```

Can pollute the namespace.

## ❌ Circular imports

```text
A ↔ B
```

Refactor dependency direction.

## ❌ Heavy import-time work

```python
import service
```

shouldn't unexpectedly start a server or perform network/database operations.

## ❌ `sys.path` hacks everywhere

Avoid using:

```python
sys.path.append(...)
```

as a normal project architecture strategy. Prefer proper packaging.

---

# 🧪 41. Prediction Practice

### Challenge 1

```python
# module_a.py

print("A")
value = 10
```

Then:

```python
import module_a
import module_a
```

How many times does `"A"` normally print in one interpreter/module-cache lifetime?

### Challenge 2

```python
# calculator.py

def add(a, b):
    return a + b


if __name__ == "__main__":
    print(add(10, 20))
```

What happens when:

```python
import calculator
```

?

### Challenge 3

```python
import math

print(math.sqrt(16))
```

Why is `sqrt` accessed through `math`?

### Challenge 4

```python
from math import sqrt

print(sqrt(16))
```

What new name is available in the current namespace?

### Challenge 5

```python
import sys

print("json" in sys.modules)

import json

print("json" in sys.modules)
```

Predict the outputs.

---

# 🧪 42. Complete Module Practice

Create:

```text
module_demo/
├── main.py
├── math_utils.py
└── users/
    ├── __init__.py
    └── service.py
```

### `math_utils.py`

```python
PI = 3.14159


def add(a, b):
    return a + b


def area_of_circle(radius):
    return PI * radius ** 2


if __name__ == "__main__":
    print("🚀 math_utils executed directly")
```

### `users/service.py`

```python
class UserService:

    def create(self, name):
        return {
            "name": name,
        }
```

### `users/__init__.py`

```python
from .service import UserService

__all__ = ["UserService"]
```

### `main.py`

```python
from math_utils import add, area_of_circle
from users import UserService


def main():
    print(add(10, 20))
    print(area_of_circle(5))

    service = UserService()

    print(
        service.create("Kaushik")
    )


if __name__ == "__main__":
    main()
```

---

# 🧩 43. Module System Architecture

```text
                   🧩 PYTHON MODULE SYSTEM
                            │
          ┌─────────────────┼─────────────────┐
          ▼                 ▼                 ▼
       📄 Module          📦 Package       🌍 External
          │                 │                 │
       .py file        package tree      third-party
          │                 │
          ▼                 ▼
      🗃️ Namespace     __init__.py /
                         namespace pkg
          │
          ▼
      🔎 Import Machinery
          │
      ┌───┼────┐
      ▼   ▼    ▼
   finder loader spec
          │
          ▼
     🗃️ sys.modules
          │
          ▼
       📦 Module
```

---

# 🔎 44. Import Mental Model

```text
import package.module
        ↓
🔎 Resolve
        ↓
🧭 Search
        ↓
📦 Find spec
        ↓
⚙️ Execute/load if not cached
        ↓
🗃️ Cache in sys.modules
        ↓
🔗 Bind/import reference
```

---

# 🏆 45. Mastery Standard

Tumhe ye instantly explain karna chahiye:

```python
# calculator.py

def add(a, b):
    return a + b


if __name__ == "__main__":
    print(add(10, 20))
```

Direct:

```bash
python calculator.py
```

```text
__name__ = "__main__"
→ ✅ main block runs
```

Import:

```python
import calculator
```

```text
__name__ = "calculator"
→ ❌ main block skipped
```

Repeated import:

```text
1️⃣ Load/execute/cache
2️⃣ Reuse cached module
```

---

# 🎯 46. Modules Checklist

```text
☐ Module
☐ Package
☐ import
☐ from ... import
☐ Aliases
☐ Module namespace
☐ dir()
☐ __name__
☐ __main__
☐ __name__ == "__main__"
☐ __file__
☐ sys.path
☐ Import search
☐ Package structure
☐ __init__.py
☐ Subpackages
☐ Relative imports
☐ Absolute imports
☐ Namespace packages
☐ sys.modules
☐ Import caching
☐ importlib
☐ reload()
☐ Import-time execution
☐ Side effects
☐ Circular imports
☐ Cycle resolution
☐ __all__
☐ Standard library
☐ Third-party packages
☐ Virtual environments
☐ pyproject.toml
☐ Entry points
☐ Import-safe modules
☐ Import security
☐ Dependency graph
☐ Module API design
☐ Module constants
☐ Testing/import safety
☐ Prediction practice
☐ Production architecture
```

---

# 🔥 Golden Rules

```text
1️⃣ 🧩 Module = importable Python code unit.

2️⃣ 📦 Package = modules ko organize karne wali package structure.

3️⃣ `import x` → x namespace ke through access.

4️⃣ `from x import y` → y current namespace mein bind hota hai.

5️⃣ `__name__ == "__main__"` → direct execution guard.

6️⃣ 🧭 `sys.path` → import search locations.

7️⃣ 🗃️ `sys.modules` → imported module cache.

8️⃣ ⚙️ Import top-level module code execute kar sakta hai.

9️⃣ ⚠️ Heavy import-time side effects avoid karo.

🔟 🔗 Circular dependencies reduce/refactor karo.

1️⃣1️⃣ 🌍 Absolute imports large projects mein clarity improve kar sakte hain.

1️⃣2️⃣ `.` / `..` → relative imports.

1️⃣3️⃣ 🧩 `__init__.py` package initialization/re-export ke liye useful hai, but namespace packages mein mandatory nahi.

1️⃣4️⃣ 🏷️ `__all__` intended public exports define/document kar sakta hai.

1️⃣5️⃣ 🔄 `reload()` clean process restart ka replacement nahi hai.

1️⃣6️⃣ 🔒 Import is code execution; dependencies and dynamic imports ko trust boundary ki tarah treat karo.

1️⃣7️⃣ 🐍 Virtual environments dependencies isolate karte hain.

1️⃣8️⃣ 📜 `pyproject.toml` modern Python project metadata/configuration ka central location ho sakta hai.

1️⃣9️⃣ 🏗️ Good module architecture = clear API + low coupling + minimal side effects + deliberate dependency direction.
```

---

# 🚀 Next

➡️ **18_🪝_Decorators**

<div align="center">

### 🐍 Python Language Learning

**Modules → Decorators → Context Managers → OOP → Metaprogramming**

🔥 **Understand imports as a runtime system, not just syntax.**

</div>
