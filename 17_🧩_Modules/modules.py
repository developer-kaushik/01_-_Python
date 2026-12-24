"""
🧩 Python Modules — Complete Practice
====================================

Covers:
📄 Modules
📦 Packages
📥 import
📤 from ... import
🏷️ aliases
🗃️ namespaces
🔍 dir()
🧠 __name__
🚀 __main__
📍 __file__
🧭 sys.path
🗃️ sys.modules
🔄 import caching
🧩 importlib
⚙️ import-time execution
⚠️ import side effects
🔗 circular-import awareness
🏷️ __all__
🧰 standard library
📦 third-party awareness
🐍 virtual environments
📜 pyproject.toml
🔒 import security
🧪 dynamic imports
🏗️ production package design
"""

from __future__ import annotations

import importlib
import importlib.util
import math
import shutil
import sys
import tempfile
from pathlib import Path


# ============================================================
# 🧠 01 — Current Module
# ============================================================

print("🧩 Python Modules")
print("=" * 80)

print(f"🧠 __name__ → {__name__}")
print(f"📍 __file__ → {Path(__file__).resolve()}")
print(f"🐍 Python    → {sys.version.split()[0]}")
print(f"🏠 CWD       → {Path.cwd()}")


# ============================================================
# 📥 02 — import
# ============================================================

print("\n📥 IMPORT")

print(f"math.sqrt(16) → {math.sqrt(16)}")
print(f"math.pi       → {math.pi}")


# ============================================================
# 📤 03 — from ... import
# ============================================================

from math import ceil, floor

print("\n📤 FROM IMPORT")

print(f"ceil(4.2)  → {ceil(4.2)}")
print(f"floor(4.8) → {floor(4.8)}")


# ============================================================
# 🏷️ 04 — Alias
# ============================================================

import datetime as dt

print("\n🏷️ ALIAS")

print(f"dt.datetime.now() → {dt.datetime.now()}")


# ============================================================
# 🗃️ 05 — Module Namespace
# ============================================================

print("\n🗃️ MODULE NAMESPACE")

print(f"math.sqrt → {math.sqrt}")
print(f"math.pi   → {math.pi}")

print("🧠 `import math` creates the name `math` in this module namespace.")


# ============================================================
# 🔍 06 — dir()
# ============================================================

print("\n🔍 DIR()")

public_math_names = [
    name
    for name in dir(math)
    if not name.startswith("_")
]

print(
    f"🔎 math public names sample → "
    f"{public_math_names[:15]}"
)


# ============================================================
# 🚀 07 — __main__
# ============================================================

print("\n🚀 __MAIN__")

if __name__ == "__main__":
    print("✅ Running directly.")
else:
    print("📦 Running through import.")


# ============================================================
# 📍 08 — __file__
# ============================================================

print("\n📍 __FILE__")

module_path = Path(__file__).resolve()

print(f"📄 File   → {module_path}")
print(f"📁 Parent → {module_path.parent}")


# ============================================================
# 🧭 09 — sys.path
# ============================================================

print("\n🧭 SYS.PATH")

for index, entry in enumerate(sys.path[:10]):
    print(f"{index:02d} → {entry}")


# ============================================================
# 🗃️ 10 — sys.modules
# ============================================================

print("\n🗃️ SYS.MODULES")

print(f"math in sys.modules → {'math' in sys.modules}")

import json

print(f"json in sys.modules → {'json' in sys.modules}")


# ============================================================
# 🔄 11 — Import Cache
# ============================================================

print("\n🔄 IMPORT CACHE")

math_a = importlib.import_module("math")
math_b = importlib.import_module("math")

print(f"math_a is math_b → {math_a is math_b}")
print("🧠 Cached module objects are normally reused during the interpreter run.")


# ============================================================
# 🔎 12 — Module Spec
# ============================================================

print("\n🔎 MODULE SPEC")

spec = importlib.util.find_spec("json")

print(f"json spec found → {spec is not None}")

if spec is not None:
    print(f"📍 origin → {spec.origin}")


# ============================================================
# 🧩 13 — Dynamic Import
# ============================================================

