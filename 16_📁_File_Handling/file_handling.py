"""
📁 Python File Handling — Complete Practice
===========================================

Covers:
🧠 File handling basics
🛣️ Relative / absolute paths
🏠 pathlib
🔓 open()
📖 r / rt
✍️ w / wt
➕ a / at
🆕 x
🔄 + update modes
💾 Binary modes
📖 read()
📄 readline()
📚 readlines()
🔄 File iteration
✍️ write()
📚 writelines()
🧭 seek()
📍 tell()
🧹 close()
🧩 with / context manager
🔤 UTF-8 encoding
💾 bytes
🛡️ File exceptions
📁 Directory operations
🔎 exists / is_file / is_dir
🏗️ mkdir
🔄 iterdir
🔍 glob / rglob
📝 Path.read_text/write_text
💾 Path.read_bytes/write_bytes
📊 CSV
🧾 JSON
📦 Serialization
🧵 Streaming
💾 Chunked binary I/O
⚙️ Buffering concepts
🔒 Permissions awareness
⚛️ Atomic writes
🧪 Temporary files
🔐 Path security
🏗️ Production patterns
🧪 Prediction practice
⚠️ Common mistakes
"""

from __future__ import annotations

import csv
import json
import os
import tempfile
from pathlib import Path
from typing import Iterable


# ============================================================
# 🏠 01 — Workspace
# ============================================================

BASE_DIR = Path(__file__).resolve().parent / "file_handling_demo"
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
TEMP_DIR = BASE_DIR / "temp"

for directory in (DATA_DIR, OUTPUT_DIR, TEMP_DIR):
    directory.mkdir(parents=True, exist_ok=True)


print("📁 Python File Handling")
print("=" * 80)
print(f"🏠 BASE_DIR   → {BASE_DIR}")
print(f"📂 DATA_DIR   → {DATA_DIR}")
print(f"📂 OUTPUT_DIR → {OUTPUT_DIR}")


# ============================================================
# 🧠 02 — Paths
# ============================================================

relative_path = Path("data") / "users.txt"
absolute_path = BASE_DIR / relative_path

print("\n🛣️ PATHS")
print(f"🏠 Current working directory → {Path.cwd()}")
print(f"🔹 Relative path            → {relative_path}")
print(f"🔹 Absolute path            → {absolute_path}")
print(f"🔹 Resolved path            → {absolute_path.resolve()}")


# ============================================================
# 🏠 03 — pathlib Basics
# ============================================================

users_file = DATA_DIR / "users.txt"

print("\n🏠 PATHLIB BASICS")
print(f"📄 Name      → {users_file.name}")
print(f"📁 Parent    → {users_file.parent}")
print(f"🧩 Suffix    → {users_file.suffix}")
print(f"📝 Stem      → {users_file.stem}")
print(f"✅ Exists?   → {users_file.exists()}")
print(f"📄 Is file?  → {users_file.is_file()}")
print(f"📂 Is dir?   → {users_file.is_dir()}")


# ============================================================
# ✍️ 04 — Write Text with open(..., "w")
# ============================================================

users_file = DATA_DIR / "users.txt"

with open(
    users_file,
    "w",
    encoding="utf-8",
) as file:
    file.write("Kaushik\n")
    file.write("Alex\n")
    file.write("Sam\n")

print("\n✍️ WRITE MODE")
print(f"✅ Wrote → {users_file}")


# ============================================================
# 📖 05 — Read Text with open(..., "r")
# ============================================================

with open(
    users_file,
    "r",
    encoding="utf-8",
) as file:
    content = file.read()

print("\n📖 READ MODE")
print(content)


# ============================================================
# ➕ 06 — Append Mode
# ============================================================

with open(
    users_file,
    "a",
    encoding="utf-8",
) as file:
    file.write("John\n")

print("➕ APPEND MODE")
print(users_file.read_text(encoding="utf-8"))


# ============================================================
# 🆕 07 — Exclusive Create
# ============================================================

exclusive_file = DATA_DIR / "exclusive.txt"

if exclusive_file.exists():
    exclusive_file.unlink()

