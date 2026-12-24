# 📁 Python File Handling

> 🎯 **Goal:** Python file handling ko deeply understand karna — **files kya hote hain, paths, `open()`, modes, read/write/append, text vs binary, encoding, `with`, `pathlib`, CSV, JSON, buffering, file position, atomic writes, temporary files, permissions, errors aur production-safe file workflows**.

---

# 🗺️ File Handling Learning Map

| # | 📁 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 File Handling kya hai | Persistent data |
| 02 | 🛣️ Path | File location |
| 03 | 🏠 Relative Path | Current working directory based |
| 04 | 🌍 Absolute Path | Full filesystem path |
| 05 | `pathlib` | Modern path handling |
| 06 | `open()` | File opening |
| 07 | 📖 Read Mode `r` | Reading |
| 08 | ✍️ Write Mode `w` | Overwrite/create |
| 09 | ➕ Append Mode `a` | Add to end |
| 10 | 🔤 Text Mode `t` | Text data |
| 11 | 💾 Binary Mode `b` | Bytes |
| 12 | `x` Exclusive Create | Create only if absent |
| 13 | `+` Update Mode | Read + write |
| 14 | 🧩 Mode Combinations | `rb`, `w+`, etc. |
| 15 | 📖 `read()` | Read content |
| 16 | 📄 `readline()` | One line |
| 17 | 📚 `readlines()` | All lines |
| 18 | 🔄 File Iteration | Line-by-line |
| 19 | ✍️ `write()` | Write string |
| 20 | 📚 `writelines()` | Multiple strings |
| 21 | 🧭 File Cursor | Current position |
| 22 | `seek()` | Move cursor |
| 23 | `tell()` | Read cursor position |
| 24 | 🧹 `close()` | Release resource |
| 25 | 🧩 Context Manager | `with` |
| 26 | 🔤 Encoding | UTF-8 and text decoding |
| 27 | ⚠️ Unicode Errors | Decode/encode problems |
| 28 | 💾 Binary Files | Images/video/PDF etc. |
| 29 | 📦 Bytes | Raw binary data |
| 30 | 🛡️ File Exceptions | FileNotFound/Permission/etc. |
| 31 | 📁 Directory Operations | Create/list/remove |
| 32 | `Path.exists()` | Existence |
| 33 | `Path.is_file()` | File check |
| 34 | `Path.is_dir()` | Directory check |
| 35 | `mkdir()` | Create directories |
| 36 | `iterdir()` | Directory iteration |
| 37 | `glob()` / `rglob()` | File discovery |
| 38 | 📝 `Path.read_text()` | Convenience API |
| 39 | 💾 `Path.read_bytes()` | Binary convenience |
| 40 | 📊 CSV | Tabular files |
| 41 | 🧾 JSON | Structured data |
| 42 | 📦 Serialization | Objects → data |
| 43 | 🧵 Streaming | Large files |
| 44 | 💾 Buffering | I/O performance |
| 45 | 🔒 File Permissions | OS access |
| 46 | ⚛️ Atomic Writes | Safe replacement |
| 47 | 🧪 Temporary Files | Safe scratch data |
| 48 | 🔐 File Security | Path validation |
| 49 | 🏗️ Production Patterns | Robust file workflows |
| 50 | ⚠️ Common Mistakes | File bugs |
| 51 | 🧪 Prediction Practice | Trace behavior |
| 52 | 🏆 File Handling Mastery | Complete model |

---

# 🧠 01. File Handling Kya Hai?

File handling ka matlab hai program ke bahar stored data ko:

```text
📖 Read
✍️ Write
➕ Append
🔄 Update
🗑️ Delete
🔎 Discover
```

karna.

Mental model:

```text
🐍 Python Program
      │
      ▼
📁 Filesystem
      │
 ┌────┼────┐
 ▼    ▼    ▼
📄 file  📁 directory  💾 binary
```

---

# 🛣️ 02. Path Kya Hai?

Path file/directory ka location represent karta hai.

Relative:

```text
data/users.json
```

Absolute:

```text
C:\project\data\users.json
```

Linux/macOS example:

```text
/home/user/project/data/users.json
```

---

