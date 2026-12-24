"""
🐍 Python `pathlib` Library — Complete One-File Master Lab

Run:
    python pathlib_library.py

Covers:
- Path basics
- Path components
- parent / name / stem / suffix / suffixes
- absolute / relative / resolve
- exists / is_file / is_dir / is_symlink
- cwd / home
- joinpath and `/`
- read_text / write_text
- read_bytes / write_bytes
- mkdir / touch
- iterdir
- glob / rglob
- match
- rename / replace
- copy / move / delete
- stat / metadata
- with_name / with_stem / with_suffix
- relative_to
- anchor / drive / root
- parts
- PurePath classes
- PosixPath / WindowsPath notes
- os.fspath
- open()
- path safety patterns
- extension handling
- file discovery
- project layout patterns
- production examples
- output prediction
- common mistakes
"""

from __future__ import annotations

from pathlib import Path, PurePath, PurePosixPath, PureWindowsPath
import ast
import os
import tempfile
import shutil
import stat
from datetime import datetime


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def show(label: str, value: object) -> None:
    print(f"{label:<42} → {value!r}")


def attempt(label: str, fn) -> None:
    try:
        show(label, fn())
    except Exception as exc:
        print(
            f"{label:<42} → "
            f"{type(exc).__name__}: {exc}"
        )


# ============================================================
# 01. PATH BASICS
# ============================================================

def path_basics_demo() -> None:
    section("01 📁 Path Basics")

    path = Path("project/data/users.json")

    show("path", path)
    show("type", type(path).__name__)
    show("string form", str(path))
    show("repr", repr(path))


# ============================================================
# 02. PATH COMPONENTS
# ============================================================

def components_demo() -> None:
    section("02 🧩 Path Components")

    path = Path("project/data/users.json")

    show("path", path)
    show("name", path.name)
    show("stem", path.stem)
    show("suffix", path.suffix)
    show("suffixes", path.suffixes)
    show("parent", path.parent)
    show("parents", list(path.parents))


# ============================================================
# 03. PARTS
# ============================================================

def parts_demo() -> None:
    section("03 🧱 parts")

    path = Path("project/data/users.json")

    show("parts", path.parts)

    for index, part in enumerate(path.parts):
        print(f"part[{index}] → {part!r}")


# ============================================================
# 04. ROOT / ANCHOR / DRIVE
# ============================================================

def root_demo() -> None:
    section("04 🌳 root / anchor / drive")

    relative = Path("project/data/file.txt")
    absolute = Path.cwd() / "project" / "data" / "file.txt"

    show("relative", relative)
    show("relative anchor", relative.anchor)
    show("relative root", relative.root)
    show("relative drive", relative.drive)

    show("absolute", absolute)
    show("absolute anchor", absolute.anchor)
    show("absolute root", absolute.root)
    show("absolute drive", absolute.drive)


# ============================================================
# 05. CURRENT WORKING DIRECTORY
# ============================================================

def cwd_demo() -> None:
    section("05 📍 Current Working Directory")

    cwd = Path.cwd()

    show("cwd", cwd)
    show("cwd exists", cwd.exists())
    show("cwd is_dir", cwd.is_dir())


# ============================================================
# 06. HOME DIRECTORY
# ============================================================

def home_demo() -> None:
    section("06 🏠 Home Directory")

    home = Path.home()

    show("home", home)
    show("home exists", home.exists())
    show("home is_dir", home.is_dir())


# ============================================================
# 07. JOINPATH
# ============================================================

def join_demo() -> None:
    section("07 🔗 joinpath()")

    root = Path("project")

    data = root.joinpath("data")
    users = data.joinpath("users.json")

    show("root", root)
    show("data", data)
    show("users", users)


# ============================================================
# 08. `/` OPERATOR
# ============================================================

def slash_join_demo() -> None:
    section("08 ➗ `/` Path Join Operator")

    root = Path("project")

    path = root / "data" / "users" / "users.json"

    show("root", root)
    show("joined", path)


# ============================================================
# 09. ABSOLUTE / RESOLVE
# ============================================================

def resolve_demo() -> None:
    section("09 🧭 absolute() / resolve()")

    relative = Path("data/../data/users.json")

    show("relative", relative)
    show("absolute", relative.absolute())
    show("resolve", relative.resolve())


# ============================================================
# 10. EXISTENCE
# ============================================================

def existence_demo() -> None:
    section("10 ✅ exists()")

    cwd = Path.cwd()

    values = [
        cwd,
        cwd / "definitely_missing_12345.txt",
    ]

    for path in values:
        print(
            f"{path} → exists={path.exists()}"
        )


# ============================================================
# 11. FILE / DIRECTORY CHECKS
# ============================================================

