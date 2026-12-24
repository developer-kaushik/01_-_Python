# 🏷️ Python Identifiers

> 🎯 **Goal:** Python identifiers ko deeply understand karna — valid naming rules, reserved words, naming conventions, scope-related names, Unicode identifiers, private-style names, special names, readability aur common mistakes.

---

## 🗺️ Identifiers Learning Map

| # | 🧠 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🏷️ Identifier kya hai | Identifier ka meaning |
| 02 | 🎯 Identifier ka role | Names kis cheez ko identify karte hain |
| 03 | ✅ Valid Identifiers | Allowed naming patterns |
| 04 | 🚫 Invalid Identifiers | Invalid naming patterns |
| 05 | 🔤 First Character Rule | Letter / underscore requirement |
| 06 | 🔢 Digits Rule | Digits ka correct use |
| 07 | `_` Underscore | Identifier mein underscore |
| 08 | 🔤 Case Sensitivity | `name`, `Name`, `NAME` |
| 09 | 🔤 Unicode Identifiers | Non-ASCII names |
| 10 | 🔤 ASCII vs Unicode | Naming choices |
| 11 | 🚫 Keywords | Reserved words |
| 12 | 🐍 snake_case | Python naming convention |
| 13 | 🔠 UPPER_CASE | Constants convention |
| 14 | 🏛️ PascalCase | Classes convention |
| 15 | ⚙️ function_name | Functions / methods convention |
| 16 | `_private` | Non-public convention |
| 17 | `__name` | Name mangling concept |
| 18 | `name_` | Keyword collision avoidance |
| 19 | `__name__` | Special / dunder names |
| 20 | 📦 Module Names | Module naming |
| 21 | 🏛️ Class Names | Class naming |
| 22 | ⚙️ Function Names | Function naming |
| 23 | 📦 Variable Names | Variable naming |
| 24 | 🧩 Parameter Names | Function parameters |
| 25 | 🌍 Global Names | Module scope |
| 26 | ⚙️ Local Names | Function scope |
| 27 | 🔗 nonlocal / global | Scope-related binding |
| 28 | 🧠 Readability | Meaningful names |
| 29 | 🛑 Common Mistakes | Naming errors |
| 30 | 🏆 Identifier Mastery | Complete mental model |

---

# 🏷️ 01. Identifier Kya Hai?

**Identifier** ek name hota hai jo Python program ke kisi named entity ko identify karta hai.

Examples:

```python
name = "Kaushik"
age = 25


def greet():
    pass


class User:
    pass
```

Yahan identifiers hain:

```text
🏷️ name
🏷️ age
🏷️ greet
🏷️ User
```

### 🧠 Mental Model

```text
🏷️ Identifier
      ↓
🧠 Name
      ↓
📦 Program entity / object / definition
```

---

# 🎯 02. Identifier Ka Role

Identifiers ka use commonly hota hai:

```text
📦 Variables
⚙️ Functions
🏛️ Classes
🧩 Parameters
📦 Modules / Packages
📚 Attributes
```

Example:

```python
user_name = "Kaushik"
```

```text
user_name → 🏷️ Identifier
"Kaushik" → 📦 Object
```

Function:

```python
def calculate_total():
    pass
```

```text
calculate_total → 🏷️ Identifier
```

Class:

```python
class User:
    pass
```

```text
User → 🏷️ Identifier
```

---

# ✅ 03. Valid Identifier Rules

Python identifier mein:

```text
✅ Letters allowed
✅ Underscore `_` allowed
✅ Digits allowed after first character
✅ Unicode letters can be used
❌ First character digit nahi ho sakta
❌ Spaces allowed nahi
❌ Most punctuation/special symbols allowed nahi
❌ Keyword use nahi kar sakte
```

Valid:

```python
name = "Kaushik"
age2 = 25
user_name = "Python"
_private_value = 100
```

---

# 🔤 04. First Character Rule

Identifier ka first character generally:

```text
🔤 Letter
       OR
_
```