# 🏠 03. Relative Path

Current working directory ke relative:

```python
with open("data.txt", "r", encoding="utf-8") as file:
    data = file.read()
```

Mental model:

```text
📍 Current Working Directory
        +
📄 data.txt
        ↓
📁 target file
```

Check current directory:

```python
from pathlib import Path

print(Path.cwd())
```

---

# 🌍 04. Absolute Path

Full filesystem location:

```python
from pathlib import Path

path = Path("/tmp/data.txt")
```

Windows example:

```python
path = Path(r"C:\project\data.txt")
```

Prefer `pathlib` instead of manually joining strings.

---

# 🏠 05. `pathlib`

Modern Python path API:

```python
from pathlib import Path

path = Path("data") / "users.json"

print(path)
```

Benefits:

```text
✅ Cross-platform path joining
✅ Readable
✅ File + directory methods
✅ Less string manipulation
```

---

# 🔓 06. `open()`

Basic:

```python
file = open(
    "data.txt",
    "r",
    encoding="utf-8",
)
```

But manually opening requires closing.

Preferred:

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:
    data = file.read()
```

---

# 📖 07. Read Mode `r`

Read existing file:

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:
    content = file.read()
```

If file doesn't exist:

```text
🚨 FileNotFoundError
```

---

# ✍️ 08. Write Mode `w`

Create or overwrite:

```python
with open(
    "data.txt",
    "w",
    encoding="utf-8",
) as file:
    file.write("Hello Python")
```

Important:

```text
⚠️ Existing content gets truncated/overwritten.
```

Use carefully.

---

# ➕ 09. Append Mode `a`

Existing content preserve karke end mein write:

```python
with open(
    "log.txt",
    "a",
    encoding="utf-8",
) as file:
    file.write("New log\n")
```

Mental model:

```text
Existing
   ↓
📄 old data
   ↓
➕ new data at end
```

---

# 🔤 10. Text Mode `t`

Text mode:

```python
with open(
    "data.txt",
    "rt",
    encoding="utf-8",
) as file:
    text = file.read()
```

`t` default mode component hai in normal `open()` usage.

Text mode handles decoding/encoding between bytes and Python `str`.

---

# 💾 11. Binary Mode `b`

Binary:

```python
with open(
    "image.png",
    "rb",
) as file:
    data = file.read()
```

Result:

```text
bytes
```

Binary mode useful for:

```text
🖼️ Images
🎬 Video
📄 PDF
🎵 Audio
📦 Binary archives
```

---

# 🆕 12. Exclusive Create `x`

Create only if file doesn't already exist:

```python
with open(
    "new.txt",
    "x",
    encoding="utf-8",
) as file:
    file.write("Created once")
```

Existing file:

```text
🚨 FileExistsError
```

Useful when accidental overwrite avoid karna ho.

---

# 🔄 13. Update Mode `+`

Read + write:

```python
with open(
    "data.txt",
    "r+",
    encoding="utf-8",
) as file:
    data = file.read()
```

Common modes:

```text
r+ → read + write, existing file required
w+ → write + read, truncates existing
a+ → append + read
```

---

# 🧩 14. Mode Combinations

| Mode | Meaning |
|---|---|
| `r` | 📖 Read text |
| `w` | ✍️ Write text, truncate/create |
| `a` | ➕ Append text |
| `x` | 🆕 Exclusive create text |
| `rb` | 💾 Read binary |
| `wb` | 💾 Write binary |
| `ab` | ➕ Append binary |
| `r+` | 🔄 Read/write |
| `w+` | 🔄 Write/read, truncate |
| `a+` | 🔄 Append/read |

---

# 📖 15. `read()`

Entire remaining content:

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:
    content = file.read()
```

Size-limited:

```python
chunk = file.read(1024)
```

Useful for manageable files or chunked processing.

---

# 📄 16. `readline()`

One line at a time:

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:
    line = file.readline()
```

Next call:

```python
line = file.readline()
```

---

# 📚 17. `readlines()`

Remaining lines list ke form mein:

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:
    lines = file.readlines()
