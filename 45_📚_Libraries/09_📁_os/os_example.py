# ============================================================
# 🐍 PYTHON os MODULE — COMPLETE ALL-IN-ONE
# ============================================================
#
# import os
#
# Topics:
# 1️⃣ Import
# 2️⃣ Operating System Information
# 3️⃣ Current Working Directory
# 4️⃣ Change Directory
# 5️⃣ List Directory
# 6️⃣ Create Directory
# 7️⃣ Create Nested Directories
# 8️⃣ Remove Directory
# 9️⃣ Rename
# 🔟 Environment Variables
# 1️⃣1️⃣ Process Information
# 1️⃣2️⃣ os.path
# 1️⃣3️⃣ File Checks
# 1️⃣4️⃣ Path Manipulation
# 1️⃣5️⃣ Directory Walking
# 1️⃣6️⃣ File Permissions
# 1️⃣7️⃣ File Descriptors
# 1️⃣8️⃣ Process Control
# 1️⃣9️⃣ System Commands
# 2️⃣0️⃣ Practical Examples
#
# ============================================================


import os
import sys


# ============================================================
# 1️⃣ CHECK os MODULE
# ============================================================

print("🐍 os module:", os)


# ============================================================
# 2️⃣ OPERATING SYSTEM NAME
# ============================================================

print("💻 OS name:", os.name)


# ============================================================
# 3️⃣ OPERATING SYSTEM SEPARATOR
# ============================================================

print("📁 Path separator:", os.sep)


# ============================================================
# 4️⃣ PATH LIST SEPARATOR
# ============================================================

print("🧩 PATH separator:", os.pathsep)


# ============================================================
# 5️⃣ LINE SEPARATOR
# ============================================================

print("📝 Line separator:", repr(os.linesep))


# ============================================================
# 6️⃣ CURRENT WORKING DIRECTORY
# ============================================================

current_directory = os.getcwd()

print("📂 Current directory:")
print(current_directory)


# ============================================================
# 7️⃣ CHANGE DIRECTORY
# ============================================================
# WARNING:
# This changes the Python process working directory.

# os.chdir("some_folder")

# Example:
# os.chdir("E:/Projects")

# print(os.getcwd())


# ============================================================
# 8️⃣ LIST CURRENT DIRECTORY
# ============================================================

items = os.listdir()

print("📁 Directory contents:")

for item in items:
    print(item)


# ============================================================
# 9️⃣ LIST SPECIFIC DIRECTORY
# ============================================================

directory = "."

items = os.listdir(directory)

print("📂 Items:", items)


# ============================================================
# 🔟 CREATE DIRECTORY
# ============================================================

folder = "demo_folder"

if not os.path.exists(folder):
    os.mkdir(folder)

print("📁 Folder created:", folder)


# ============================================================
# 1️⃣1️⃣ CREATE NESTED DIRECTORIES
# ============================================================

nested_folder = os.path.join(
    "demo_folder",
    "python",
    "os_module"
)

os.makedirs(
    nested_folder,
    exist_ok=True
)

print(
    "📂 Nested folder:",
    nested_folder
)


# ============================================================
# 1️⃣2️⃣ CHECK DIRECTORY EXISTS
# ============================================================

if os.path.exists(folder):
    print("✅ Folder exists")


# ============================================================
# 1️⃣3️⃣ CHECK IS DIRECTORY
# ============================================================

if os.path.isdir(folder):
    print("📁 It is a directory")


# ============================================================
# 1️⃣4️⃣ REMOVE EMPTY DIRECTORY
# ============================================================

empty_folder = "empty_folder"

os.makedirs(
    empty_folder,
    exist_ok=True
)

if os.path.isdir(empty_folder):
    os.rmdir(empty_folder)

print("🗑️ Empty directory removed")


# ============================================================
# 1️⃣5️⃣ RENAME FILE / FOLDER
# ============================================================

old_name = "demo_folder"

new_name = "demo_folder_renamed"

if os.path.exists(old_name):

    os.rename(
        old_name,
        new_name
    )

print(
    "✏️ Renamed:",
    new_name
)


# ============================================================
# 1️⃣6️⃣ REPLACE / MOVE
# ============================================================