Valid:

```python
name = "Kaushik"
_user = "Python"
user123 = "DuoDive"
```

Invalid:

```python
123user = "Kaushik"
```

❌ Digit se start hua.

Correct:

```python
user123 = "Kaushik"
```

---

# 🔢 05. Digits Rule

Digits first character mein allowed nahi:

```python
2users = 10
```

❌

Lekin later allowed:

```python
users2 = 10
user2026 = 20
```

✅

Mental model:

```text
❌ 2users
✅ users2
✅ user2026
```

---

# `_` 06. Underscore

Underscore identifiers ka important part hai.

```python
user_name = "Kaushik"
total_price = 999
```

Readability improve hoti hai.

### Leading underscore

```python
_private_value = 100
```

Common convention:

```text
_thing
   ↓
"Non-public / internal use"
```

Ye language-level access modifier nahi hai; primarily convention hai.

---

# 🔤 07. Case Sensitivity

Python case-sensitive hai.

```python
name = "A"
Name = "B"
NAME = "C"
```

Ye three different identifiers hain:

```text
name ≠ Name ≠ NAME
```

Example:

```python
user = "Kaushik"

print(user)
```

Valid.

```python
print(User)
```

❌ `User` alag identifier hai.

---

# 🔤 08. Unicode Identifiers

Python identifiers Unicode characters support kar sakte hain.

Example:

```python
café = "coffee"
π_value = 3.14
```

Depending on source/editor/tooling, such identifiers can be valid Python.

### 🧠 Concept

```text
ASCII
  ↓
English letters, digits, underscore

Unicode
  ↓
Much broader character set
```

Python supports Unicode in source text, including identifiers subject to identifier rules.

---

# 🔤 09. ASCII vs Unicode Identifiers

Technically Unicode names possible hain:

```python
âge = 25
```

Lekin production code mein globally understandable naming ke liye often:

```python
age = 25
```

preferred hota hai.

### 🎯 Practical Rule

```text
✅ Technical possibility
     ≠
✅ Best production convention
```

Readable, portable names generally better hote hain.

---

# 🚫 10. Keywords Identifier Nahi Ban Sakte

Python keywords reserved hain.

Invalid:

```python
class = "User"
```

```python
for = 10
```

```python
return = True
```

Correct alternatives:

```python
class_name = "User"
for_count = 10
return_value = True
```

---

# 🐍 11. `snake_case`

Python mein variables, functions aur methods ke liye common convention:

```python
user_name = "Kaushik"
total_price = 999
calculate_total = 100
```

Pattern:

```text
word_word_word
```

### ✅ Good

```python
profile_image_url
total_order_amount
get_user_profile
```

### ❌ Harder to read

```python
profileimageurl
totalorderamount
getuserprofile
```

---

# 🔠 12. `UPPER_CASE`

Constants ke liye common convention:

```python
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30
API_VERSION = "v1"
```

Mental model:

```text
UPPER_CASE
    ↓
📌 "Treat this as a constant"
```

Python mein ye generally naming convention hai, automatic immutable enforcement nahi.

---

# 🏛️ 13. PascalCase

Classes ke names ke liye common style:

```python
class UserProfile:
    pass


class VideoProcessor:
    pass
```

Pattern:

```text
WordWordWord
```

Not:

```python
class user_profile:
    pass
```

Typical class convention:

```text
🏛️ PascalCase
```

---

# ⚙️ 14. Function & Method Names

Functions/methods ke liye common convention:

```python
def calculate_total():
    pass


def get_user_profile():
    pass
```

Pattern:

```text
snake_case
```

Example:

```python
user.save_profile()
```

`save_profile` method identifier hai.

---

# 📦 15. Module Names

Modules ke names generally lowercase aur readable rakhe jate hain.

Example:

```text
user_service.py
video_processor.py
database.py
```

Avoid unnecessarily complicated names:

```text
UserServiceModule.py
```

Common style:

```text
lowercase + underscores
```

---

# 🧩 16. Parameter Names