```

Large files ke liye:

```text
⚠️ Avoid loading every line unnecessarily.
```

Prefer iteration.

---

# 🔄 18. File Iteration

Best large-file pattern:

```python
with open(
    "large.log",
    "r",
    encoding="utf-8",
) as file:

    for line in file:
        process(line)
```

Mental model:

```text
📁 Huge file
 ↓
📄 line 1
 ↓
⚙️ process
 ↓
📄 line 2
 ↓
⚙️ process
```

---

# ✍️ 19. `write()`

String write:

```python
with open(
    "data.txt",
    "w",
    encoding="utf-8",
) as file:

    file.write("Hello\n")
    file.write("Python\n")
```

`write()` string ka number of characters/code units written concept depends on text I/O layer; practical code often ignores the returned count unless needed.

---

# 📚 20. `writelines()`

Multiple strings:

```python
lines = [
    "Python\n",
    "React\n",
    "SQL\n",
]

with open(
    "skills.txt",
    "w",
    encoding="utf-8",
) as file:
    file.writelines(lines)
```

Important:

```text
⚠️ writelines() automatically newline add nahi karta.
```

---

# 🧭 21. File Cursor

File object current position maintain karta hai.

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:

    print(file.tell())
```

After read:

```python
content = file.read(5)

print(file.tell())
```

Mental model:

```text
📄 H E L L O P Y T H O N
   ↑
 cursor
```

---

# `seek()` 22. Move Cursor

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:

    file.seek(0)
```

Beginning par return.

Another position:

```python
file.seek(10)
```

> 💡 Text-mode `seek()` has specific rules; arbitrary byte offsets are not always safely interchangeable with character positions, especially with multibyte encodings.

---

# `tell()` 23. Cursor Position

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:

    print(file.tell())
    file.read(5)
    print(file.tell())
```

Use for:

```text
🧭 Position tracking
🔄 Repositioning
🧪 Parsing/debugging
```

---

# 🧹 24. `close()`

Manual:

```python
file = open(
    "data.txt",
    "r",
    encoding="utf-8",
)

try:
    data = file.read()
finally:
    file.close()
```

Better:

```python
with open(...) as file:
    data = file.read()
```

---

# 🧩 25. Context Manager — `with`

Preferred pattern:

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:
    data = file.read()
```

Mental model:

```text
with
 ↓
🔓 acquire file
 ↓
⚙️ work
 ↓
🧹 close automatically
```

Even when an exception occurs, context manager cleanup is performed.

---

# 🔤 26. Encoding

Text data bytes se Unicode string decode hota hai.

Preferred:

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:
    text = file.read()
```

Writing:

```python
with open(
    "data.txt",
    "w",
    encoding="utf-8",
) as file:
    file.write("🐍 Python")
```

### 🔥 Rule

```text
Text file
   ↓
Choose encoding explicitly when portability matters.
```

---

# ⚠️ 27. Unicode / Encoding Errors

Decode problem:

```python
with open(
    "data.txt",
    "r",
    encoding="ascii",
) as file:
    text = file.read()
```

UTF-8 text with unsupported characters may produce:

```text
UnicodeDecodeError
```

Encoding write mismatch:

```text
UnicodeEncodeError
```

UTF-8 is a common interoperable default, but the actual file encoding should match the data format.

---

# 💾 28. Binary Files

```python
with open(
    "image.png",
    "rb",
) as source:

    data = source.read()
```

Write binary:

```python
with open(
    "copy.png",
    "wb",
) as target:

    target.write(data)
```

---

# 📦 29. Bytes

Binary data:

```python
data = b"Python"
```

File:

```python
with open(
    "data.bin",
    "wb",
) as file:
    file.write(data)
```

Read:

```python
with open(
    "data.bin",
    "rb",
) as file:
    data = file.read()
```

---

# 🛡️ 30. File Exceptions

Common:

```text
FileNotFoundError
FileExistsError
PermissionError
IsADirectoryError
NotADirectoryError
OSError
```

Example:

```python
try:
    with open(
        "missing.txt",
        "r",
        encoding="utf-8",
    ) as file:
        data = file.read()

except FileNotFoundError:
    print("📁 File missing")

except PermissionError:
    print("🔐 Permission denied")
```

Catch only exceptions you can meaningfully handle.