# os.replace(
#     "old.txt",
#     "new.txt"
# )

# Useful when replacement behavior is desired.


# ============================================================
# 1️⃣7️⃣ CHECK FILE EXISTS
# ============================================================

file_name = "example.txt"

if os.path.isfile(file_name):
    print("📄 File exists")
else:
    print("❌ File does not exist")


# ============================================================
# 1️⃣8️⃣ CREATE A FILE USING open()
# ============================================================

file_name = "example.txt"

with open(
    file_name,
    "w",
    encoding="utf-8"
) as file:
    file.write(
        "Hello Python OS module!"
    )

print("📄 File created")


# ============================================================
# 1️⃣9️⃣ FILE SIZE
# ============================================================

size = os.path.getsize(
    file_name
)

print(
    "📏 File size:",
    size,
    "bytes"
)


# ============================================================
# 2️⃣0️⃣ FILE MODIFICATION TIME
# ============================================================

modified_time = os.path.getmtime(
    file_name
)

print(
    "🕐 Modified timestamp:",
    modified_time
)


# ============================================================
# 2️⃣1️⃣ FILE ACCESS TIME
# ============================================================

access_time = os.path.getatime(
    file_name
)

print(
    "🕐 Access timestamp:",
    access_time
)


# ============================================================
# 2️⃣2️⃣ FILE CREATION / METADATA TIME
# ============================================================

creation_time = os.path.getctime(
    file_name
)

print(
    "🕐 Metadata/creation timestamp:",
    creation_time
)


# ============================================================
# 2️⃣3️⃣ FILE STATUS
# ============================================================

status = os.stat(
    file_name
)

print("📊 File stat:")
print(status)


# ============================================================
# 2️⃣4️⃣ STAT COMPONENTS
# ============================================================

print("📏 Size:", status.st_size)
print("👤 UID :", status.st_uid)
print("👥 GID :", status.st_gid)
print("🔐 Mode:", status.st_mode)


# ============================================================
# 2️⃣5️⃣ PATH JOIN
# ============================================================

folder = "projects"
file_name = "main.py"

path = os.path.join(
    folder,
    file_name
)

print(
    "🔗 Joined path:",
    path
)


# ============================================================
# 2️⃣6️⃣ NESTED PATH JOIN
# ============================================================

path = os.path.join(
    "projects",
    "python",
    "app",
    "main.py"
)

print(
    "📁 Nested path:",
    path
)


# ============================================================
# 2️⃣7️⃣ ABSOLUTE PATH
# ============================================================

path = "example.txt"

absolute = os.path.abspath(
    path
)

print(
    "📍 Absolute path:",
    absolute
)


# ============================================================
# 2️⃣8️⃣ REAL PATH
# ============================================================

real = os.path.realpath(
    file_name
)

print(
    "📍 Real path:",
    real
)


# ============================================================
# 2️⃣9️⃣ NORMALIZE PATH
# ============================================================

path = "./projects/../example.txt"

normalized = os.path.normpath(
    path
)

print(
    "🧹 Normalized:",
    normalized
)


# ============================================================
# 3️⃣0️⃣ SPLIT DIRECTORY + FILE
# ============================================================

path = "/projects/python/main.py"

directory, filename = os.path.split(
    path
)

print(
    "📂 Directory:",
    directory
)

print(
    "📄 Filename:",
    filename
)


# ============================================================
# 3️⃣1️⃣ SPLIT EXTENSION
# ============================================================

path = "main.py"

root, extension = os.path.splitext(
    path
)

print(
    "📄 Root:",
    root
)

print(
    "🧩 Extension:",
    extension
)


# ============================================================
# 3️⃣2️⃣ GET DIRECTORY NAME
# ============================================================

path = "/projects/python/main.py"

print(
    "📂 dirname:",
    os.path.dirname(path)
)


# ============================================================
# 3️⃣3️⃣ GET BASE NAME
# ============================================================

print(
    "📄 basename:",
    os.path.basename(path)
)


# ============================================================
# 3️⃣4️⃣ COMMON PREFIX
# ============================================================

path1 = "/projects/python/app"
path2 = "/projects/python/api"

print(
    "📌 Common prefix:",
    os.path.commonprefix(
        [path1, path2]
    )
)