Function parameters bhi identifiers hain.

```python
def create_user(name, age):
    ...
```

Yahan:

```text
name → 🏷️ parameter identifier
age  → 🏷️ parameter identifier
```

Better:

```python
def create_user(user_name, user_age):
    ...
```

Jab context useful ho, meaningful parameter names choose karo.

---

# 📚 17. Attribute Names

Object attributes bhi names hote hain.

```python
class User:
    def __init__(self, name):
        self.name = name
```

Yahan:

```text
self.name
     └── 🏷️ attribute name
```

Another:

```python
user.email
user.created_at
user.is_active
```

---

# `_private` 18. Single Leading Underscore

Example:

```python
class User:
    def __init__(self):
        self._internal_id = 100
```

Conventionally:

```text
_internal_id
      ↓
⚠️ Non-public / internal API signal
```

Important:

```text
_ prefix
≠
hard private access control
```

---

# `__name` 19. Double Leading Underscore

Double leading underscore inside a class can trigger **name mangling**.

Example:

```python
class User:
    def __init__(self):
        self.__token = "secret"
```

Python internally changes the attribute name to a class-related mangled form.

Conceptually:

```text
__token
   ↓
_name-mangling behavior
```

Purpose:

```text
🛡️ Avoid accidental name collisions in subclasses
```

It is not true security/private memory protection.

---

# `name_` 20. Trailing Underscore

Keyword collision avoid karne ke liye trailing underscore useful hota hai.

Example:

```python
class_ = "User"
```

Instead of trying:

```python
class = "User"
```

❌

Other:

```python
from_ = "API"
id_ = 100
```

---

# `__name__` 21. Dunder / Special Names

Double leading + double trailing underscore names special protocols ke liye commonly reserved/conventional hain.

Examples:

```python
__init__
__str__
__len__
__name__
```

Example:

```python
class User:
    def __init__(self, name):
        self.name = name
```

`__init__` ek special method name hai.

### ⚠️ Rule

Apne random custom names ko unnecessarily:

```python
__my_name__
```

format mein mat rakho.

Dunder names Python data model mein special meaning rakh sakte hain.

---

# 🌍 22. Global Names

Module level par defined names:

```python
APP_NAME = "DuoDive"
version = "1.0"


def show():
    print(APP_NAME)
```

Identifiers:

```text
APP_NAME
version
show
```

Scope:

```text
🌍 Module / Global Scope
```

---

# ⚙️ 23. Local Names

Function ke andar created names:

```python
def calculate():
    total = 100
    discount = 10

    return total - discount
```

Identifiers:

```text
total
discount
```

Ye function ke local namespace/scope mein bind hote hain.

---

# 🔗 24. `global` & `nonlocal` Names

`global`:

```python
count = 0


def increment():
    global count
    count += 1
```

`nonlocal`:

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
```

Mental model:

```text
🌍 global
   ↓
Module-level binding

🔗 nonlocal
   ↓
Nearest enclosing function binding
```

---

# 🧠 25. Readable Identifier Design

Bad:

```python
x = 100
y = 20
z = x - y
```

Context-free code mein meaning unclear ho sakta hai.

Better:

```python
total_price = 100
discount = 20
final_price = total_price - discount
```

### 🎯 Rule

Identifier naam ko answer karna chahiye:

```text
❓ "Ye kya represent karta hai?"
```

Example:

```python
user_age
```

immediately communicates meaning.

---

# 🧠 26. Good vs Bad Names

| ❌ Weak | ✅ Better |
|---|---|
| `x` | `user_age` |
| `a1` | `max_retries` |
| `data` | `user_profile` |
| `temp` | `processed_video` |
| `d` | `created_at` |
| `val` | `total_price` |
| `thing` | `uploaded_file` |

> 💡 Short names are not always bad. Loop variables such as `i`, `j`, `x` can be perfectly reasonable when their scope is tiny and meaning is obvious.

---

# 🧩 27. Identifier Length

Python technically long identifiers allow karta hai:

```python
very_descriptive_user_profile_image_upload_configuration = {}
```

But excessively long names readability reduce kar sakte hain.

Better:

```python
image_upload_config = {}
```

Balance:

```text
Too short
   ↓