try:
    with open(
        exclusive_file,
        "x",
        encoding="utf-8",
    ) as file:
        file.write("🆕 Created only if absent")

    print("🆕 EXCLUSIVE CREATE")
    print("✅ File created")

except FileExistsError:
    print("⚠️ File already exists")


# Demonstrate FileExistsError.
try:
    with open(
        exclusive_file,
        "x",
        encoding="utf-8",
    ) as file:
        file.write("This will not overwrite")

except FileExistsError:
    print("✅ FileExistsError correctly caught")


# ============================================================
# 🔄 08 — Update Modes
# ============================================================

update_file = DATA_DIR / "update.txt"

update_file.write_text(
    "Hello Python",
    encoding="utf-8",
)

with open(
    update_file,
    "r+",
    encoding="utf-8",
) as file:
    existing = file.read()
    print("\n🔄 R+ UPDATE")
    print(f"📖 Existing → {existing}")

    file.seek(0)
    file.write("HELLO")

print(
    f"📤 After r+ → "
    f"{update_file.read_text(encoding='utf-8')}"
)

# w+ truncates first.
with open(
    DATA_DIR / "write_plus.txt",
    "w+",
    encoding="utf-8",
) as file:
    file.write("Writable + readable")
    file.seek(0)
    print(f"🧩 w+ → {file.read()}")

# a+ writes at end; read position initially depends on file state.
append_plus_file = DATA_DIR / "append_plus.txt"
append_plus_file.write_text(
    "A",
    encoding="utf-8",
)

with open(
    append_plus_file,
    "a+",
    encoding="utf-8",
) as file:
    file.write("B")
    file.seek(0)
    print(f"🧩 a+ → {file.read()}")


# ============================================================
# 📄 09 — readline()
# ============================================================

print("\n📄 READLINE")

with open(
    users_file,
    "r",
    encoding="utf-8",
) as file:
    print(f"1️⃣ {file.readline().strip()}")
    print(f"2️⃣ {file.readline().strip()}")


# ============================================================
# 📚 10 — readlines()
# ============================================================

print("\n📚 READLINES")

with open(
    users_file,
    "r",
    encoding="utf-8",
) as file:
    lines = file.readlines()

print(f"📚 Lines → {lines}")


# ============================================================
# 🔄 11 — File Iteration
# ============================================================

print("\n🔄 FILE ITERATION")

with open(
    users_file,
    "r",
    encoding="utf-8",
) as file:
    for line_number, line in enumerate(
        file,
        start=1,
    ):
        print(
            f"📄 Line {line_number} → "
            f"{line.strip()}"
        )


# ============================================================
# ✍️ 12 — writelines()
# ============================================================

skills_file = DATA_DIR / "skills.txt"

skills = [
    "🐍 Python\n",
    "⚛️ React\n",
    "☁️ AWS\n",
]

with open(
    skills_file,
    "w",
    encoding="utf-8",
) as file:
    file.writelines(skills)

print("\n✍️ WRITELINES")
print(
    skills_file.read_text(
        encoding="utf-8",
    )
)


# ============================================================
# 🧭 13 — tell() and seek()
# ============================================================

cursor_file = DATA_DIR / "cursor.txt"

cursor_file.write_text(
    "Python File Handling",
    encoding="utf-8",
)

print("\n🧭 CURSOR")

with open(
    cursor_file,
    "r",
    encoding="utf-8",
) as file:
    print(f"📍 Initial position → {file.tell()}")

    chunk = file.read(6)
    print(f"📖 Read             → {chunk!r}")
    print(f"📍 Position after    → {file.tell()}")

    file.seek(0)
    print(f"🔄 After seek(0)     → {file.tell()}")

    print(f"📖 Full content      → {file.read()}")


# ============================================================
# 🧹 14 — close()
# ============================================================

manual_file = DATA_DIR / "manual_close.txt"

file = open(
    manual_file,
    "w",
    encoding="utf-8",
)

try:
    file.write("Manual cleanup example")
finally:
    file.close()

print("\n🧹 CLOSE")
print(f"✅ Closed? → {file.closed}")


# ============================================================
# 🧩 15 — Context Manager
# ============================================================

context_file = DATA_DIR / "context_manager.txt"