# ============================================================
# 3️⃣5️⃣ COMMON PATH
# ============================================================

print(
    "📌 Common path:",
    os.path.commonpath(
        [path1, path2]
    )
)


# ============================================================
# 3️⃣6️⃣ CHECK ABSOLUTE PATH
# ============================================================

path = "/projects/python"

print(
    "📍 Is absolute:",
    os.path.isabs(path)
)


# ============================================================
# 3️⃣7️⃣ CHECK PATH EXISTS
# ============================================================

print(
    "🔎 Exists:",
    os.path.exists(
        file_name
    )
)


# ============================================================
# 3️⃣8️⃣ CHECK IS FILE
# ============================================================

print(
    "📄 Is file:",
    os.path.isfile(
        file_name
    )
)


# ============================================================
# 3️⃣9️⃣ CHECK IS DIRECTORY
# ============================================================

print(
    "📁 Is directory:",
    os.path.isdir(
        "."
    )
)


# ============================================================
# 4️⃣0️⃣ CHECK SAME FILE
# ============================================================

print(
    "🔍 Same file:",
    os.path.samefile(
        file_name,
        file_name
    )
)


# ============================================================
# 4️⃣1️⃣ CHECK ACCESS — EXISTS
# ============================================================

print(
    "🔎 Exists:",
    os.access(
        file_name,
        os.F_OK
    )
)


# ============================================================
# 4️⃣2️⃣ CHECK READ PERMISSION
# ============================================================

print(
    "📖 Readable:",
    os.access(
        file_name,
        os.R_OK
    )
)


# ============================================================
# 4️⃣3️⃣ CHECK WRITE PERMISSION
# ============================================================

print(
    "✍️ Writable:",
    os.access(
        file_name,
        os.W_OK
    )
)


# ============================================================
# 4️⃣4️⃣ CHECK EXECUTE PERMISSION
# ============================================================

print(
    "⚙️ Executable:",
    os.access(
        file_name,
        os.X_OK
    )
)


# ============================================================
# 4️⃣5️⃣ ENVIRONMENT VARIABLES
# ============================================================

print(
    "🌍 PATH:",
    os.environ.get("PATH")
)


# ============================================================
# 4️⃣6️⃣ READ ENV VARIABLE
# ============================================================

username = os.environ.get(
    "USERNAME"
)

print(
    "👤 System user:",
    username
)


# ============================================================
# 4️⃣7️⃣ ENV VARIABLE WITH DEFAULT
# ============================================================

environment = os.environ.get(
    "APP_ENV",
    "development"
)

print(
    "🚀 Environment:",
    environment
)


# ============================================================
# 4️⃣8️⃣ SET ENVIRONMENT VARIABLE
# ============================================================

os.environ["MY_APP"] = "DuoDive"

print(
    "📦 MY_APP:",
    os.environ["MY_APP"]
)


# ============================================================
# 4️⃣9️⃣ REMOVE ENVIRONMENT VARIABLE
# ============================================================

os.environ.pop(
    "MY_APP",
    None
)

print(
    "🗑️ MY_APP removed"
)


# ============================================================
# 5️⃣0️⃣ GET ALL ENV VARIABLES
# ============================================================

for key, value in os.environ.items():

    print(
        f"{key} = {value}"
    )


# ============================================================
# 5️⃣1️⃣ PROCESS ID
# ============================================================

print(
    "🆔 Process ID:",
    os.getpid()
)


# ============================================================
# 5️⃣2️⃣ PARENT PROCESS ID
# ============================================================

print(
    "👨 Parent PID:",
    os.getppid()
)


# ============================================================
# 5️⃣3️⃣ CPU COUNT
# ============================================================

print(
    "🧠 CPU count:",
    os.cpu_count()
)


# ============================================================
# 5️⃣4️⃣ GET LOGIN USER
# ============================================================

try:

    print(
        "👤 Login user:",
        os.getlogin()
    )

except OSError:

    print(
        "⚠️ os.getlogin() unavailable"
    )


# ============================================================
# 5️⃣5️⃣ SYSTEM LOAD — UNIX-LIKE SYSTEMS
# ============================================================

get_loadavg = getattr(
    os,
    "getloadavg",
    None
)