❓ Meaning unclear

Too long
   ↓
😵 Hard to read

Right length
   ↓
✅ Clear + concise
```

---

# ⚠️ 28. Common Identifier Mistakes

## ❌ Starting with digit

```python
123user = "Kaushik"
```

Correct:

```python
user123 = "Kaushik"
```

---

## ❌ Spaces

```python
user name = "Kaushik"
```

Correct:

```python
user_name = "Kaushik"
```

---

## ❌ Hyphen

```python
user-name = "Kaushik"
```

`-` Python expression mein subtraction operator hai.

Correct:

```python
user_name = "Kaushik"
```

---

## ❌ Keyword

```python
def = "function"
```

Correct:

```python
function_name = "function"
```

---

## ❌ Case confusion

```python
user_name = "Kaushik"

print(User_Name)
```

❌ Different identifier.

---

## ❌ Generic names everywhere

```python
data = ...
temp = ...
value = ...
item = ...
```

Sometimes valid, but overly generic naming can make large codebases difficult to understand.

Better:

```python
user_profile = ...
processed_video = ...
total_amount = ...
uploaded_file = ...
```

---

# 🔎 29. `isidentifier()`

Python strings ka built-in method `isidentifier()` check kar sakta hai ki string syntactically identifier form mein hai ya nahi.

```python
print("user_name".isidentifier())
print("123user".isidentifier())
```

Possible:

```text
True
False
```

Important:

```python
"class".isidentifier()
```

may return `True` because its shape is identifier-like, but:

```text
class
```

is still a reserved keyword and cannot be used as an ordinary identifier.

---

# 🔍 30. Checking Keywords

Python ke `keyword` module se check kar sakte ho:

```python
import keyword

print(keyword.iskeyword("class"))
print(keyword.iskeyword("user_name"))
```

Conceptually:

```text
isidentifier()
   ↓
Identifier shape valid?

iskeyword()
   ↓
Reserved keyword?
```

Together:

```text
✅ Valid identifier
AND
❌ Not a keyword
```

→ practical usable name.

---

# 🧪 31. Identifier Validation Example

```python
import keyword


def is_valid_identifier(name: str) -> bool:
    return (
        name.isidentifier()
        and not keyword.iskeyword(name)
    )


names = [
    "user_name",
    "123user",
    "class",
    "_private",
    "profile2",
]

for name in names:
    print(
        f"{name!r:15} → "
        f"{'✅ valid' if is_valid_identifier(name) else '❌ invalid'}"
    )
```

---

# 🧠 32. Identifier Mental Model

```text
                     🏷️ IDENTIFIER
                           │
             ┌─────────────┼─────────────┐
             ▼             ▼             ▼
          📦 Variable   ⚙️ Function   🏛️ Class
             │             │             │
             ▼             ▼             ▼
        snake_case     snake_case     PascalCase
```

Additional patterns:

```text
_private
   ↓
Non-public convention

__name
   ↓
Name mangling inside classes

name_
   ↓
Keyword collision avoidance

__name__
   ↓
Special / dunder convention
```

---

# 🧠 33. Identifier Rules — One View

```text
✅ START
   ├── Letter
   └── _

✅ AFTER FIRST CHARACTER
   ├── Letters
   ├── Digits
   ├── _
   └── Allowed Unicode identifier characters

❌ NOT ALLOWED
   ├── Space
   ├── Most punctuation
   └── Reserved keyword
```

---

# 🏗️ 34. Production Naming Example

```python
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30


class VideoProcessor:

    def __init__(self, file_path):
        self.file_path = file_path
        self._processing_status = "pending"

    def process_video(self):
        processed_video = self._load_video()
        return processed_video

    def _load_video(self):
        return {
            "path": self.file_path,
            "status": "processed",
        }