print("\n🧩 DYNAMIC IMPORT")

module_name = "statistics"

statistics_module = importlib.import_module(module_name)

print(f"📦 Loaded → {statistics_module.__name__}")
print(
    f"📊 mean([10, 20, 30]) → "
    f"{statistics_module.mean([10, 20, 30])}"
)


# ============================================================
# 🏗️ 14 — Demo Package on Disk
# ============================================================

demo_root = (
    Path(tempfile.gettempdir())
    / "python_modules_demo"
)

if demo_root.exists():
    shutil.rmtree(demo_root)

package_root = demo_root / "duodive_demo"
users_root = package_root / "users"
config_root = package_root / "config"

users_root.mkdir(parents=True, exist_ok=True)
config_root.mkdir(parents=True, exist_ok=True)

(package_root / "__init__.py").write_text(
    '__version__ = "0.1.0"\n',
    encoding="utf-8",
)

(package_root / "math_utils.py").write_text(
    'PI = 3.14159\n\n'
    'def add(a, b):\n'
    '    """➕ Add two values."""\n'
    '    return a + b\n\n'
    'def area_of_circle(radius):\n'
    '    """⭕ Calculate circle area."""\n'
    '    return PI * radius ** 2\n\n'
    'def _internal_helper():\n'
    '    return "🔒 internal"\n\n'
    'if __name__ == "__main__":\n'
    '    print("🚀 math_utils executed directly")\n',
    encoding="utf-8",
)

(users_root / "__init__.py").write_text(
    'from .service import UserService\n\n'
    '__all__ = ["UserService"]\n',
    encoding="utf-8",
)

(users_root / "service.py").write_text(
    'class UserService:\n'
    '    """👤 Example user service."""\n\n'
    '    def create(self, name):\n'
    '        return {"name": name}\n',
    encoding="utf-8",
)

(config_root / "__init__.py").write_text(
    "",
    encoding="utf-8",
)

(config_root / "settings.py").write_text(
    'APP_NAME = "DuoDive"\n'
    'PORT = 8000\n',
    encoding="utf-8",
)


# ============================================================
# 🧭 15 — Make Demo Package Importable
# ============================================================

print("\n🧭 DEMO PACKAGE")

demo_root_string = str(demo_root)

if demo_root_string not in sys.path:
    sys.path.insert(0, demo_root_string)

print(f"✅ Demo path → {demo_root_string}")


# ============================================================
# 📦 16 — Import Demo Package
# ============================================================

import duodive_demo
from duodive_demo import math_utils
from duodive_demo.users import UserService
from duodive_demo.config import settings

print("\n📦 DEMO IMPORTS")

print(f"📦 version → {duodive_demo.__version__}")
print(f"➕ add → {math_utils.add(10, 20)}")
print(f"⭕ area → {math_utils.area_of_circle(5)}")
print(f"👤 user → {UserService().create('Kaushik')}")
print(f"⚙️ app → {settings.APP_NAME}")
print(f"🚀 port → {settings.PORT}")


# ============================================================
# 🏷️ 17 — __all__
# ============================================================

print("\n🏷️ __ALL__")

users_module = importlib.import_module(
    "duodive_demo.users"
)

print(f"users.__all__ → {users_module.__all__}")


# ============================================================
# 🧠 18 — Module Names
# ============================================================

print("\n🧠 MODULE NAMES")

print(f"package  → {duodive_demo.__name__}")
print(f"math     → {math_utils.__name__}")
print(f"settings → {settings.__name__}")


# ============================================================
# 📍 19 — Module Files
# ============================================================

print("\n📍 MODULE FILES")

print(
    f"math_utils.__file__ → "
    f"{Path(math_utils.__file__).resolve()}"
)

print(
    f"settings.__file__ → "
    f"{Path(settings.__file__).resolve()}"
)


# ============================================================
# 🗃️ 20 — Demo sys.modules
# ============================================================

print("\n🗃️ DEMO MODULE CACHE")

demo_modules = [
    "duodive_demo",
    "duodive_demo.math_utils",
    "duodive_demo.users",
    "duodive_demo.users.service",
    "duodive_demo.config",
    "duodive_demo.config.settings",
]