print("\n🧩 CONTEXT MANAGER")

with open(
    context_file,
    "w",
    encoding="utf-8",
) as file:
    file.write(
        "🧹 This file is automatically closed."
    )

print(f"✅ Exists → {context_file.exists()}")


# ============================================================
# 🔤 16 — UTF-8 Encoding
# ============================================================

unicode_file = DATA_DIR / "unicode.txt"

unicode_text = (
    "🐍 Python\n"
    "🇮🇳 India\n"
    "🚀 Production\n"
    "こんにちは\n"
)

unicode_file.write_text(
    unicode_text,
    encoding="utf-8",
)

print("\n🔤 UTF-8")
print(
    unicode_file.read_text(
        encoding="utf-8",
    )
)


# ============================================================
# ⚠️ 17 — Encoding Error Awareness
# ============================================================

print("\n⚠️ ENCODING ERROR AWARENESS")

try:
    with open(
        unicode_file,
        "r",
        encoding="ascii",
    ) as file:
        file.read()

except UnicodeDecodeError as error:
    print(
        f"✅ UnicodeDecodeError caught → {error}"
    )


# ============================================================
# 💾 18 — Binary Write / Read
# ============================================================

binary_file = DATA_DIR / "data.bin"

binary_payload = bytes(
    [0, 1, 2, 3, 255]
)

binary_file.write_bytes(binary_payload)

print("\n💾 BINARY")
print(
    f"📦 Written bytes → "
    f"{binary_file.read_bytes()}"
)

with open(
    binary_file,
    "rb",
) as file:
    binary_data = file.read()

print(f"🔎 Type → {type(binary_data).__name__}")
print(f"📦 Data → {binary_data}")


# ============================================================
# 💾 19 — Binary Copy in Chunks
# ============================================================

source_binary = DATA_DIR / "source.bin"
target_binary = OUTPUT_DIR / "copied.bin"

source_binary.write_bytes(
    bytes(range(100))
)

print("\n💾 CHUNKED BINARY COPY")

with source_binary.open("rb") as source:
    with target_binary.open("wb") as target:

        while chunk := source.read(16):
            target.write(chunk)

print(
    f"✅ Copy successful → "
    f"{target_binary.exists()}"
)

print(
    f"🔍 Same bytes → "
    f"{source_binary.read_bytes() == target_binary.read_bytes()}"
)


# ============================================================
# 🛡️ 20 — File Exceptions
# ============================================================

print("\n🛡️ FILE EXCEPTIONS")

missing_file = DATA_DIR / "missing.txt"

try:
    missing_file.read_text(
        encoding="utf-8",
    )

except FileNotFoundError as error:
    print(
        f"📁 FileNotFoundError → {error}"
    )

except PermissionError as error:
    print(
        f"🔐 PermissionError → {error}"
    )


# ============================================================
# 📁 21 — Directory Operations
# ============================================================

nested_dir = BASE_DIR / "nested" / "logs"

nested_dir.mkdir(
    parents=True,
    exist_ok=True,
)

print("\n📁 DIRECTORY OPERATIONS")
print(f"✅ Created → {nested_dir}")
print(f"📂 Is directory? → {nested_dir.is_dir()}")


# ============================================================
# 🔄 22 — iterdir()
# ============================================================

print("\n🔄 ITERDIR")

for item in DATA_DIR.iterdir():
    kind = (
        "📁 DIR"
        if item.is_dir()
        else "📄 FILE"
    )

    print(f"{kind} → {item.name}")


# ============================================================
# 🔍 23 — glob()
# ============================================================

print("\n🔍 GLOB")

for json_path in DATA_DIR.glob("*.json"):
    print(f"🧾 JSON → {json_path}")


# ============================================================
# 🔎 24 — rglob()
# ============================================================

print("\n🔎 RGLOB")

for text_path in BASE_DIR.rglob("*.txt"):
    print(f"📄 TXT → {text_path.relative_to(BASE_DIR)}")


# ============================================================
# 📝 25 — Path Convenience Methods
# ============================================================

convenience_file = DATA_DIR / "convenience.txt"

convenience_file.write_text(
    "Hello from pathlib",
    encoding="utf-8",
)