def type_checks_demo() -> None:
    section("11 📄 is_file() / is_dir() / is_symlink()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)
        file_path = root / "example.txt"
        directory_path = root / "folder"

        file_path.write_text(
            "hello",
            encoding="utf-8",
        )
        directory_path.mkdir()

        show("file is_file", file_path.is_file())
        show("file is_dir", file_path.is_dir())
        show("dir is_file", directory_path.is_file())
        show("dir is_dir", directory_path.is_dir())
        show("file is_symlink", file_path.is_symlink())


# ============================================================
# 12. MKDIR
# ============================================================

def mkdir_demo() -> None:
    section("12 📂 mkdir()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        nested = (
            root
            / "project"
            / "data"
            / "processed"
        )

        nested.mkdir(
            parents=True,
            exist_ok=True,
        )

        show("nested path", nested)
        show("exists", nested.exists())
        show("is_dir", nested.is_dir())


# ============================================================
# 13. TOUCH
# ============================================================

def touch_demo() -> None:
    section("13 📝 touch()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)
        file_path = root / "new.txt"

        file_path.touch()

        show("path", file_path)
        show("exists", file_path.exists())
        show("size", file_path.stat().st_size)


# ============================================================
# 14. WRITE_TEXT
# ============================================================

def write_text_demo() -> None:
    section("14 ✍️ write_text()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)
        file_path = root / "message.txt"

        content = "Hello from pathlib!\nSecond line."

        chars_written = file_path.write_text(
            content,
            encoding="utf-8",
        )

        show("path", file_path)
        show("characters written", chars_written)
        show("read back", file_path.read_text(encoding="utf-8"))


# ============================================================
# 15. READ_TEXT
# ============================================================

def read_text_demo() -> None:
    section("15 📖 read_text()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        file_path = (
            Path(temp_dir)
            / "notes.txt"
        )

        file_path.write_text(
            "alpha\nbeta\ngamma",
            encoding="utf-8",
        )

        content = file_path.read_text(
            encoding="utf-8"
        )

        show("content", content)


# ============================================================
# 16. WRITE BYTES
# ============================================================

def bytes_demo() -> None:
    section("16 🧱 read_bytes() / write_bytes()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        file_path = (
            Path(temp_dir)
            / "binary.bin"
        )

        data = bytes([0, 1, 2, 3, 255])

        written = file_path.write_bytes(data)
        restored = file_path.read_bytes()

        show("bytes written", written)
        show("restored", restored)
        show("equal", restored == data)


# ============================================================
# 17. OPEN
# ============================================================

def open_demo() -> None:
    section("17 🔓 Path.open()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        file_path = (
            Path(temp_dir)
            / "log.txt"
        )

        with file_path.open(
            "w",
            encoding="utf-8",
        ) as handle:
            handle.write("line one\n")
            handle.write("line two\n")

        with file_path.open(
            "r",
            encoding="utf-8",
        ) as handle:
            content = handle.read()

        show("content", content)


# ============================================================
# 18. ITERDIR
# ============================================================

def iterdir_demo() -> None:
    section("18 🔍 iterdir()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        (root / "a.txt").write_text(
            "A",
            encoding="utf-8",
        )
        (root / "b.txt").write_text(
            "B",
            encoding="utf-8",
        )
        (root / "images").mkdir()

        entries = sorted(
            root.iterdir(),
            key=lambda item: item.name,
        )

        for entry in entries:
            print(
                f"{entry.name:<12} "
                f"file={entry.is_file()} "
                f"dir={entry.is_dir()}"
            )


# ============================================================
# 19. GLOB
# ============================================================

def glob_demo() -> None:
    section("19 🔎 glob()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        for name in [
            "a.txt",
            "b.txt",
            "c.py",
            "readme.md",
        ]:
            (root / name).touch()

        txt_files = sorted(
            root.glob("*.txt")
        )

        for path in txt_files:
            print(path.name)


# ============================================================
# 20. RGLOB
# ============================================================

def rglob_demo() -> None:
    section("20 🌳 rglob()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        folders = [
            root / "src",
            root / "src" / "api",
            root / "tests",
        ]

        for folder in folders:
            folder.mkdir(
                parents=True,
                exist_ok=True,
            )

        files = [
            root / "src" / "main.py",
            root / "src" / "api" / "routes.py",
            root / "tests" / "test_main.py",
        ]

        for path in files:
            path.write_text(
                "# demo",
                encoding="utf-8",
            )

        for path in sorted(root.rglob("*.py")):
            print(
                path.relative_to(root)
            )


# ============================================================
# 21. MATCH
# ============================================================

def match_demo() -> None:
    section("21 🎯 match()")

    path = Path("project/data/users.json")

    patterns = [
        "*.json",
        "users.json",
        "data/*.json",
    ]

    for pattern in patterns:
        print(
            f"{pattern:<16} → {path.match(pattern)}"
        )


# ============================================================
# 22. SUFFIX OPERATIONS
# ============================================================

def suffix_demo() -> None:
    section("22 🏷️ suffix / with_suffix()")

    path = Path("report.txt")

    show("original", path)
    show("suffix", path.suffix)
    show(
        "with_suffix('.md')",
        path.with_suffix(".md"),
    )
    show(
        "with_suffix('.json')",
        path.with_suffix(".json"),
    )


# ============================================================
# 23. STEM OPERATIONS
# ============================================================

def stem_demo() -> None:
    section("23 ✏️ stem / with_stem()")

    path = Path("report.final.txt")

    show("original", path)
    show("stem", path.stem)
    show(
        "with_stem('summary')",
        path.with_stem("summary"),
    )


# ============================================================
# 24. NAME OPERATIONS
# ============================================================

def name_demo() -> None:
    section("24 🏷️ name / with_name()")

    path = Path("reports/2026/january.txt")

    show("original", path)
    show(
        "with_name('february.txt')",
        path.with_name("february.txt"),
    )


# ============================================================
# 25. RELATIVE_TO
# ============================================================

def relative_to_demo() -> None:
    section("25 ↩️ relative_to()")

    root = Path("/project")
    target = Path("/project/data/users.json")

    attempt(
        "target.relative_to(root)",
        lambda: target.relative_to(root),
    )

    attempt(
        "root.relative_to(target)",
        lambda: root.relative_to(target),
    )


# ============================================================
# 26. RELATIVE PATH
# ============================================================

def relative_path_demo() -> None:
    section("26 🔗 Path.relative_to() + os.path.relpath")

    root = Path.cwd()
    target = root / "data" / "users.json"

    show(
        "target relative_to root",
        target.relative_to(root),
    )

    other = root / "archive"

    show(
        "os.path.relpath",
        os.path.relpath(
            target,
            start=other,
        ),
    )


# ============================================================
# 27. PARENTS
# ============================================================

def parents_demo() -> None:
    section("27 🌲 parents")

    path = Path(
        "a/b/c/d/file.txt"
    )

    for index, parent in enumerate(
        path.parents,
        start=1,
    ):
        print(
            f"parent[{index}] → {parent}"
        )


# ============================================================
# 28. STAT
# ============================================================

def stat_demo() -> None:
    section("28 📊 stat() Metadata")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        file_path = Path(temp_dir) / "info.txt"

        file_path.write_text(
            "hello world",
            encoding="utf-8",
        )

        metadata = file_path.stat()

        show("size", metadata.st_size)
        show("mode", oct(stat.S_IMODE(metadata.st_mode)))
        show("mtime", datetime.fromtimestamp(metadata.st_mtime))
        show("ctime", datetime.fromtimestamp(metadata.st_ctime))


# ============================================================
# 29. FILE SIZE
# ============================================================

def size_demo() -> None:
    section("29 📏 File Size")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        file_path = Path(temp_dir) / "data.txt"

        content = "hello pathlib"

        file_path.write_text(
            content,
            encoding="utf-8",
        )

        show(
            "byte size",
            file_path.stat().st_size,
        )


# ============================================================
# 30. RENAME
# ============================================================

def rename_demo() -> None:
    section("30 ✏️ rename()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        old = root / "old.txt"
        new = root / "new.txt"

        old.write_text(
            "rename me",
            encoding="utf-8",
        )

        result = old.rename(new)

        show("result", result)
        show("old exists", old.exists())
        show("new exists", new.exists())


# ============================================================
# 31. REPLACE
# ============================================================

def replace_demo() -> None:
    section("31 🔄 replace()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        source = root / "source.txt"
        target = root / "target.txt"

        source.write_text(
            "source",
            encoding="utf-8",
        )

        target.write_text(
            "target",
            encoding="utf-8",
        )

        result = source.replace(target)

        show("result", result)
        show("source exists", source.exists())
        show(
            "target content",
            target.read_text(encoding="utf-8"),
        )


# ============================================================
# 32. UNLINK
# ============================================================

def unlink_demo() -> None:
    section("32 🗑️ unlink()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        file_path = Path(temp_dir) / "delete-me.txt"

        file_path.write_text(
            "temporary",
            encoding="utf-8",
        )

        show("before", file_path.exists())

        file_path.unlink()

        show("after", file_path.exists())


# ============================================================
# 33. RMDIR
# ============================================================

def rmdir_demo() -> None:
    section("33 🗑️ rmdir()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        directory = Path(temp_dir) / "empty"

        directory.mkdir()

        show("before", directory.exists())

        directory.rmdir()

        show("after", directory.exists())


# ============================================================
# 34. SHUTIL COPY
# ============================================================

def copy_demo() -> None:
    section("34 📋 Copying with shutil + pathlib")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        source = root / "source.txt"
        destination = root / "copy.txt"

        source.write_text(
            "copy me",
            encoding="utf-8",
        )

        shutil.copy2(
            source,
            destination,
        )

        show("source", source)
        show("destination", destination)
        show(
            "copied content",
            destination.read_text(
                encoding="utf-8"
            ),
        )


# ============================================================
# 35. SHUTIL MOVE
# ============================================================

def move_demo() -> None:
    section("35 🚚 Moving with shutil + pathlib")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        source = root / "source.txt"
        destination = root / "archive" / "source.txt"

        destination.parent.mkdir()

        source.write_text(
            "move me",
            encoding="utf-8",
        )

        shutil.move(
            str(source),
            str(destination),
        )

        show("source exists", source.exists())
        show("destination exists", destination.exists())


# ============================================================
# 36. SHUTIL COPYTREE
# ============================================================

def copytree_demo() -> None:
    section("36 🌳 Copying a Directory Tree")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        source = root / "source"
        destination = root / "backup"

        (source / "data").mkdir(
            parents=True
        )

        (source / "data" / "a.txt").write_text(
            "A",
            encoding="utf-8",
        )

        shutil.copytree(
            source,
            destination,
        )

        show(
            "copied file exists",
            (
                destination
                / "data"
                / "a.txt"
            ).exists(),
        )


# ============================================================
# 37. SHUTIL RMTREE
# ============================================================

def rmtree_demo() -> None:
    section("37 💥 Removing Directory Tree")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        target = root / "delete-tree"

        (target / "nested").mkdir(
            parents=True
        )

        (target / "nested" / "file.txt").write_text(
            "delete",
            encoding="utf-8",
        )

        shutil.rmtree(target)

        show("tree exists", target.exists())


# ============================================================
# 38. OS.FSPATH
# ============================================================

def fspath_demo() -> None:
    section("38 🔌 os.fspath()")

    path = Path("data/users.json")

    filesystem_value = os.fspath(path)

    show("Path", path)
    show("os.fspath(Path)", filesystem_value)
    show("type", type(filesystem_value).__name__)


# ============================================================
# 39. PUREPATH
# ============================================================

def purepath_demo() -> None:
    section("39 🧠 PurePath")

    path = PurePath(
        "project",
        "data",
        "users.json",
    )

    show("path", path)
    show("type", type(path).__name__)
    show("parts", path.parts)
    show("name", path.name)
    show("suffix", path.suffix)


# ============================================================
# 40. PUREPOSIXPATH
# ============================================================

def pure_posix_demo() -> None:
    section("40 🐧 PurePosixPath")

    path = PurePosixPath(
        "/var",
        "log",
        "app.log",
    )

    show("path", path)
    show("parts", path.parts)
    show("anchor", path.anchor)


# ============================================================
# 41. PUREWINDOWSPATH
# ============================================================

def pure_windows_demo() -> None:
    section("41 🪟 PureWindowsPath")

    path = PureWindowsPath(
        r"C:\Users\Alice\Documents\report.txt"
    )

    show("path", path)
    show("drive", path.drive)
    show("root", path.root)
    show("anchor", path.anchor)
    show("name", path.name)
    show("suffix", path.suffix)
    show("parts", path.parts)


# ============================================================
# 42. POSIX/WINDOWS NOTE
# ============================================================

def platform_note_demo() -> None:
    section("42 💻 Platform-Specific Path Classes")

    print(
        """
Path
----
Use Path for normal filesystem work on the current operating system.

PurePosixPath
-------------
Use when you need POSIX path manipulation without touching the filesystem.

PureWindowsPath
---------------
Use when you need Windows path syntax manipulation without touching the filesystem.

The Pure* classes are especially useful for parsing/manipulating path strings
for another platform.
"""
    )


# ============================================================
# 43. SYMLINK DEMO
# ============================================================

def symlink_demo() -> None:
    section("43 🔗 Symbolic Link")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        target = root / "target.txt"
        link = root / "link.txt"

        target.write_text(
            "target",
            encoding="utf-8",
        )

        try:
            link.symlink_to(target)

            show("link exists", link.exists())
            show("link is_symlink", link.is_symlink())
            show(
                "link read",
                link.read_text(encoding="utf-8"),
            )

        except (OSError, NotImplementedError) as exc:
            print(
                "Symlink demo unavailable on this environment:"
                f" {type(exc).__name__}: {exc}"
            )


# ============================================================
# 44. RESOLVE SYMLINK
# ============================================================

def resolve_symlink_demo() -> None:
    section("44 🧭 resolve() on a Path")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)
        file_path = root / "real.txt"

        file_path.write_text(
            "real file",
            encoding="utf-8",
        )

        show(
            "resolved real file",
            file_path.resolve(),
        )


# ============================================================
# 45. SCAN PYTHON FILES
# ============================================================

def scan_python_files_demo() -> None:
    section("45 🐍 Scan Python Files")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        directories = [
            root / "src",
            root / "src" / "pkg",
            root / "tests",
        ]

        for directory in directories:
            directory.mkdir(
                parents=True,
                exist_ok=True,
            )

        python_files = [
            root / "main.py",
            root / "src" / "app.py",
            root / "src" / "pkg" / "utils.py",
            root / "tests" / "test_app.py",
        ]

        for file_path in python_files:
            file_path.write_text(
                "# example",
                encoding="utf-8",
            )

        for file_path in sorted(
            root.rglob("*.py")
        ):
            print(
                file_path.relative_to(root)
            )


# ============================================================
# 46. TEXT FILE SCANNER
# ============================================================

def text_file_scanner_demo() -> None:
    section("46 🔍 Find Text Files")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        files = {
            "a.txt": "hello",
            "b.txt": "world",
            "c.md": "# markdown",
            "d.txt": "pathlib",
        }

        for name, content in files.items():
            (root / name).write_text(
                content,
                encoding="utf-8",
            )

        matches = []

        for file_path in root.glob("*.txt"):
            text = file_path.read_text(
                encoding="utf-8"
            )

            if "pathlib" in text:
                matches.append(
                    file_path.name
                )

        show("matched files", matches)


# ============================================================
# 47. FILE ORGANIZER
# ============================================================

def organizer_demo() -> None:
    section("47 🗂️ File Organizer Pattern")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        incoming = root / "incoming"
        images = root / "images"
        documents = root / "documents"

        incoming.mkdir()
        images.mkdir()
        documents.mkdir()

        demo_files = [
            incoming / "photo.jpg",
            incoming / "avatar.png",
            incoming / "notes.txt",
            incoming / "report.pdf",
        ]

        for file_path in demo_files:
            file_path.write_text(
                "demo",
                encoding="utf-8",
            )

        image_extensions = {
            ".jpg",
            ".jpeg",
            ".png",
            ".gif",
        }

        document_extensions = {
            ".txt",
            ".pdf",
            ".md",
        }

        for file_path in list(
            incoming.iterdir()
        ):
            if not file_path.is_file():
                continue

            if file_path.suffix.lower() in image_extensions:
                destination = images / file_path.name

            elif file_path.suffix.lower() in document_extensions:
                destination = documents / file_path.name

            else:
                continue

            file_path.rename(destination)

        show(
            "images",
            sorted(path.name for path in images.iterdir()),
        )
        show(
            "documents",
            sorted(path.name for path in documents.iterdir()),
        )


# ============================================================
# 48. PROJECT ROOT PATTERN
# ============================================================

def project_root_demo() -> None:
    section("48 🏗️ Project Root Pattern")

    # __file__ may not exist in some interactive environments,
    # so this demonstration uses Path.cwd().
    project_root = Path.cwd()

    src_dir = project_root / "src"
    tests_dir = project_root / "tests"
    config_file = project_root / "pyproject.toml"

    show("project root", project_root)
    show("src", src_dir)
    show("tests", tests_dir)
    show("config", config_file)


# ============================================================
# 49. __FILE__ STYLE PATTERN
# ============================================================

def file_location_pattern_demo() -> None:
    section("49 📍 __file__ + Path")

    current_file = Path(__file__).resolve()

    show("current file", current_file)
    show("parent", current_file.parent)
    show("name", current_file.name)
    show("suffix", current_file.suffix)


# ============================================================
# 50. CONFIG PATH PATTERN
# ============================================================

def config_path_demo() -> None:
    section("50 ⚙️ Config Path Pattern")

    project_root = Path.cwd()

    config_dir = project_root / "config"
    config_file = config_dir / "settings.json"

    show("config dir", config_dir)
    show("config file", config_file)

    print(
        """
Pattern:

PROJECT_ROOT
    / config
        / settings.json

Use `/` to compose paths instead of manually joining strings.
"""
    )


# ============================================================
# 51. SAFE PATH UNDER BASE
# ============================================================

def safe_child_path(
    base: Path,
    user_path: str,
) -> Path:
    candidate = (
        base
        / user_path
    ).resolve()

    base_resolved = base.resolve()

    try:
        candidate.relative_to(base_resolved)
    except ValueError as exc:
        raise ValueError(
            "Path escapes the allowed base directory"
        ) from exc

    return candidate


def safe_path_demo() -> None:
    section("51 🛡️ Safe Path Containment Pattern")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        base = Path(temp_dir)

        safe = safe_child_path(
            base,
            "uploads/photo.jpg",
        )

        show("safe child", safe)

        attempt(
            "escape attempt",
            lambda: safe_child_path(
                base,
                "../secret.txt",
            ),
        )


# ============================================================
# 52. TEMPORARY WORKSPACE
# ============================================================

def temporary_workspace_demo() -> None:
    section("52 🧪 Temporary Workspace")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        workspace = Path(temp_dir)

        source = workspace / "input.txt"
        output = workspace / "output.txt"

        source.write_text(
            "raw data",
            encoding="utf-8",
        )

        content = source.read_text(
            encoding="utf-8"
        ).upper()

        output.write_text(
            content,
            encoding="utf-8",
        )

        show("workspace", workspace)
        show(
            "output",
            output.read_text(
                encoding="utf-8"
            ),
        )


# ============================================================
# 53. BATCH PROCESSING
# ============================================================

def batch_processing_demo() -> None:
    section("53 ⚙️ Batch Processing Pattern")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        for index in range(1, 6):
            (root / f"input_{index}.txt").write_text(
                f"record-{index}",
                encoding="utf-8",
            )

        processed = root / "processed"
        processed.mkdir()

        for source in sorted(
            root.glob("input_*.txt")
        ):
            text = source.read_text(
                encoding="utf-8"
            )

            target = (
                processed
                / source.with_suffix(".out").name
            )

            target.write_text(
                text.upper(),
                encoding="utf-8",
            )

        for target in sorted(
            processed.iterdir()
        ):
            print(
                f"{target.name:<15} "
                f"→ {target.read_text(encoding='utf-8')}"
            )


# ============================================================
# 54. EXTENSION VALIDATION
# ============================================================

def extension_validation_demo() -> None:
    section("54 ✅ Extension Validation")

    allowed = {
        ".json",
        ".yaml",
        ".yml",
    }

    files = [
        Path("config.json"),
        Path("config.txt"),
        Path("settings.yaml"),
        Path("notes.md"),
    ]

    for file_path in files:
        valid = (
            file_path.suffix.lower()
            in allowed
        )

        print(
            f"{file_path.name:<18} → {valid}"
        )


# ============================================================
# 55. MULTI-SUFFIX
# ============================================================

def multi_suffix_demo() -> None:
    section("55 🧩 Multiple Suffixes")

    path = Path("archive.tar.gz")

    show("name", path.name)
    show("stem", path.stem)
    show("suffix", path.suffix)
    show("suffixes", path.suffixes)


# ============================================================
# 56. CASE HANDLING
# ============================================================

def case_demo() -> None:
    section("56 🔤 Extension Case Handling")

    files = [
        Path("PHOTO.JPG"),
        Path("image.Png"),
        Path("report.PDF"),
    ]

    for path in files:
        print(
            f"{path.name:<15} "
            f"original={path.suffix:<5} "
            f"normalized={path.suffix.lower():<5}"
        )


# ============================================================
# 57. PATH EQUALITY
# ============================================================

def equality_demo() -> None:
    section("57 ⚖️ Path Equality")

    a = Path("data/users.json")
    b = Path("data") / "users.json"
    c = Path("data/../data/users.json")

    show("a == b", a == b)
    show("a == c", a == c)

    print(
        """
Important:
Path equality is about the path objects' lexical/path representation.
It does not automatically mean the filesystem locations are equivalent.

Use resolve()/samefile() when filesystem identity matters.
"""
    )


# ============================================================
# 58. SAMEFILE
# ============================================================

def samefile_demo() -> None:
    section("58 🔎 samefile()")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        a = root / "a.txt"
        b = root / "b.txt"

        a.write_text(
            "same content",
            encoding="utf-8",
        )

        b.write_text(
            "same content",
            encoding="utf-8",
        )

        show("a == b", a == b)
        show("samefile(a,b)", a.samefile(b))


# ============================================================
# 59. ACCESS PERMISSIONS
# ============================================================

def permissions_demo() -> None:
    section("59 🔐 Access Permission Helpers")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        file_path = Path(temp_dir) / "secure.txt"

        file_path.write_text(
            "data",
            encoding="utf-8",
        )

        show(
            "stat mode",
            oct(
                stat.S_IMODE(
                    file_path.stat().st_mode
                )
            ),
        )

        show(
            "readable",
            os.access(
                file_path,
                os.R_OK,
            ),
        )

        show(
            "writable",
            os.access(
                file_path,
                os.W_OK,
            ),
        )


# ============================================================
# 60. PATH LIKE
# ============================================================

def path_like_demo() -> None:
    section("60 🧩 Path-Like Objects")

    path = Path("data/report.csv")

    show(
        "isinstance(Path, PurePath)",
        isinstance(path, PurePath),
    )
    show(
        "os.fspath(path)",
        os.fspath(path),
    )


# ============================================================
# 61. DIRECTORY SIZE
# ============================================================

def directory_size(
    root: Path,
) -> int:
    total = 0

    for file_path in root.rglob("*"):
        if file_path.is_file():
            total += file_path.stat().st_size

    return total


def directory_size_demo() -> None:
    section("61 📦 Directory Size")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        (root / "a.txt").write_text(
            "12345",
            encoding="utf-8",
        )

        (root / "b.txt").write_text(
            "abcdef",
            encoding="utf-8",
        )

        (root / "nested").mkdir()

        (root / "nested" / "c.txt").write_text(
            "hello",
            encoding="utf-8",
        )

        show(
            "directory byte size",
            directory_size(root),
        )


# ============================================================
# 62. FIND NEWEST FILE
# ============================================================

def newest_file(
    root: Path,
) -> Path | None:
    files = [
        path
        for path in root.rglob("*")
        if path.is_file()
    ]

    if not files:
        return None

    return max(
        files,
        key=lambda path: path.stat().st_mtime,
    )


def newest_file_demo() -> None:
    section("62 🕒 Find Newest File")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        first = root / "first.txt"
        second = root / "second.txt"

        first.write_text(
            "first",
            encoding="utf-8",
        )

        second.write_text(
            "second",
            encoding="utf-8",
        )

        result = newest_file(root)

        show("newest", result.name if result else None)


# ============================================================
# 63. FIND EMPTY FILES
# ============================================================

def empty_files_demo() -> None:
    section("63 🫙 Find Empty Files")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        (root / "empty.txt").touch()
        (root / "data.txt").write_text(
            "data",
            encoding="utf-8",
        )

        empty = [
            path.name
            for path in root.rglob("*")
            if path.is_file()
            and path.stat().st_size == 0
        ]

        show("empty files", empty)


# ============================================================
# 64. BACKUP PATTERN
# ============================================================

def backup_pattern_demo() -> None:
    section("64 💾 Backup Pattern")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        source = root / "database.json"
        backup_dir = root / "backups"

        backup_dir.mkdir()

        source.write_text(
            '{"users": 10}',
            encoding="utf-8",
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        backup = (
            backup_dir
            / f"database_{timestamp}.json"
        )

        shutil.copy2(
            source,
            backup,
        )

        show("source", source)
        show("backup", backup)
        show("backup exists", backup.exists())


# ============================================================
# 65. ATOMIC-STYLE WRITE PATTERN
# ============================================================

def atomic_style_write_demo() -> None:
    section("65 ⚛️ Atomic-Style File Update Pattern")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        target = root / "config.json"
        temporary = root / "config.tmp"

        target.write_text(
            '{"version": 1}',
            encoding="utf-8",
        )

        temporary.write_text(
            '{"version": 2}',
            encoding="utf-8",
        )

        temporary.replace(target)

        show(
            "final content",
            target.read_text(
                encoding="utf-8"
            ),
        )

        print(
            """
For robust production atomic writes,
consider platform/filesystem semantics, fsync requirements,
permissions, crash behavior, and whether a temporary file lives
on the same filesystem as the target.
"""
        )


# ============================================================
# 66. PATH NORMALIZATION
# ============================================================

def normalization_demo() -> None:
    section("66 🧹 Path Normalization")

    path = Path(
        "project/./data/../data/file.txt"
    )

    show("input", path)
    show("absolute", path.absolute())
    show("resolved", path.resolve())


# ============================================================
# 67. USER PATH EXPANSION
# ============================================================

def user_expansion_demo() -> None:
    section("67 🏠 expanduser()")

    path = Path("~/documents/report.txt")

    expanded = path.expanduser()

    show("original", path)
    show("expanded", expanded)


# ============================================================
# 68. ENV VAR + PATH
# ============================================================

def environment_path_demo() -> None:
    section("68 🌱 Environment Variable + Path")

    value = os.environ.get(
        "HOME",
        os.environ.get("USERPROFILE"),
    )

    if value:
        env_path = Path(value)

        show("environment home", env_path)
        show("exists", env_path.exists())
    else:
        print(
            "No HOME/USERPROFILE environment variable found."
        )


# ============================================================
# 69. DIRECTORY TREE PRINTER
# ============================================================

def print_tree(
    root: Path,
) -> None:
    entries = sorted(
        root.rglob("*"),
        key=lambda path: (
            len(path.parts),
            str(path),
        ),
    )

    for path in entries:
        relative = path.relative_to(root)
        depth = len(relative.parts) - 1
        prefix = "    " * depth

        marker = "📁" if path.is_dir() else "📄"

        print(
            f"{prefix}{marker} {path.name}"
        )


def tree_demo() -> None:
    section("69 🌳 Directory Tree")

    with tempfile.TemporaryDirectory(
        prefix="pathlib_lab_"
    ) as temp_dir:
        root = Path(temp_dir)

        (root / "src" / "api").mkdir(
            parents=True
        )
        (root / "tests").mkdir()

        (root / "README.md").write_text(
            "# Demo",
            encoding="utf-8",
        )
        (root / "src" / "main.py").write_text(
            "print('main')",
            encoding="utf-8",
        )
        (
            root
            / "src"
            / "api"
            / "routes.py"
        ).write_text(
            "# routes",
            encoding="utf-8",
        )
        (
            root
            / "tests"
            / "test_main.py"
        ).write_text(
            "# tests",
            encoding="utf-8",
        )

        print_tree(root)


# ============================================================
# 70. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("70 🚨 Common Mistakes")

    print(
        """
❌ String concatenation:
    "/project/" + filename

✅ Path composition:
    Path("/project") / filename

❌ Assuming `Path` exists on disk just because the object exists.
✅ Path is a representation; use exists()/is_file()/is_dir().

❌ Using `str(path)` everywhere before passing to APIs.
✅ Most modern Python APIs accept path-like objects directly.

❌ Confusing `absolute()` with canonical filesystem resolution.
✅ Understand when you need resolve(), especially around symlinks and `..`.

❌ Deleting recursive trees casually with shutil.rmtree().
✅ Validate the path and scope carefully first.

❌ Trusting user-controlled path strings.
✅ Resolve and enforce containment when sandboxing uploads/files.

❌ Assuming two identical file contents mean same file.
✅ Use samefile() when you need filesystem identity.

❌ Hardcoding Windows separators:
    "C:\\Users\\Alice\\file.txt"

✅ Use Path or PureWindowsPath depending on the task.
"""
    )


# ============================================================
# 71. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("71 🎯 Output Prediction")

    print(
        """
Q1:
Path("a") / "b" / "c.txt"
→ platform-aware path object

Q2:
Path("report.tar.gz").suffix
→ ".gz"

Q3:
Path("report.tar.gz").suffixes
→ [".tar", ".gz"]

Q4:
Path("report.tar.gz").stem
→ "report.tar"

Q5:
Path("data/file.txt").name
→ "file.txt"

Q6:
Path("data/file.txt").parent
→ "data"

Q7:
Path.cwd()
→ current working directory as a Path

Q8:
Path("missing.txt").exists()
→ False when the path does not exist

Q9:
Path("x.txt").with_suffix(".json")
→ Path("x.json")

Q10:
Path("project/data/file.txt").parts
→ tuple of path components

Q11:
Path("report.txt").is_file()
→ depends on the actual filesystem

Q12:
Path("a") == Path("./a")
→ not a substitute for filesystem canonical identity checks
"""
    )


# ============================================================
# 72. MASTER MENTAL MODEL
# ============================================================

def mastery_summary() -> None:
    section("72 🏆 pathlib Master Mental Model")

    print(
        """
                         📁 pathlib
                             │
             ┌───────────────┼────────────────┐
             │               │                │
          🧩 Path         🌳 Traversal      📄 Files
             │               │                │
     ┌───────┼───────┐   ┌───┼────┐      ┌────┼────┐
     │       │       │   │   │    │      │    │    │
    name    stem   suffix iterdir glob  read write open
     │       │       │       │   rglob    │    │
     │       │       │       │             │    │
     └───────┴───────┴───────┴─────────────┴────┘
                             │
                         🔧 Operations
                             │
                   mkdir / touch / rename
                   replace / unlink / resolve
                             │
                         🛡️ Safety
                             │
                     resolve + containment
                     careful deletion
                     controlled file access

Golden rule:
Use pathlib for path manipulation and filesystem-oriented code
instead of manually concatenating path strings.
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    path_basics_demo()
    components_demo()
    parts_demo()
    root_demo()
    cwd_demo()
    home_demo()
    join_demo()
    slash_join_demo()
    resolve_demo()
    existence_demo()
    type_checks_demo()
    mkdir_demo()
    touch_demo()
    write_text_demo()
    read_text_demo()
    bytes_demo()
    open_demo()
    iterdir_demo()
    glob_demo()
    rglob_demo()
    match_demo()
    suffix_demo()
    stem_demo()
    name_demo()
    relative_to_demo()
    relative_path_demo()
    parents_demo()
    stat_demo()
    size_demo()
    rename_demo()
    replace_demo()
    unlink_demo()
    rmdir_demo()
    copy_demo()
    move_demo()
    copytree_demo()
    rmtree_demo()
    fspath_demo()
    purepath_demo()
    pure_posix_demo()
    pure_windows_demo()
    platform_note_demo()
    symlink_demo()
    resolve_symlink_demo()
    scan_python_files_demo()
    text_file_scanner_demo()
    organizer_demo()
    project_root_demo()
    file_location_pattern_demo()
    config_path_demo()
    safe_path_demo()
    temporary_workspace_demo()
    batch_processing_demo()
    extension_validation_demo()
    multi_suffix_demo()
    case_demo()
    equality_demo()
    samefile_demo()
    permissions_demo()
    path_like_demo()
    directory_size_demo()
    newest_file_demo()
    empty_files_demo()
    backup_pattern_demo()
    atomic_style_write_demo()
    normalization_demo()
    user_expansion_demo()
    environment_path_demo()
    tree_demo()
    common_mistakes_demo()
    prediction_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