if callable(get_loadavg):

    print(
        "📊 Load average:",
        get_loadavg()
    )


# ============================================================
# 5️⃣6️⃣ FILE PERMISSIONS — chmod()
# ============================================================

# Platform-dependent example.
# Be careful when using permission changes.

if hasattr(
    os,
    "chmod"
):

    # os.chmod(
    #     file_name,
    #     0o644
    # )

    print(
        "🔐 chmod() available"
    )


# ============================================================
# 5️⃣7️⃣ UMASK
# ============================================================

if hasattr(
    os,
    "umask"
):

    current_umask = os.umask(0)

    os.umask(
        current_umask
    )

    print(
        "🔐 Current umask:",
        oct(current_umask)
    )


# ============================================================
# 5️⃣8️⃣ os.walk()
# ============================================================

root_folder = "."

for root, directories, files in os.walk(
    root_folder
):

    print(
        "\n📂 Root:",
        root
    )

    print(
        "📁 Directories:",
        directories
    )

    print(
        "📄 Files:",
        files
    )


# ============================================================
# 5️⃣9️⃣ FIND ALL PYTHON FILES
# ============================================================

for root, directories, files in os.walk(
    "."
):

    for file in files:

        if file.endswith(".py"):

            full_path = os.path.join(
                root,
                file
            )

            print(
                "🐍 Python file:",
                full_path
            )


# ============================================================
# 6️⃣0️⃣ FIND ALL FILES
# ============================================================

all_files = []

for root, directories, files in os.walk(
    "."
):

    for file in files:

        all_files.append(
            os.path.join(
                root,
                file
            )
        )

print(
    "📄 Total files:",
    len(all_files)
)


# ============================================================
# 6️⃣1️⃣ FIND FILES BY EXTENSION
# ============================================================

extension = ".txt"

for root, directories, files in os.walk(
    "."
):

    for file in files:

        if file.endswith(
            extension
        ):

            print(
                "📝 Text file:",
                os.path.join(
                    root,
                    file
                )
            )


# ============================================================
# 6️⃣2️⃣ DIRECTORY SCANNING
# ============================================================
# scandir() gives richer directory-entry objects.

with os.scandir(".") as entries:

    for entry in entries:

        print(
            "📦",
            entry.name
        )

        if entry.is_file():
            print("   📄 File")

        elif entry.is_dir():
            print("   📁 Directory")


# ============================================================
# 6️⃣3️⃣ SCANDIR FILE SIZE
# ============================================================

with os.scandir(".") as entries:

    for entry in entries:

        if entry.is_file():

            size = entry.stat().st_size

            print(
                f"📄 {entry.name}: {size} bytes"
            )


# ============================================================
# 6️⃣4️⃣ GET FILE DESCRIPTOR
# ============================================================

file_name = "example.txt"

file_descriptor = os.open(
    file_name,
    os.O_RDONLY
)

print(
    "🔢 File descriptor:",
    file_descriptor
)

os.close(
    file_descriptor
)


# ============================================================
# 6️⃣5️⃣ LOW-LEVEL FILE READ
# ============================================================

file_descriptor = os.open(
    file_name,
    os.O_RDONLY
)

data = os.read(
    file_descriptor,
    100
)

os.close(
    file_descriptor
)

print(
    "📖 Raw bytes:",
    data
)


# ============================================================
# 6️⃣6️⃣ LOW-LEVEL FILE WRITE
# ============================================================

low_level_file = "low_level.txt"

fd = os.open(
    low_level_file,
    os.O_WRONLY |
    os.O_CREAT |
    os.O_TRUNC,
    0o644
)

os.write(
    fd,
    b"Hello from os.write()!"
)

os.close(fd)

print(
    "✍️ Low-level file written"
)


# ============================================================
# 6️⃣7️⃣ DUPLICATE FILE DESCRIPTOR
# ============================================================

fd = os.open(
    file_name,
    os.O_RDONLY
)

duplicate_fd = os.dup(fd)

print(
    "🔢 Original FD:",
    fd
)

print(
    "🔢 Duplicate FD:",
    duplicate_fd
)

os.close(fd)
os.close(duplicate_fd)