---

# 📁 31. Directory Operations with `pathlib`

Create:

```python
from pathlib import Path

folder = Path("data")

folder.mkdir(
    parents=True,
    exist_ok=True,
)
```

List:

```python
for item in folder.iterdir():
    print(item)
```

---

# 🔎 32. `Path.exists()`

```python
path = Path("data.txt")

if path.exists():
    print("✅ Exists")
```

---

# 📄 33. `Path.is_file()`

```python
if path.is_file():
    print("📄 Regular file")
```

---

# 📁 34. `Path.is_dir()`

```python
if path.is_dir():
    print("📁 Directory")
```

---

# 🏗️ 35. `mkdir()`

```python
folder = Path("data/logs")

folder.mkdir(
    parents=True,
    exist_ok=True,
)
```

`parents=True` missing parent directories create kar sakta hai.

`exist_ok=True` existing directory par error avoid karta hai.

---

# 🔄 36. `iterdir()`

```python
folder = Path("data")

for item in folder.iterdir():
    print(item)
```

Immediate children iterate karta hai.

---

# 🔎 37. `glob()` / `rglob()`

Pattern matching:

```python
folder = Path("data")

for path in folder.glob("*.json"):
    print(path)
```

Recursive:

```python
for path in folder.rglob("*.json"):
    print(path)
```

Useful:

```text
🔎 File discovery
📦 Batch processing
```

---

# 📝 38. `Path.read_text()`

Convenience method:

```python
from pathlib import Path

path = Path("data.txt")

text = path.read_text(
    encoding="utf-8",
)
```

Write:

```python
path.write_text(
    "Hello Python",
    encoding="utf-8",
)
```

---

# 💾 39. `Path.read_bytes()`

Binary convenience:

```python
data = Path(
    "image.png"
).read_bytes()
```

Write:

```python
Path(
    "copy.png"
).write_bytes(data)
```

---

# 📊 40. CSV

Standard library:

```python
import csv
```

Write:

```python
rows = [
    ["name", "age"],
    ["Kaushik", 25],
]

with open(
    "users.csv",
    "w",
    newline="",
    encoding="utf-8",
) as file:

    writer = csv.writer(file)
    writer.writerows(rows)
```

Read:

```python
with open(
    "users.csv",
    "r",
    newline="",
    encoding="utf-8",
) as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)
```

---

# 🧾 41. JSON

JSON common structured text format hai.

```python
import json
```

Write:

```python
user = {
    "name": "Kaushik",
    "age": 25,
    "active": True,
}

with open(
    "user.json",
    "w",
    encoding="utf-8",
) as file:

    json.dump(
        user,
        file,
        indent=2,
        ensure_ascii=False,
    )
```

Read:

```python
with open(
    "user.json",
    "r",
    encoding="utf-8",
) as file:

    user = json.load(file)
```

---

# 📦 42. Serialization

Serialization:

```text
📦 Python object
      ↓
🧾 JSON / bytes / file format
```

Deserialization:

```text
🧾 Stored data
      ↓
📦 Python object
```

Common formats:

```text
🧾 JSON
📊 CSV
💾 Binary formats
```

> ⚠️ Never blindly deserialize untrusted data with unsafe object-deserialization mechanisms. Use format-specific safe parsers such as JSON where appropriate.

---

# 🧵 43. Streaming Large Files

Avoid:

```python
data = path.read_text(
    encoding="utf-8"
)
```

for huge files.

Prefer:

```python
with path.open(
    "r",
    encoding="utf-8",
) as file:

    for line in file:
        process(line)
```

Mental model:

```text
📁 20 GB file
      ↓
🧵 one line/chunk
      ↓
⚙️ process
      ↓
🧵 next
```

---

# 💾 44. Chunked Binary Processing

Large binary copy:

```python
source = Path("input.bin")
target = Path("output.bin")

with source.open("rb") as src:
    with target.open("wb") as dst:

        while chunk := src.read(1024 * 1024):
            dst.write(chunk)
```

This avoids loading the entire file into memory.

---

# ⚙️ 45. Buffering

File I/O uses buffering layers.

Example:

```python
with open(
    "data.txt",
    "r",
    encoding="utf-8",
) as file:
    ...
```

Python's I/O stack typically involves:

```text
TextIO
  ↓
Buffered I/O
  ↓
Raw I/O
  ↓
Operating system
```

Usually Python defaults are sufficient.

Only customize buffering when there is a measured reason.

---

# 🔒 46. File Permissions

Filesystem permissions can cause:

```text
PermissionError
```

Don't assume successful development-machine access means production access will match.

Consider:

```text
👤 User
👥 Group
🔐 Permission bits/ACLs
🗄️ Filesystem policy
```

---

# ⚛️ 47. Atomic Writes

Dangerous pattern:

```python
with open(
    "config.json",
    "w",
    encoding="utf-8",
) as file:
    json.dump(config, file)
```

If process crashes mid-write, file can be partially written.

Safer strategy:

```text
1️⃣ Write temporary file
2️⃣ Flush/close it
3️⃣ Atomically replace target
```

Using `pathlib`/`os.replace()`:

```python
from pathlib import Path
import os

target = Path("config.json")
temp = Path("config.json.tmp")

temp.write_text(
    "new content",
    encoding="utf-8",
)

os.replace(
    temp,
    target,
)
```

`os.replace()` is designed to replace the destination path atomically where supported by the operating system/filesystem.

For stronger durability guarantees, also consider filesystem-specific syncing requirements.

---

# 🧪 48. Temporary Files

Use standard library:

```python
import tempfile
```

Example:

```python
with tempfile.NamedTemporaryFile(
    mode="w",
    encoding="utf-8",
    delete=False,
) as file:

    file.write("temporary data")

    temp_path = Path(file.name)
```

Cleanup policy should be explicit when `delete=False` is used.

For many workflows, a temporary directory:

```python
with tempfile.TemporaryDirectory() as directory:
    temp_dir = Path(directory)
```

is simpler.

---

# 🔐 49. File Security

### Path Traversal Risk

Never blindly trust user-controlled path strings:

```python
user_path = request["filename"]
```

Dangerous concept:

```text
../../secret.txt
```

Safer architecture:

```text
✅ Validate allowed names
✅ Restrict to approved base directory
✅ Resolve paths
✅ Check containment
✅ Avoid passing arbitrary paths to sensitive operations
```

Example concept:

```python
base = Path("uploads").resolve()
candidate = (base / user_filename).resolve()

if base not in candidate.parents:
    raise ValueError("Invalid path")
```

Still validate the filename semantics and application requirements carefully.

---

# 🏗️ 50. Production File Workflow

```python
from pathlib import Path


def read_config(path: Path) -> str:
    """
    📖 Read a UTF-8 config file.
    """

    try:
        return path.read_text(
            encoding="utf-8",
        )

    except FileNotFoundError as error:
        raise RuntimeError(
            f"Config missing: {path}"
        ) from error

    except PermissionError as error:
        raise RuntimeError(
            f"Config inaccessible: {path}"
        ) from error
```

Characteristics:

```text
✅ pathlib
✅ Explicit encoding
✅ Specific exceptions
✅ Exception chaining
✅ Clear boundary
```

---

# 📦 51. Production JSON Workflow

```python
from pathlib import Path
import json


def load_json(path: Path) -> dict:
    try:
        with path.open(
            "r",
            encoding="utf-8",
        ) as file:
            return json.load(file)

    except FileNotFoundError as error:
        raise RuntimeError(
            "JSON file not found"
        ) from error

    except json.JSONDecodeError as error:
        raise RuntimeError(
            "Invalid JSON"
        ) from error
```

Flow:

```text
📁 File
 ↓
📖 Read
 ↓
🧾 JSON parse
 ↓
📦 Python object
```

---

# 🧪 52. File Prediction Practice

### Challenge 1

```python
with open("data.txt", "w", encoding="utf-8") as file:
    file.write("A")
```

Run again:

```python
with open("data.txt", "w", encoding="utf-8") as file:
    file.write("B")
```

What remains?

---

### Challenge 2

```python
with open("data.txt", "w", encoding="utf-8") as file:
    file.write("A")

with open("data.txt", "a", encoding="utf-8") as file:
    file.write("B")
```

