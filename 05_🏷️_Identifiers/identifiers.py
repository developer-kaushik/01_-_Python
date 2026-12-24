"""
🏷️ Python Identifiers — Complete Practice
=========================================

Covers:
🏷️ Identifier basics
✅ Valid identifiers
🚫 Invalid identifiers
🔤 First-character rules
🔢 Digits
_ Underscore
🔤 Case sensitivity
🌐 Unicode identifiers
🚫 Keywords
🐍 snake_case
🔠 UPPER_CASE constants convention
🏛️ PascalCase classes
⚙️ Function / method naming
📚 Attribute names
⚠️ _private convention
🔐 __name name-mangling concept
name_ trailing underscore
✨ __name__ special / dunder names
🌍 Global names
⚙️ Local names
🧩 Parameter names
🔍 isidentifier()
🔤 keyword.iskeyword()
🧠 Readability
🧪 Identifier validation
"""

import keyword


# ============================================================
# 🏷️ 01 — Basic Identifiers
# ============================================================

user_name = "Kaushik"
user_age = 22
is_active = True

print("🐍 Python Identifiers")
print("=" * 70)

print(f"🏷️ user_name = {user_name}")
print(f"🏷️ user_age  = {user_age}")
print(f"🏷️ is_active = {is_active}")


# ============================================================
# ✅ 02 — Valid Identifier Examples
# ============================================================

valid_identifiers = [
    "name",
    "user_name",
    "user123",
    "_private_value",
    "profile2",
    "MAX_RETRIES",
]

print("\n✅ VALID IDENTIFIER EXAMPLES")

for name in valid_identifiers:
    print(f"   ✅ {name}")


# ============================================================
# 🚫 03 — Invalid Identifier Examples
# ============================================================

invalid_identifiers = [
    "123user",
    "user-name",
    "user name",
    "class",
]

print("\n🚫 INVALID / RESERVED EXAMPLES")

for name in invalid_identifiers:
    print(f"   ❌ {name}")


# ============================================================
# 🔤 04 — Case Sensitivity
# ============================================================

name = "lowercase"
Name = "Capitalized"
NAME = "UPPERCASE"

print("\n🔤 CASE SENSITIVITY")

print(f"name = {name}")
print(f"Name = {Name}")
print(f"NAME = {NAME}")

print("🧠 name, Name and NAME are different identifiers.")


# ============================================================
# 🌐 05 — Unicode Identifiers
# ============================================================

café = "coffee"
π_value = 3.14159

print("\n🌐 UNICODE IDENTIFIERS")

print(f"☕ café = {café}")
print(f"π π_value = {π_value}")

print(
    "💡 Unicode identifiers are supported by Python, "
    "but ASCII-style names are often easier for broad team readability."
)


# ============================================================
# 🚫 06 — Keyword Check
# ============================================================

keyword_examples = [
    "if",
    "for",
    "class",
    "def",
    "return",
    "user_name",
]

print("\n🚫 KEYWORD CHECK")

for name in keyword_examples:
    print(
        f"{name!r:12} → "
        f"{'🔴 keyword' if keyword.iskeyword(name) else '🟢 not a keyword'}"
    )


# ============================================================
# 🔍 07 — isidentifier()
# ============================================================

identifier_examples = [
    "user_name",
    "123user",
    "_private",
    "profile2",
    "user-name",
    "class",
    "café",
]

print("\n🔍 isidentifier()")

for name in identifier_examples:
    print(
        f"{name!r:15} → "
        f"{'✅ identifier-shaped' if name.isidentifier() else '❌ invalid shape'}"
    )


# ============================================================
# 🧠 08 — Practical Identifier Validator
# ============================================================

def is_valid_identifier(name: str) -> bool:
    """
    ✅ True when the string has valid identifier syntax
    and is not a Python keyword.
    """
    return name.isidentifier() and not keyword.iskeyword(name)


print("\n🧠 PRACTICAL VALIDATOR")

for name in identifier_examples:
    result = is_valid_identifier(name)
    print(f"{name!r:15} → {'✅ usable' if result else '❌ not usable'}")


# ============================================================
# 🐍 09 — snake_case
# ============================================================

user_profile = {
    "user_name": "Kaushik",
    "total_price": 999,
    "profile_image_url": "image.jpg",
}

print("\n🐍 SNAKE_CASE")

print(f"👤 user_profile = {user_profile}")
print(f"💰 total_price = {user_profile['total_price']}")


# ============================================================
# 🔠 10 — UPPER_CASE Constant Convention
# ============================================================

MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30
API_VERSION = "v1"