# ============================================================
# 6️⃣8️⃣ TERMINAL FILE DESCRIPTORS
# ============================================================

print(
    "📥 stdin FD:",
    sys.stdin.fileno()
)

print(
    "📤 stdout FD:",
    sys.stdout.fileno()
)

print(
    "📛 stderr FD:",
    sys.stderr.fileno()
)


# ============================================================
# 6️⃣9️⃣ ENVIRONMENT + CONFIG
# ============================================================

app_env = os.environ.get(
    "APP_ENV",
    "development"
)

database_url = os.environ.get(
    "DATABASE_URL",
    "mongodb://localhost:27017"
)

print(
    "🚀 APP_ENV:",
    app_env
)

print(
    "🗄️ DATABASE_URL:",
    database_url
)


# ============================================================
# 7️⃣0️⃣ PATH SEPARATOR SAFE PROGRAMMING
# ============================================================

base = "uploads"

user_id = "123"

filename = "profile.png"

profile_path = os.path.join(
    base,
    user_id,
    filename
)

print(
    "📁 Profile path:",
    profile_path
)


# ============================================================
# 7️⃣1️⃣ UPLOAD DIRECTORY
# ============================================================

upload_directory = os.path.join(
    "storage",
    "uploads"
)

os.makedirs(
    upload_directory,
    exist_ok=True
)

print(
    "📦 Upload directory ready:",
    upload_directory
)


# ============================================================
# 7️⃣2️⃣ USER-SPECIFIC DIRECTORY
# ============================================================

user_id = "user_123"

user_directory = os.path.join(
    upload_directory,
    user_id
)

os.makedirs(
    user_directory,
    exist_ok=True
)

print(
    "👤 User directory:",
    user_directory
)


# ============================================================
# 7️⃣3️⃣ TEMP-STYLE DIRECTORY
# ============================================================

temp_directory = os.path.join(
    ".",
    "temp"
)

os.makedirs(
    temp_directory,
    exist_ok=True
)

print(
    "🧹 Temp directory:",
    temp_directory
)


# ============================================================
# 7️⃣4️⃣ DELETE FILE
# ============================================================

delete_file = "delete_me.txt"

with open(
    delete_file,
    "w",
    encoding="utf-8"
) as file:
    file.write(
        "Temporary file"
    )

if os.path.isfile(
    delete_file
):

    os.remove(
        delete_file
    )

print(
    "🗑️ File deleted"
)


# ============================================================
# 7️⃣5️⃣ REMOVE FILE WITH unlink()
# ============================================================

another_file = "another.txt"

with open(
    another_file,
    "w",
    encoding="utf-8"
) as file:
    file.write("Hello")

if os.path.exists(
    another_file
):

    os.unlink(
        another_file
    )

print(
    "🗑️ unlink() completed"
)


# ============================================================
# 7️⃣6️⃣ RENAME FILE
# ============================================================

source = "old_name.txt"
target = "new_name.txt"

with open(
    source,
    "w",
    encoding="utf-8"
) as file:
    file.write(
        "Rename example"
    )

os.rename(
    source,
    target
)

print(
    "✏️ File renamed"
)


# ============================================================
# 7️⃣7️⃣ REPLACE FILE
# ============================================================

source = "source.txt"
target = "target.txt"

with open(
    source,
    "w",
    encoding="utf-8"
) as file:
    file.write("New content")

os.replace(
    source,
    target
)

print(
    "🔄 File replaced"
)


# ============================================================
# 7️⃣8️⃣ EXECUTE SYSTEM COMMAND
# ============================================================

# Cross-platform command example.

if os.name == "nt":

    command = "echo Hello from Windows"

else:

    command = "echo Hello from Unix"

exit_code = os.system(
    command
)

print(
    "💻 Exit code:",
    exit_code
)


# ============================================================
# 7️⃣9️⃣ GET SYSTEM ENVIRONMENT
# ============================================================

print(
    "🌍 HOME:",
    os.environ.get("HOME")
)

print(
    "🌍 USERPROFILE:",
    os.environ.get("USERPROFILE")
)


# ============================================================
# 8️⃣0️⃣ DIRECTORY SIZE CALCULATION
# ============================================================

folder = "."

total_size = 0