What is the final content?

---

### Challenge 3

```python
from pathlib import Path

path = Path("data.txt")

path.write_text(
    "Python",
    encoding="utf-8",
)

print(path.read_text(
    encoding="utf-8"
))
```

---

### Challenge 4

```python
numbers = [1, 2, 3]

with open("data.txt", "w", encoding="utf-8") as file:
    for number in numbers:
        file.write(str(number))
```

What is written?

---

### Challenge 5

```python
with open("data.txt", "rb") as file:
    data = file.read()
```

What type is `data`?

---

# 🧪 53. Complete File Handling Practice

```python
from pathlib import Path
import csv
import json


base = Path("file_demo")
base.mkdir(
    parents=True,
    exist_ok=True,
)


# ✍️ Text write
text_file = base / "hello.txt"

text_file.write_text(
    "🐍 Python\n"
    "📁 File Handling\n",
    encoding="utf-8",
)


# 📖 Text read
text = text_file.read_text(
    encoding="utf-8",
)

print(text)


# 🔄 Line-by-line
with text_file.open(
    "r",
    encoding="utf-8",
) as file:

    for line in file:
        print(f"📄 {line.strip()}")


# 📊 CSV
csv_file = base / "users.csv"

rows = [
    ["name", "age"],
    ["Kaushik", 25],
    ["Alex", 30],
]

with csv_file.open(
    "w",
    newline="",
    encoding="utf-8",
) as file:

    writer = csv.writer(file)
    writer.writerows(rows)


with csv_file.open(
    "r",
    newline="",
    encoding="utf-8",
) as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row)


# 🧾 JSON
json_file = base / "user.json"

user = {
    "name": "Kaushik",
    "age": 25,
    "skills": [
        "Python",
        "React",
    ],
}

with json_file.open(
    "w",
    encoding="utf-8",
) as file:

    json.dump(
        user,
        file,
        indent=2,
        ensure_ascii=False,
    )


with json_file.open(
    "r",
    encoding="utf-8",
) as file:

    loaded_user = json.load(file)

print(loaded_user)


# 💾 Binary
binary_file = base / "data.bin"

binary_file.write_bytes(
    b"Python Binary Data"
)

binary_data = binary_file.read_bytes()

print(binary_data)
```

---

# 🧠 54. File Handling Architecture

```text
                         📁 FILE HANDLING
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
       🛣️ Path              🔓 Open              📦 Format
          │                    │                    │
      pathlib              modes                text/binary
          │                    │                    │
          ▼                    ▼                    ▼
    exists/is_file       read/write/append       JSON/CSV
    glob/rglob           seek/tell               bytes
    mkdir                 with
                               │
                               ▼
                         🛡️ Error Handling
                               │
                    ┌──────────┼──────────┐
                    ▼          ▼          ▼
                 missing    permission   decode
```

---

# 🧠 55. Text File Mental Model

```text
📄 Disk bytes
    ↓
💾 Raw I/O
    ↓
🧵 Text decoding
    ↓
🔤 Python str
```

Write path:

```text
🔤 Python str
    ↓
🧵 Text encoding
    ↓
💾 Bytes
    ↓
📄 Disk
```

---

# 💾 56. Binary File Mental Model

```text
📄 File
 ↓
💾 bytes
 ↓
🐍 Python bytes
```

No text decoding layer is applied by binary mode.

---

# 🎯 57. Mode Decision Guide

```text
Need to read existing text?
        ↓
📖 r

Need to overwrite/create text?
        ↓
✍️ w

Need to append?
        ↓
➕ a

Need create only if absent?
        ↓
🆕 x

Need binary read?
        ↓
💾 rb

Need binary write?
        ↓
💾 wb

Need read + write?
        ↓
🔄 r+ / w+ / a+
```

---

# ⚠️ 58. Common File Handling Mistakes

## ❌ Forgetting encoding

```python
open("data.txt", "r")
```

Prefer explicit encoding for text where portability matters:

```python
open(
    "data.txt",
    "r",
    encoding="utf-8",
)
```

---

## ❌ Using `w` when append is intended

```python
open("log.txt", "w")
```