for name in demo_modules:
    print(f"📦 {name} → {name in sys.modules}")


# ============================================================
# ⚙️ 21 — Import-Time Execution
# ============================================================

print("\n⚙️ IMPORT-TIME EXECUTION")

side_effect_path = package_root / "side_effects.py"

side_effect_path.write_text(
    'print("⚠️ side_effects.py top-level code executed")\n'
    'VALUE = 123\n',
    encoding="utf-8",
)

import duodive_demo.side_effects as side_effects

print(f"📦 side_effects.VALUE → {side_effects.VALUE}")


# ============================================================
# 🔄 22 — reload()
# ============================================================

print("\n🔄 IMPORTLIB.RELOAD")

reload_path = package_root / "reload_demo.py"

reload_path.write_text(
    "VALUE = 1\n",
    encoding="utf-8",
)

import duodive_demo.reload_demo as reload_demo

print(f"1️⃣ VALUE → {reload_demo.VALUE}")

reload_path.write_text(
    "VALUE = 2\n",
    encoding="utf-8",
)

importlib.invalidate_caches()
importlib.reload(reload_demo)

print(f"2️⃣ VALUE after reload → {reload_demo.VALUE}")

print(
    "⚠️ reload() re-executes module code; it is not a full interpreter restart."
)


# ============================================================
# 🔗 23 — Circular Import Awareness
# ============================================================

print("\n🔗 CIRCULAR IMPORT AWARENESS")

print(
    """
Risky:
A → B
↑   ↓
└───┘

Better:
A ──┐
    ▼
 shared
    ▲
B ──┘
"""
)


# ============================================================
# 🛠️ 24 — Shared Dependency Pattern
# ============================================================

(package_root / "shared.py").write_text(
    'def shared_message():\n'
    '    return "✅ Shared dependency"\n',
    encoding="utf-8",
)

(package_root / "module_a.py").write_text(
    'from .shared import shared_message\n\n'
    'def message_from_a():\n'
    '    return "A → " + shared_message()\n',
    encoding="utf-8",
)

(package_root / "module_b.py").write_text(
    'from .shared import shared_message\n\n'
    'def message_from_b():\n'
    '    return "B → " + shared_message()\n',
    encoding="utf-8",
)

from duodive_demo.module_a import message_from_a
from duodive_demo.module_b import message_from_b

print(message_from_a())
print(message_from_b())


# ============================================================
# 🔒 25 — Import Security
# ============================================================

print("\n🔒 IMPORT SECURITY")

print(
    """
⚠️ Importing Python code can execute code.

✅ Review dependencies
✅ Control plugin allowlists
✅ Validate dynamic module names
❌ Never blindly import arbitrary user-controlled module names
"""
)


# ============================================================
# 🧩 26 — Controlled Dynamic Plugin
# ============================================================

print("\n🧩 CONTROLLED DYNAMIC IMPORT")

allowed_modules = {
    "math",
    "statistics",
}

requested = "statistics"

if requested not in allowed_modules:
    raise ValueError(
        f"Module not allowed: {requested}"
    )

plugin = importlib.import_module(requested)

print(f"✅ Plugin → {plugin.__name__}")
print(
    f"📊 mean → "
    f"{plugin.mean([10, 20, 30])}"
)


# ============================================================
# 🐍 27 — Virtual Environment Awareness
# ============================================================

print("\n🐍 VIRTUAL ENVIRONMENT")

print(f"sys.prefix      → {sys.prefix}")
print(f"sys.base_prefix → {sys.base_prefix}")

if sys.prefix != sys.base_prefix:
    print("✅ A virtual environment is likely active.")
else:
    print("ℹ️ Running with the base interpreter.")


# ============================================================
# 📜 28 — pyproject.toml Example
# ============================================================

print("\n📜 PYPROJECT.TOML")

pyproject_path = demo_root / "pyproject.toml"

pyproject_path.write_text(
    "[project]\n"
    'name = "duodive-demo"\n'
    'version = "0.1.0"\n'
    'requires-python = ">=3.11"\n'
    "dependencies = []\n",
    encoding="utf-8",
)