for root, directories, files in os.walk(
    folder
):

    for file in files:

        path = os.path.join(
            root,
            file
        )

        try:

            total_size += os.path.getsize(
                path
            )

        except OSError:

            pass

print(
    "📦 Total directory size:",
    total_size,
    "bytes"
)


# ============================================================
# 8️⃣1️⃣ CONVERT BYTES TO MB
# ============================================================

mb = total_size / (
    1024 * 1024
)

print(
    f"📦 Size: {mb:.2f} MB"
)


# ============================================================
# 8️⃣2️⃣ FIND LARGEST FILE
# ============================================================

largest_file = None
largest_size = 0

for root, directories, files in os.walk(
    "."
):

    for file in files:

        path = os.path.join(
            root,
            file
        )

        try:

            size = os.path.getsize(
                path
            )

            if size > largest_size:

                largest_size = size
                largest_file = path

        except OSError:

            pass

print(
    "🏆 Largest file:",
    largest_file
)

print(
    "📏 Size:",
    largest_size
)


# ============================================================
# 8️⃣3️⃣ COUNT FILES BY EXTENSION
# ============================================================

extension_counts = {}

for root, directories, files in os.walk(
    "."
):

    for file in files:

        _, extension = os.path.splitext(
            file
        )

        extension = extension.lower()

        extension_counts[extension] = (
            extension_counts.get(
                extension,
                0
            ) + 1
        )

print(
    "📊 Extension counts:",
    extension_counts
)


# ============================================================
# 8️⃣4️⃣ HIDDEN FILE CHECK
# ============================================================

def is_hidden(path):

    name = os.path.basename(
        path
    )

    if os.name == "nt":

        try:

            import ctypes

            attributes = ctypes.windll.kernel32.GetFileAttributesW(
                path
            )

            if attributes == -1:
                return False

            return bool(
                attributes & 2
            )

        except Exception:

            return name.startswith(".")

    return name.startswith(".")


print(
    "👻 Is hidden:",
    is_hidden(file_name)
)


# ============================================================
# 8️⃣5️⃣ TEMP DIRECTORY LOCATION
# ============================================================
# os module exposes environment/system-level info,
# but tempfile is the dedicated module for temp files.

temp_dir = os.environ.get(
    "TEMP"
)

if temp_dir is None:

    temp_dir = os.environ.get(
        "TMPDIR"
    )

print(
    "🧹 Temp-like environment path:",
    temp_dir
)


# ============================================================
# 8️⃣6️⃣ SYSTEM ERROR
# ============================================================

try:

    os.listdir(
        "this_folder_does_not_exist"
    )

except OSError as error:

    print(
        "❌ OS error:",
        error
    )


# ============================================================
# 8️⃣7️⃣ FILE NOT FOUND ERROR
# ============================================================

try:

    os.remove(
        "does_not_exist.txt"
    )

except FileNotFoundError:

    print(
        "❌ File not found"
    )


# ============================================================
# 8️⃣8️⃣ PERMISSION ERROR
# ============================================================

try:

    with open(
        file_name,
        "r",
        encoding="utf-8"
    ) as file:

        content = file.read()

        print(
            "📖 Content:",
            content
        )

except PermissionError:

    print(
        "🔐 Permission denied"
    )


# ============================================================
# 8️⃣9️⃣ SAFE DELETE FUNCTION
# ============================================================

def safe_delete(path):

    if os.path.isfile(path):

        os.remove(path)

        return True

    return False


temporary = "temporary_file.txt"

with open(
    temporary,
    "w",
    encoding="utf-8"
) as file:
    file.write("temporary")

print(
    "🗑️ Deleted:",
    safe_delete(temporary)
)


# ============================================================
# 9️⃣0️⃣ SAFE DIRECTORY CREATION FUNCTION
# ============================================================

def ensure_directory(path):

    os.makedirs(
        path,
        exist_ok=True
    )

    return os.path.isdir(path)


print(
    "📁 Ready:",
    ensure_directory(
        os.path.join(
            "storage",
            "images"
        )
    )
)


# ============================================================
# 9️⃣1️⃣ FILE INFORMATION FUNCTION
# ============================================================