read_back = convenience_file.read_text(
    encoding="utf-8",
)

print("\n📝 PATH CONVENIENCE")
print(f"📖 read_text → {read_back}")

binary_convenience = DATA_DIR / "convenience.bin"

binary_convenience.write_bytes(
    b"ABC123"
)

print(
    f"💾 read_bytes → "
    f"{binary_convenience.read_bytes()}"
)


# ============================================================
# 📊 26 — CSV Write
# ============================================================

csv_file = DATA_DIR / "users.csv"

rows = [
    ["name", "age", "active"],
    ["Kaushik", 25, True],
    ["Alex", 30, False],
    ["Sam", 22, True],
]

with csv_file.open(
    "w",
    newline="",
    encoding="utf-8",
) as file:

    writer = csv.writer(file)
    writer.writerows(rows)

print("\n📊 CSV WRITE")
print(f"✅ Created → {csv_file}")


# ============================================================
# 📊 27 — CSV Read
# ============================================================

print("\n📊 CSV READ")

with csv_file.open(
    "r",
    newline="",
    encoding="utf-8",
) as file:

    reader = csv.reader(file)

    for row in reader:
        print(f"📄 {row}")


# ============================================================
# 📊 28 — CSV DictReader / DictWriter
# ============================================================

csv_dict_file = DATA_DIR / "users_dict.csv"

fieldnames = [
    "id",
    "name",
    "age",
]

records = [
    {
        "id": 1,
        "name": "Kaushik",
        "age": 25,
    },
    {
        "id": 2,
        "name": "Alex",
        "age": 30,
    },
]

with csv_dict_file.open(
    "w",
    newline="",
    encoding="utf-8",
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames,
    )

    writer.writeheader()
    writer.writerows(records)

print("\n📊 DICTWRITER")

with csv_dict_file.open(
    "r",
    newline="",
    encoding="utf-8",
) as file:

    reader = csv.DictReader(file)

    for record in reader:
        print(f"👤 {record}")


# ============================================================
# 🧾 29 — JSON Write
# ============================================================

json_file = DATA_DIR / "user.json"