print("\n🔠 CONSTANT-STYLE IDENTIFIERS")

print(f"🔁 MAX_RETRIES = {MAX_RETRIES}")
print(f"⏱️ DEFAULT_TIMEOUT = {DEFAULT_TIMEOUT}")
print(f"🌐 API_VERSION = {API_VERSION}")

print(
    "⚠️ UPPER_CASE is a convention; it does not make the value immutable."
)


# ============================================================
# 🏛️ 11 — PascalCase Class Name
# ============================================================

class VideoProcessor:
    """🏛️ Class names commonly use PascalCase."""

    def __init__(self, file_path: str):
        self.file_path = file_path
        self._status = "pending"

    def process_video(self) -> str:
        """⚙️ Public-style method using snake_case."""
        return f"Processed: {self.file_path}"

    def _load_video(self) -> str:
        """⚠️ Internal-style method using a leading underscore."""
        return self.file_path


processor = VideoProcessor("video.mp4")

print("\n🏛️ CLASS + METHOD IDENTIFIERS")

print(f"🏛️ Class: {type(processor).__name__}")
print(f"📁 Attribute: {processor.file_path}")
print(f"⚙️ Method result: {processor.process_video()}")
print(f"⚠️ Internal method: {processor._load_video()}")


# ============================================================
# ⚠️ 12 — Single Leading Underscore
# ============================================================

class Account:
    def __init__(self):
        self._internal_id = 101

    def _internal_operation(self):
        return "🔧 Internal operation"


account = Account()

print("\n⚠️ SINGLE LEADING UNDERSCORE")

print(f"📌 _internal_id = {account._internal_id}")
print(f"🔧 {account._internal_operation()}")

print(
    "💡 A single leading underscore is mainly a non-public/internal convention."
)


# ============================================================
# 🔐 13 — Double Leading Underscore / Name Mangling
# ============================================================

class SecureAccount:
    def __init__(self):
        self.__token = "ABC123"

    def get_token(self) -> str:
        return self.__token


secure_account = SecureAccount()

print("\n🔐 DOUBLE LEADING UNDERSCORE")

print(f"🔐 Access through method: {secure_account.get_token()}")

# Name mangling makes the attribute's stored name class-related.
print(
    "🧠 Name mangling conceptually changes __token "
    "to a class-associated mangled name."
)


# ============================================================
# name_ 14 — Trailing Underscore
# ============================================================

class_name = "User"
from_ = "API"
id_ = 100

print("\nname_ TRAILING UNDERSCORE")

print(f"🏛️ class_name = {class_name}")
print(f"📦 from_      = {from_}")
print(f"🆔 id_        = {id_}")

print("💡 Trailing underscore helps avoid keyword/name collisions.")


# ============================================================
# ✨ 15 — Dunder / Special Names
# ============================================================

class Demo:
    def __init__(self):
        self.value = 10

    def __str__(self):
        return f"Demo(value={self.value})"


demo = Demo()

print("\n✨ DUNDER / SPECIAL NAMES")

print(f"⚙️ __init__ → object initialization method")
print(f"📝 __str__  → string representation method")
print(f"🖨️ str(demo) → {demo}")

print(f"📦 Module __name__ = {__name__}")


# ============================================================
# 🧩 16 — Parameter Identifiers
# ============================================================

def create_user(user_name: str, user_age: int):
    """
    🧩 user_name and user_age are parameter identifiers.
    """
    return {
        "name": user_name,
        "age": user_age,
    }


new_user = create_user(
    user_name="Kaushik",
    user_age=25,
)

print("\n🧩 PARAMETER IDENTIFIERS")
print(f"👤 {new_user}")


# ============================================================
# 🌍 17 — Global Identifier
# ============================================================

GLOBAL_MESSAGE = "🌍 Global identifier"

print("\n🌍 GLOBAL IDENTIFIER")
print(GLOBAL_MESSAGE)


def show_global():
    print(f"   → {GLOBAL_MESSAGE}")


show_global()


# ============================================================
# ⚙️ 18 — Local Identifier
# ============================================================

def local_demo():
    local_message = "⚙️ Local identifier"

    print(local_message)


print("\n⚙️ LOCAL IDENTIFIER")

local_demo()


# ============================================================
# 🧠 19 — Readability Comparison
# ============================================================

print("\n🧠 READABILITY COMPARISON")

# ❌ Weak / unclear
x = 500
d = 50
z = x - d

print(f"❌ x={x}, d={d}, z={z}")

# ✅ Descriptive
total_price = 500
discount = 50
final_price = total_price - discount

print(
    f"✅ total_price={total_price}, "
    f"discount={discount}, "
    f"final_price={final_price}"
)