def file_info(path):

    if not os.path.exists(path):

        return None

    stat = os.stat(path)

    return {
        "path": os.path.abspath(path),
        "name": os.path.basename(path),
        "size": stat.st_size,
        "is_file": os.path.isfile(path),
        "is_directory": os.path.isdir(path),
        "extension": os.path.splitext(path)[1],
    }


print(
    "📊 File info:",
    file_info(file_name)
)


# ============================================================
# 9️⃣2️⃣ LIST ONLY DIRECTORIES
# ============================================================

directories = []

for item in os.listdir("."):

    if os.path.isdir(item):

        directories.append(item)

print(
    "📁 Directories:",
    directories
)


# ============================================================
# 9️⃣3️⃣ LIST ONLY FILES
# ============================================================

files = []

for item in os.listdir("."):

    if os.path.isfile(item):

        files.append(item)

print(
    "📄 Files:",
    files
)


# ============================================================
# 9️⃣4️⃣ FILE EXTENSION FILTER
# ============================================================

python_files = [
    file
    for file in os.listdir(".")
    if file.endswith(".py")
]

print(
    "🐍 Python files:",
    python_files
)


# ============================================================
# 9️⃣5️⃣ HOME DIRECTORY
# ============================================================

home = os.path.expanduser(
    "~"
)

print(
    "🏠 Home:",
    home
)


# ============================================================
# 9️⃣6️⃣ EXPAND ENVIRONMENT PATH
# ============================================================

path = os.path.expandvars(
    "$HOME/project"
)

print(
    "🌍 Expanded path:",
    path
)


# ============================================================
# 9️⃣7️⃣ ABSOLUTE USER PATH
# ============================================================

user_file = os.path.join(
    "~",
    "example.txt"
)

expanded = os.path.expanduser(
    user_file
)

print(
    "📍 Expanded user path:",
    expanded
)


# ============================================================
# 9️⃣8️⃣ RELATIVE PATH
# ============================================================

path = os.path.abspath(
    file_name
)

relative = os.path.relpath(
    path
)

print(
    "📍 Relative path:",
    relative
)


# ============================================================
# 9️⃣9️⃣ RELATIVE PATH FROM BASE
# ============================================================

base = os.getcwd()
target = os.path.abspath(
    file_name
)

relative = os.path.relpath(
    target,
    base
)

print(
    "📍 Relative from base:",
    relative
)


# ============================================================
# 🔟0️⃣ FINAL REAL-WORLD BACKEND FILE STORAGE
# ============================================================

BASE_DIR = os.getcwd()

STORAGE_DIR = os.path.join(
    BASE_DIR,
    "storage"
)

UPLOADS_DIR = os.path.join(
    STORAGE_DIR,
    "uploads"
)

MEDIA_DIR = os.path.join(
    STORAGE_DIR,
    "media"
)

os.makedirs(
    UPLOADS_DIR,
    exist_ok=True
)

os.makedirs(
    MEDIA_DIR,
    exist_ok=True
)


user_id = "user_123"

USER_MEDIA_DIR = os.path.join(
    MEDIA_DIR,
    user_id
)

os.makedirs(
    USER_MEDIA_DIR,
    exist_ok=True
)


file_name = "profile.png"

file_path = os.path.join(
    USER_MEDIA_DIR,
    file_name
)

print("🚀 BASE_DIR:", BASE_DIR)
print("📦 STORAGE:", STORAGE_DIR)
print("📤 UPLOADS:", UPLOADS_DIR)
print("🖼️ USER MEDIA:", USER_MEDIA_DIR)
print("📄 FILE PATH:", file_path)


# ============================================================
# 🧠 os MODULE CHEAT SHEET
# ============================================================