```

Identifier breakdown:

```text
📌 MAX_RETRIES
📌 DEFAULT_TIMEOUT

🏛️ VideoProcessor

🧩 file_path

📚 self.file_path
📚 self._processing_status

⚙️ process_video
⚙️ _load_video

🏷️ processed_video
```

---

# 🎯 35. Identifier Naming Strategy

Use this flow:

```text
❓ What does this name represent?
            ↓
🏷️ Choose descriptive name
            ↓
🐍 Apply Python convention
            ↓
🔍 Check keyword conflict
            ↓
👀 Read the code again
            ↓
✅ Keep if immediately understandable
```

### Examples

```text
Variable    → snake_case
Function    → snake_case
Method      → snake_case
Class       → PascalCase
Constant    → UPPER_CASE
Module      → lowercase / snake_case
Internal    → _leading_underscore
Keyword fix → trailing_
Special     → __dunder__
```

---

# 🧪 36. Identifier Practice

### Challenge 1

Identify valid vs invalid:

```python
user_name
2users
user2
_user
user-name
class
Class
```

### Challenge 2

Improve these names:

```python
x = 500
d = 10
data = [...]
tmp = "video.mp4"
```

### Challenge 3

Choose proper names:

```text
👤 User class
⚙️ Calculate total function
📌 Maximum retry count
📦 Uploaded file path
🧩 User age parameter
```

Expected style:

```text
User
calculate_total
MAX_RETRIES
uploaded_file_path
user_age
```

---

# 🎯 37. Identifiers Checklist

```text
☐ Explain identifier
☐ Identify names used by Python
☐ Know first-character rule
☐ Know digit rule
☐ Use underscore correctly
☐ Understand case sensitivity
☐ Understand Unicode identifiers
☐ Distinguish ASCII and Unicode
☐ Recognize keywords
☐ Use snake_case
☐ Use UPPER_CASE for constants convention
☐ Use PascalCase for classes
☐ Name functions clearly
☐ Name methods clearly
☐ Name parameters clearly
☐ Understand module names
☐ Understand attributes
☐ Understand _private convention
☐ Understand __name mangling
☐ Understand trailing underscore
☐ Understand dunder names
☐ Understand global/local names
☐ Understand global/nonlocal
☐ Prefer meaningful names
☐ Avoid unnecessary generic names
☐ Understand isidentifier()
☐ Understand keyword.iskeyword()
```

---

# 🏆 38. Mastery Standard

Tumhe ye instantly explain karna aana chahiye:

```python
MAX_RETRIES = 3


class VideoProcessor:

    def __init__(self, file_path):
        self.file_path = file_path
        self._status = "pending"

    def process_video(self):
        result = self._load_video()
        return result

    def _load_video(self):
        return self.file_path
```

### 🧠 Identify:

```text
MAX_RETRIES       → 📌 Constant-style identifier
VideoProcessor    → 🏛️ Class identifier
file_path         → 🧩 Parameter identifier
self.file_path    → 📚 Attribute
_status           → ⚠️ Non-public convention
process_video     → ⚙️ Method identifier
_load_video       → ⚠️ Non-public method convention
result            → 🏷️ Local identifier
```

---

# 🔥 Final Mental Model

```text
                    🏷️ IDENTIFIER
                         │
                         ▼
                      🧠 NAME
                         │
       ┌─────────────────┼─────────────────┐
       ▼                 ▼                 ▼
    📦 Data          ⚙️ Behavior       🏛️ Type
   variable          function          class
       │                 │                 │
       ▼                 ▼                 ▼
 snake_case          snake_case       PascalCase
```

### 🚀 The Golden Rule

> **An identifier should make the code easier to understand, not merely make it compile.**

---

# 🚀 Next

➡️ **06_🔢_Literals**

### 🐍 Python Language Learning

**Identifiers → Literals → Data Types → Objects → Deep Python**

<div align="center">

🔥 **Name things so clearly that future-you doesn't need to decode them.**

</div>