user = {
    "id": 1,
    "name": "Kaushik",
    "age": 25,
    "active": True,
    "skills": [
        "Python",
        "React",
        "AWS",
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

print("\n🧾 JSON WRITE")
print(
    json_file.read_text(
        encoding="utf-8",
    )
)


# ============================================================
# 🧾 30 — JSON Read
# ============================================================

with json_file.open(
    "r",
    encoding="utf-8",
) as file:

    loaded_user = json.load(file)

print("\n🧾 JSON READ")
print(f"📦 loaded_user → {loaded_user}")


# ============================================================
# 🚨 31 — JSON Decode Error
# ============================================================

invalid_json = DATA_DIR / "invalid.json"

invalid_json.write_text(
    '{"name": "Kaushik",',
    encoding="utf-8",
)

print("\n🚨 JSON DECODE ERROR")

try:
    with invalid_json.open(
        "r",
        encoding="utf-8",
    ) as file:
        json.load(file)

except json.JSONDecodeError as error:
    print(
        f"✅ Invalid JSON caught → {error}"
    )


# ============================================================
# 📦 32 — Serialization / Deserialization
# ============================================================

print("\n📦 SERIALIZATION")

serialized = json.dumps(
    user,
    ensure_ascii=False,
)

deserialized = json.loads(
    serialized
)

print(f"🧾 Serialized   → {serialized}")
print(f"📦 Deserialized → {deserialized}")


# ============================================================
# 🧵 33 — Streaming Large Text File
# ============================================================

large_text_file = DATA_DIR / "large.log"

with large_text_file.open(
    "w",
    encoding="utf-8",
) as file:

    for number in range(20):
        file.write(
            f"record={number}, "
            f"message=Hello Python\n"
        )

print("\n🧵 STREAMING")

processed_count = 0

with large_text_file.open(
    "r",
    encoding="utf-8",
) as file:

    for line in file:

        if "record=" in line:
            processed_count += 1

print(
    f"✅ Processed line count → "
    f"{processed_count}"
)


# ============================================================
# 💾 34 — Chunked Text Reading
# ============================================================

print("\n💾 CHUNKED TEXT")

with large_text_file.open(
    "r",
    encoding="utf-8",
) as file:

    while chunk := file.read(50):
        print(f"📦 Chunk → {chunk[:30]!r}...")


# ============================================================
# ⚙️ 35 — Buffering Awareness
# ============================================================

print("\n⚙️ BUFFERING")

print(
    """
🐍 Python I/O stack concept:

🔤 TextIO
   ↓
💾 Buffered I/O
   ↓
🧱 Raw I/O
   ↓
🖥️ Operating System
   ↓
💿 Filesystem
"""
)

print(
    "💡 Defaults are usually fine; customize buffering "
    "when there is a measured reason."
)


# ============================================================
# 🔒 36 — Permission Awareness
# ============================================================

print("\n🔒 PERMISSION AWARENESS")

print(
    "⚠️ PermissionError depends on OS/user/filesystem policy."
)

print(
    f"📄 Current demo file readable → "
    f"{os.access(users_file, os.R_OK)}"
)

print(
    f"✍️ Current demo file writable → "
    f"{os.access(users_file, os.W_OK)}"
)


# ============================================================
# ⚛️ 37 — Atomic Text Write
# ============================================================

def atomic_write_text(
    target: Path,
    content: str,
    *,
    encoding: str = "utf-8",
) -> None:
    """
    ⚛️ Write content to a temporary file in the same directory,
    then replace the target.

    os.replace() provides atomic replacement semantics on
    supported filesystems.
    """

    target.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    file_descriptor, temp_name = tempfile.mkstemp(
        prefix=f".{target.name}.",
        dir=target.parent,
    )

    try:
        temp_path = Path(temp_name)

        with os.fdopen(
            file_descriptor,
            "w",
            encoding=encoding,
        ) as file:
            file.write(content)
            file.flush()
            os.fsync(file.fileno())

        os.replace(
            temp_path,
            target,
        )

    except Exception:
        try:
            os.close(file_descriptor)
        except OSError:
            pass

        try:
            Path(temp_name).unlink(
                missing_ok=True
            )
        except OSError:
            pass

        raise


atomic_file = OUTPUT_DIR / "atomic_config.txt"

atomic_write_text(
    atomic_file,
    "✅ Atomic configuration update\n",
)

print("\n⚛️ ATOMIC WRITE")
print(
    atomic_file.read_text(
        encoding="utf-8",
    )
)


# ============================================================
# 🧪 38 — Temporary Files
# ============================================================

print("\n🧪 TEMPORARY FILE")

with tempfile.NamedTemporaryFile(
    mode="w",
    encoding="utf-8",
    suffix=".txt",
    dir=TEMP_DIR,
) as temp_file:

    temp_file.write(
        "🧪 Temporary data"
    )

    temp_file.flush()
    temp_path = Path(temp_file.name)

    print(f"📄 Temp path → {temp_path}")
    print(
        f"📖 Content → "
        f"{temp_path.read_text(encoding='utf-8')}"
    )

print(
    "🧹 NamedTemporaryFile cleaned up after context "
    "according to its platform/default configuration."
)


# Temporary directory.
print("\n📁 TEMPORARY DIRECTORY")

with tempfile.TemporaryDirectory(
    dir=TEMP_DIR,
) as temp_directory:

    temp_dir = Path(temp_directory)
    demo_path = temp_dir / "demo.txt"

    demo_path.write_text(
        "Temporary directory data",
        encoding="utf-8",
    )

    print(
        f"📂 temp dir → {temp_dir}"
    )
    print(
        f"📄 file → {demo_path.read_text(encoding='utf-8')}"
    )


# ============================================================
# 🔐 39 — Path Security
# ============================================================

def safe_upload_path(
    base_directory: Path,
    user_filename: str,
) -> Path:
    """
    🔐 Resolve user-controlled filename inside a base directory.

    Rejects paths escaping the base directory.
    """

    base = base_directory.resolve()

    candidate = (
        base / user_filename
    ).resolve()

    if candidate != base and base not in candidate.parents:
        raise ValueError(
            "🚨 Invalid path: outside allowed directory"
        )

    return candidate


print("\n🔐 PATH SECURITY")

try:
    safe_path = safe_upload_path(
        DATA_DIR,
        "avatars/user.png",
    )

    print(f"✅ Safe path → {safe_path}")

except ValueError as error:
    print(error)

try:
    unsafe_path = safe_upload_path(
        DATA_DIR,
        "../../secret.txt",
    )

    print(unsafe_path)

except ValueError as error:
    print(
        f"🛡️ Blocked traversal → {error}"
    )


# ============================================================
# 🏗️ 40 — Production Read Helper
# ============================================================

def read_text_file(
    path: Path,
    *,
    encoding: str = "utf-8",
) -> str:
    """
    📖 Production-style read helper with a clear
    error boundary.
    """

    try:
        return path.read_text(
            encoding=encoding,
        )

    except FileNotFoundError as error:
        raise RuntimeError(
            f"📁 Required file missing: {path}"
        ) from error

    except PermissionError as error:
        raise RuntimeError(
            f"🔐 File inaccessible: {path}"
        ) from error


print("\n🏗️ PRODUCTION READ HELPER")

print(
    read_text_file(
        users_file
    )
)


# ============================================================
# 🏗️ 41 — Production JSON Helper
# ============================================================

def load_json(
    path: Path,
) -> dict:
    """
    🧾 Load a JSON object with domain-friendly errors.
    """

    try:
        with path.open(
            "r",
            encoding="utf-8",
        ) as file:
            data = json.load(file)

    except FileNotFoundError as error:
        raise RuntimeError(
            f"📁 JSON file not found: {path}"
        ) from error

    except PermissionError as error:
        raise RuntimeError(
            f"🔐 JSON file inaccessible: {path}"
        ) from error

    except json.JSONDecodeError as error:
        raise RuntimeError(
            f"🚨 Invalid JSON: {path}"
        ) from error

    if not isinstance(data, dict):
        raise RuntimeError(
            f"⚠️ Expected JSON object: {path}"
        )

    return data


print("\n🏗️ PRODUCTION JSON HELPER")

print(
    f"📦 Loaded user → "
    f"{load_json(json_file)}"
)


# ============================================================
# 🏗️ 42 — Production JSON Save
# ============================================================

def save_json_atomic(
    path: Path,
    data: dict,
) -> None:
    """
    ⚛️ Serialize JSON and atomically replace destination.
    """

    serialized = json.dumps(
        data,
        indent=2,
        ensure_ascii=False,
    )

    atomic_write_text(
        path,
        serialized + "\n",
    )


production_json = OUTPUT_DIR / "production.json"

save_json_atomic(
    production_json,
    {
        "service": "DuoDive",
        "version": 1,
        "active": True,
    },
)

print("\n🏗️ ATOMIC JSON SAVE")
print(
    production_json.read_text(
        encoding="utf-8"
    )
)


# ============================================================
# 🧵 43 — Production Streaming Helper
# ============================================================

def iter_nonempty_lines(
    path: Path,
    *,
    encoding: str = "utf-8",
) -> Iterable[str]:
    """
    🧵 Yield non-empty lines lazily.
    """

    with path.open(
        "r",
        encoding=encoding,
    ) as file:

        for line in file:
            cleaned = line.strip()

            if cleaned:
                yield cleaned


print("\n🧵 PRODUCTION STREAMING HELPER")

for line in iter_nonempty_lines(
    large_text_file
):
    print(f"📤 {line}")
    # Keep demo output bounded.
    if line.endswith("record=4, message=Hello Python"):
        break


# ============================================================
# 🧪 44 — File Position Practice
# ============================================================

position_file = DATA_DIR / "position.txt"

position_file.write_text(
    "ABCDEFGHIJ",
    encoding="utf-8",
)

print("\n🧪 FILE POSITION PRACTICE")

with position_file.open(
    "r",
    encoding="utf-8",
) as file:

    print(f"📍 start → {file.tell()}")

    print(f"📖 read(3) → {file.read(3)!r}")
    print(f"📍 now → {file.tell()}")

    file.seek(5)

    print(f"🔄 seek(5) → {file.tell()}")
    print(f"📖 next 2 → {file.read(2)!r}")


# ============================================================
# 🧪 45 — File Mode Prediction
# ============================================================

print("\n🧪 MODE PREDICTION")

prediction_file = DATA_DIR / "prediction.txt"

prediction_file.write_text(
    "A",
    encoding="utf-8",
)

with prediction_file.open(
    "w",
    encoding="utf-8",
) as file:
    file.write("B")

print(
    "1️⃣ w mode overwrote → "
    f"{prediction_file.read_text(encoding='utf-8')!r}"
)

with prediction_file.open(
    "a",
    encoding="utf-8",
) as file:
    file.write("C")

print(
    "2️⃣ a mode appended → "
    f"{prediction_file.read_text(encoding='utf-8')!r}"
)


# ============================================================
# ⚠️ 46 — Common Mistake Awareness
# ============================================================

print("\n⚠️ COMMON FILE MISTAKES")

print("1️⃣ ⚠️ `w` truncates existing content.")
print("2️⃣ ⚠️ `a` appends at the end.")
print("3️⃣ ⚠️ `x` fails if the file already exists.")
print("4️⃣ ⚠️ Binary data needs `rb` / `wb`.")
print("5️⃣ ⚠️ `writelines()` does not add newlines.")
print("6️⃣ ⚠️ Huge files should often be streamed, not fully read.")
print("7️⃣ ⚠️ Use `with` for predictable cleanup.")
print("8️⃣ ⚠️ Explicit text encoding improves portability.")
print("9️⃣ ⚠️ Do not trust user-controlled filesystem paths.")
print("🔟 ⚠️ Important file replacement may need atomic strategy.")


# ============================================================
# 🧠 47 — File Handling Architecture
# ============================================================

print("\n" + "=" * 80)
print("🧠 FILE HANDLING MASTER MODEL")
print("=" * 80)

print(
    """
🛣️ Path
  ↓
🔓 Open
  ↓
📖 Read / ✍️ Write / ➕ Append
  ↓
🧩 Context Manager
  ↓
🧹 Cleanup

Text:
🔤 str → encoding → 💾 bytes → 📄 filesystem

Binary:
💾 bytes ↔ 📄 filesystem

Structured:
📄 file → 🧾 JSON/CSV → 📦 Python data

Large data:
📄 file → 🧵 stream/chunk → ⚙️ process

Critical writes:
📦 serialize → 🧪 temp file → ⚛️ os.replace()

Untrusted filenames:
🔐 validate/resolve → 📁 approved directory
"""
)


# ============================================================
# 🎯 48 — Checklist
# ============================================================

checklist = [
    "🧠 File handling basics",
    "🛣️ Relative paths",
    "🌍 Absolute paths",
    "🏠 pathlib",
    "🔓 open()",
    "📖 r / rt",
    "✍️ w / wt",
    "➕ a / at",
    "🆕 x",
    "🔄 + update modes",
    "💾 Binary modes",
    "📖 read()",
    "📄 readline()",
    "📚 readlines()",
    "🔄 File iteration",
    "✍️ write()",
    "📚 writelines()",
    "🧭 seek()",
    "📍 tell()",
    "🧹 close()",
    "🧩 with",
    "🔤 UTF-8",
    "⚠️ UnicodeDecodeError",
    "💾 bytes",
    "🛡️ File exceptions",
    "📁 mkdir()",
    "🔄 iterdir()",
    "🔍 glob()",
    "🔎 rglob()",
    "📝 read_text()",
    "📝 write_text()",
    "💾 read_bytes()",
    "💾 write_bytes()",
    "📊 CSV",
    "🧾 JSON",
    "📦 Serialization",
    "🧵 Streaming",
    "💾 Chunked I/O",
    "⚙️ Buffering",
    "🔒 Permissions",
    "⚛️ Atomic writes",
    "🧪 Temporary files",
    "🔐 Path security",
    "🏗️ Production helpers",
    "🧪 Prediction",
    "⚠️ Common mistakes",
]

print("\n🎯 FILE HANDLING CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 80)
print("🚀 Python File Handling practice completed successfully!")
print("=" * 80)
print(f"📂 Demo workspace → {BASE_DIR}")