"""
🐍 PYTHON os MODULE
===================


💻 OS INFORMATION
-----------------

os.name
    → operating-system family

os.sep
    → path separator

os.pathsep
    → PATH variable separator

os.linesep
    → line separator


📂 DIRECTORY
------------

os.getcwd()
    → current working directory

os.chdir(path)
    → change working directory

os.listdir(path)
    → list directory

os.mkdir(path)
    → create one directory

os.makedirs(path)
    → create nested directories

os.rmdir(path)
    → remove EMPTY directory


✏️ FILE / DIRECTORY OPERATIONS
-------------------------------

os.rename(src, dst)
    → rename / move

os.replace(src, dst)
    → replace / rename

os.remove(path)
    → remove file

os.unlink(path)
    → remove file


📊 FILE INFORMATION
--------------------

os.stat(path)
    → metadata

os.path.getsize(path)
    → file size

os.path.getmtime(path)
    → modification timestamp

os.path.getatime(path)
    → access timestamp

os.path.getctime(path)
    → platform-dependent metadata/creation timestamp


🔗 PATH OPERATIONS
------------------

os.path.join()

os.path.abspath()

os.path.realpath()

os.path.normpath()

os.path.dirname()

os.path.basename()

os.path.splitext()

os.path.relpath()

os.path.commonprefix()

os.path.commonpath()

os.path.expanduser()

os.path.expandvars()


🔍 PATH CHECKS
--------------

os.path.exists()

os.path.isfile()

os.path.isdir()

os.path.isabs()

os.path.samefile()


🔐 ACCESS / PERMISSIONS
-----------------------

os.access(path, os.F_OK)
os.access(path, os.R_OK)
os.access(path, os.W_OK)
os.access(path, os.X_OK)

os.chmod()


🌍 ENVIRONMENT
--------------

os.environ

os.environ.get()

os.environ["KEY"] = "value"

os.environ.pop()


👤 PROCESS
----------

os.getpid()

os.getppid()

os.cpu_count()

os.getlogin()


📊 SYSTEM
---------

os.getloadavg()
    → availability depends on platform


🚶 DIRECTORY WALKING
--------------------

os.walk(path)

    → recursively walks:
      root
      directories
      files


⚡ FASTER DIRECTORY SCANNING
----------------------------

os.scandir(path)

    → returns DirEntry objects


🔢 FILE DESCRIPTORS
-------------------

os.open()

os.read()

os.write()

os.close()

os.dup()


💻 SYSTEM COMMAND
-----------------

os.system(command)


🧱 STRUCTURE

                🐍 os
                  │
       ┌──────────┼──────────┐
       ↓          ↓          ↓
     📂 Files    🌍 Env     👤 Process
       │          │          │
       ↓          ↓          ↓
   os.path()   environ    getpid()
       │
       ↓
   📁 Directory
       │
   ┌───┼──────────────┐
   ↓   ↓              ↓
 mkdir list          walk
   │
   ↓
 📄 File
   │
 ┌─┼───────────┐
 ↓ ↓           ↓
stat size     remove
   │
   ↓
 🔗 Path manipulation


🔥 MOST IMPORTANT

os.getcwd()
    → "Main abhi kis folder mein hoon?"

os.listdir()
    → "Is folder ke andar kya hai?"

os.makedirs()
    → "Folder structure banao."

os.path.join()
    → "Paths safely combine karo."

os.path.exists()
    → "Ye path exist karta hai?"

os.path.isfile()
    → "Ye file hai?"

os.path.isdir()
    → "Ye folder hai?"

os.walk()
    → "Poore folder tree ko recursively scan karo."

os.environ
    → "Environment variables access karo."

os.getpid()
    → "Current process ka PID kya hai?"


⚠️ IMPORTANT
-------------

1️⃣ os is platform-dependent in some operations.

2️⃣ os.path.join() is preferred over manually writing
   "/" or "\" in paths.

3️⃣ os.remove() removes FILES, not directories.

4️⃣ os.rmdir() only removes EMPTY directories.

5️⃣ shutil is often better for advanced file/folder
   copying and moving.

6️⃣ pathlib is often cleaner for modern path handling.

7️⃣ tempfile is the dedicated module for secure
   temporary files/directories.

8️⃣ subprocess is preferred over os.system()
   for advanced external-process execution.

9️⃣ Environment variables set with os.environ affect
   the CURRENT PROCESS and usually child processes.

🔟 os.environ should NOT be used for storing secrets
   as ordinary application data.

🚀 REAL-WORLD USES

📁 Upload storage
🖼️ Images/media
📂 Project folders
📝 Logs
🌍 Environment config
🔐 Permissions
🧹 Cleanup
📊 File scanning
🗄️ Backup scripts
⚙️ DevOps scripts
🚀 Backend storage
"""