This can erase previous content.

---

## ❌ Forgetting `with`

Manual cleanup is easier to get wrong.

Prefer:

```python
with open(...) as file:
    ...
```

---

## ❌ Reading huge file completely

Avoid:

```python
data = file.read()
```

for giant files when streaming is sufficient.

Prefer:

```python
for line in file:
    process(line)
```

---

## ❌ Treating binary as text

Image:

```python
open("image.png", "r")
```

❌

Use:

```python
open("image.png", "rb")
```

---

## ❌ Assuming `writelines()` adds newlines

It doesn't.

---

## ❌ Trusting user-provided paths

Validate path boundaries and permissions.

---

## ❌ Partial writes

For important configuration/data files, consider temporary-write + atomic replace.

---

# 🏆 59. File Handling Mastery

Tumhe instantly answer karna chahiye:

```text
❓ File ko read karna?
→ r

❓ Existing file overwrite?
→ w

❓ Existing file ke end mein add?
→ a

❓ File absent ho to hi create?
→ x

❓ Image/video/PDF?
→ binary mode

❓ Large file?
→ stream / chunks

❓ Resource cleanup?
→ with

❓ Portable text?
→ explicit encoding

❓ Structured data?
→ JSON / CSV

❓ Directory path operations?
→ pathlib

❓ Important file replacement?
→ temp + atomic replace
```

---

# 🎯 60. File Handling Checklist

```text
☐ Explain file handling
☐ Understand paths
☐ Relative paths
☐ Absolute paths
☐ pathlib
☐ open()
☐ r mode
☐ w mode
☐ a mode
☐ x mode
☐ + update modes
☐ Text mode
☐ Binary mode
☐ read()
☐ readline()
☐ readlines()
☐ File iteration
☐ write()
☐ writelines()
☐ seek()
☐ tell()
☐ close()
☐ with
☐ Encoding
☐ Unicode errors
☐ bytes
☐ Binary files
☐ File exceptions
☐ Directory operations
☐ exists()
☐ is_file()
☐ is_dir()
☐ mkdir()
☐ iterdir()
☐ glob()
☐ rglob()
☐ read_text()
☐ write_text()
☐ read_bytes()
☐ write_bytes()
☐ CSV
☐ JSON
☐ Serialization
☐ Streaming
☐ Chunking
☐ Buffering
☐ Permissions
☐ Atomic writes
☐ Temporary files
☐ Path security
☐ Production error handling
☐ Prediction practice
```

---

# 🔥 Golden Rules

```text
1️⃣ 📁 File handling = persistent filesystem data interaction.

2️⃣ 🛣️ Prefer pathlib for modern path operations.

3️⃣ 🔓 Use `with` for automatic resource cleanup.

4️⃣ 📖 `r` = read.

5️⃣ ✍️ `w` = write/overwrite.

6️⃣ ➕ `a` = append.

7️⃣ 🆕 `x` = exclusive create.

8️⃣ 💾 `b` = binary mode.

9️⃣ 🔤 Use explicit text encoding when portability matters.

🔟 🧵 Iterate large files instead of loading everything into memory.

1️⃣1️⃣ 🧭 `seek()` moves position; `tell()` reports position.

1️⃣2️⃣ 📚 `writelines()` does not automatically add newlines.

1️⃣3️⃣ 💾 Binary data should be handled with bytes/binary modes.

1️⃣4️⃣ 🛡️ Catch specific filesystem exceptions when you can handle them.

1️⃣5️⃣ 🧾 JSON is good for structured text; CSV is good for tabular data.

1️⃣6️⃣ ⚛️ Important file replacement may benefit from temp + atomic replace.

1️⃣7️⃣ 🔐 Never blindly trust user-controlled filesystem paths.

1️⃣8️⃣ 🏗️ File handling should have clear encoding, cleanup and failure semantics.
```

---

# 🚀 Next

➡️ **17_🧩_Modules**

<div align="center">

### 🐍 Python Language Learning

**File Handling → Modules → Decorators → Context Managers → OOP Deep Dive**

🔥 **Read safely, write intentionally, stream when necessary, and treat the filesystem as an external boundary.**

</div>