# ============================================================
# 📚 20 — Attribute Identifiers
# ============================================================

class UserProfile:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email
        self._cache_key = f"user:{name}"

    def display_profile(self):
        return f"{self.name} <{self.email}>"


profile = UserProfile(
    name="Kaushik",
    email="kaushik@example.com",
)

print("\n📚 ATTRIBUTE IDENTIFIERS")

print(f"👤 name = {profile.name}")
print(f"📧 email = {profile.email}")
print(f"⚠️ _cache_key = {profile._cache_key}")
print(f"🖥️ display_profile() = {profile.display_profile()}")


# ============================================================
# 🧪 21 — Identifier Naming Examples
# ============================================================

naming_examples = {
    "Variable": "user_age",
    "Function": "calculate_total",
    "Method": "save_profile",
    "Class": "UserProfile",
    "Constant": "MAX_RETRIES",
    "Module": "video_processor",
    "Internal": "_cache_key",
    "Keyword workaround": "class_",
}

print("\n🧪 NAMING CONVENTIONS")

for category, example in naming_examples.items():
    print(f"   {category:20} → {example}")


# ============================================================
# 🎯 22 — Identifier Decision Helper
# ============================================================

def suggest_identifier_style(kind: str, name: str) -> str:
    """
    🎯 Simple educational helper showing common naming styles.
    This is not a full code formatter.
    """

    if kind == "class":
        return "".join(part.capitalize() for part in name.split("_"))

    if kind == "constant":
        return name.upper()

    return name.lower().replace(" ", "_").replace("-", "_")


print("\n🎯 IDENTIFIER STYLE HELPER")

print(
    "🏛️ Class:",
    suggest_identifier_style("class", "video processor"),
)

print(
    "📌 Constant:",
    suggest_identifier_style("constant", "max retries"),
)

print(
    "⚙️ Function:",
    suggest_identifier_style("function", "calculate-total"),
)


# ============================================================
# 🧪 23 — Validation Challenges
# ============================================================

challenge_names = [
    "user_name",
    "2users",
    "user2",
    "_user",
    "user-name",
    "class",
    "Class",
    "profile_image_url",
    "MAX_RETRIES",
    "café",
]

print("\n🧪 VALIDATION CHALLENGE")

for name in challenge_names:
    shape_valid = name.isidentifier()
    keyword_conflict = keyword.iskeyword(name)
    practical_valid = is_valid_identifier(name)

    print(
        f"{name!r:22} | "
        f"shape={'✅' if shape_valid else '❌'} | "
        f"keyword={'🔴' if keyword_conflict else '🟢'} | "
        f"usable={'✅' if practical_valid else '❌'}"
    )


# ============================================================
# 🧠 24 — Identifier Mental Model
# ============================================================

print("\n" + "=" * 70)
print("🧠 IDENTIFIER MASTER MENTAL MODEL")
print("=" * 70)

print(
    """
🏷️ IDENTIFIER
      │
      ▼
   🧠 NAME
      │
      ├── 📦 Variable
      ├── ⚙️ Function
      ├── 🏛️ Class
      ├── 🧩 Parameter
      ├── 📚 Attribute
      └── 📦 Module

🐍 Common styles:
   Variable / Function / Method → snake_case
   Class                       → PascalCase
   Constant                    → UPPER_CASE
   Internal convention         → _leading
   Keyword workaround          → trailing_
   Special / dunder            → __name__

✅ Practical identifier:
   name.isidentifier()
          +
   not keyword.iskeyword(name)
"""
)


# ============================================================
# ✅ 25 — Checklist
# ============================================================

checklist = [
    "🏷️ Identifier meaning",
    "✅ Valid identifier rules",
    "🚫 Invalid identifiers",
    "🔤 First-character rule",
    "🔢 Digits",
    "_ Underscore",
    "🔤 Case sensitivity",
    "🌐 Unicode identifiers",
    "🚫 Keywords",
    "🐍 snake_case",
    "🔠 UPPER_CASE convention",
    "🏛️ PascalCase",
    "⚙️ Function names",
    "📚 Attribute names",
    "⚠️ _private convention",
    "🔐 __name name mangling",
    "name_ trailing underscore",
    "✨ __name__ special names",
    "🌍 Global names",
    "⚙️ Local names",
    "🧩 Parameter names",
    "🧠 Readability",
    "🔍 isidentifier()",
    "🔤 keyword.iskeyword()",
]

print("\n🎯 IDENTIFIER CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("🚀 Python Identifiers practice completed successfully!")
    print("=" * 70)