print(
    pyproject_path.read_text(
        encoding="utf-8"
    )
)


# ============================================================
# 🧪 29 — Module Inspection Helper
# ============================================================

def inspect_module(module):
    """🔍 Inspect useful module metadata."""

    print(f"📦 Name → {module.__name__}")
    print(
        f"📍 File → "
        f"{getattr(module, '__file__', None)}"
    )

    public_names = [
        name
        for name in dir(module)
        if not name.startswith("_")
    ]

    print(
        f"🔎 Public-ish names → "
        f"{public_names[:10]}"
    )


print("\n🧪 MODULE INSPECTION")

inspect_module(math_utils)
inspect_module(settings)


# ============================================================
# 🧪 30 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

print(
    """
1️⃣ import module
   → module namespace binding

2️⃣ from module import name
   → selected name binding

3️⃣ direct execution
   → __name__ == "__main__"

4️⃣ imported module
   → __name__ is its import name

5️⃣ repeated import
   → cached module normally reused

6️⃣ top-level import code
   → can execute on first load
"""
)


# ============================================================
# ⚠️ 31 — Common Mistakes
# ============================================================

print("\n⚠️ COMMON MISTAKES")

print("1️⃣ ❌ Don't casually name files json.py, logging.py, random.py, etc.")
print("2️⃣ ❌ Avoid wildcard imports in application code.")
print("3️⃣ ❌ Avoid sys.path hacks as project architecture.")
print("4️⃣ ❌ Avoid heavy import-time work.")
print("5️⃣ ❌ Reduce circular dependencies.")
print("6️⃣ ❌ Don't treat reload() as a clean process restart.")
print("7️⃣ ❌ Don't dynamically import arbitrary untrusted module names.")
print("8️⃣ ✅ Prefer clear package boundaries and explicit dependencies.")


# ============================================================
# 🏗️ 32 — Production Dependency Graph
# ============================================================

print("\n🏗️ PRODUCTION DEPENDENCY GRAPH")

print(
    """
🚀 main
  ↓
🧩 services
  ↓
🗃️ repositories / gateways
  ↓
🛠️ common

✅ Directional
✅ Low coupling
✅ Clear public API
❌ Cycles
"""
)


# ============================================================
# 🧠 33 — Module System
# ============================================================

print("\n" + "=" * 80)
print("🧠 MODULE SYSTEM MASTER MODEL")
print("=" * 80)

print(
    """
📄 .py file
   ↓
🧩 Module
   ↓
🗃️ Namespace
   ↓
🔎 Import machinery
   ↓
🧭 Search / module spec
   ↓
⚙️ Load + execute if needed
   ↓
🗃️ sys.modules
   ↓
🔗 Imported reference

📦 Package
   ↓
🧩 Multiple modules
   ↓
🏗️ Dependency graph

🚀 Direct execution
   ↓
__name__ == "__main__"

📦 Import
   ↓
__name__ == "package.module"
"""
)


# ============================================================
# 🎯 34 — Checklist
# ============================================================

checklist = [
    "📄 Module",
    "📦 Package",
    "📥 import",
    "📤 from import",
    "🏷️ aliases",
    "🗃️ namespace",
    "🔍 dir()",
    "🧠 __name__",
    "🚀 __main__",
    "📍 __file__",
    "🧭 sys.path",
    "🔎 module spec",
    "🗃️ sys.modules",
    "🔄 import cache",
    "🧩 importlib",
    "🔄 reload()",
    "⚙️ import-time execution",
    "⚠️ side effects",
    "🔗 circular imports",
    "🛠️ shared dependency",
    "🏷️ __all__",
    "🧰 standard library",
    "📦 third-party awareness",
    "🐍 virtual environments",
    "📜 pyproject.toml",
    "🚀 entry-point guard",
    "🧪 import-safe modules",
    "🔒 import security",
    "🏗️ dependency graph",
    "🧪 dynamic imports",
    "⚠️ common mistakes",
]

print("\n🎯 MODULE CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 80)
print("🚀 Python Modules practice completed successfully!")
print(f"📂 Demo package → {demo_root}")
print("=" * 80)
