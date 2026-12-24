"""
🔗 Python Context Managers — Complete Practice
==============================================

Covers:
🧠 Context manager basics
with
__enter__
__exit__
🔄 Exception flow
🧹 Automatic cleanup
🏗️ Class-based context managers
🛠️ contextlib
@contextmanager
yield
closing()
suppress()
redirect_stdout()
redirect_stderr()
chdir()
ExitStack
nullcontext()
ContextDecorator
🔒 Lock context
🗄️ Transaction context
📁 File context
🧪 Temporary resources
📦 Nested contexts
🧠 Enter/exit order
🔄 Reusable contexts
⚠️ One-shot contexts
🧬 Reentrant concepts
⚡ async with
__aenter__
__aexit__
@asynccontextmanager
🧵 Async resources
🏗️ Production patterns
🧪 Prediction practice
⚠️ Common mistakes
"""

from __future__ import annotations

import asyncio
import io
import sys
import time
import tempfile
from contextlib import (
    ContextDecorator,
    ExitStack,
    asynccontextmanager,
    chdir,
    closing,
    contextmanager,
    nullcontext,
    redirect_stderr,
    redirect_stdout,
    suppress,
)
from pathlib import Path
from threading import Lock


# ============================================================
# 🧠 01 — Basic Context Manager
# ============================================================

print("🔗 Python Context Managers")
print("=" * 80)

demo_file = Path("context_manager_demo.txt")

with demo_file.open(
    "w",
    encoding="utf-8",
) as file:
    file.write("🐍 Python Context Manager\n")

print(
    f"📁 File exists → {demo_file.exists()}"
)


# ============================================================
# 🏗️ 02 — Class-Based Context Manager
# ============================================================

class ManagedResource:
    """🏗️ Basic synchronous context manager."""

    def __init__(self, name: str):
        self.name = name
        self.acquired = False

    def __enter__(self):
        print(
            f"🔓 {self.name}: acquire"
        )

        self.acquired = True

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print(
            f"🧹 {self.name}: release"
        )

        self.acquired = False

        # False/None → don't suppress exceptions.
        return False


print("\n🏗️ CLASS-BASED CONTEXT")

with ManagedResource("DB Connection") as resource:
    print(
        f"⚙️ Using {resource.name}"
    )


# ============================================================
# 🔙 03 — __enter__ Return Value
# ============================================================

class Connection:
    """🔌 Context manager returning itself."""

    def __enter__(self):
        print("🔌 Connect")
        return self

    def send(self, message: str):
        print(
            f"📤 Sending → {message}"
        )

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🔌 Close")
        return False


print("\n🔙 __ENTER__ RETURN")

with Connection() as connection:
    connection.send("Hello")


# ============================================================
# 🚨 04 — Exception Flow
# ============================================================

print("\n🚨 EXCEPTION FLOW")

try:
    with ManagedResource("Risky Resource"):
        print("⚙️ Work started")
        raise ValueError(
            "💥 Demo failure"
        )

except ValueError as error:
    print(
        f"✅ Exception reached caller → {error}"
    )


# ============================================================
# 🛡️ 05 — Exception Suppression
# ============================================================

class SuppressValueError:
    """🛡️ Context manager that suppresses ValueError."""

    def __enter__(self):
        print("🔓 Enter suppressor")
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print(
            f"🚨 Exception type → "
            f"{getattr(exc_type, '__name__', None)}"
        )

        return exc_type is ValueError


print("\n🛡️ __EXIT__ SUPPRESSION")

with SuppressValueError():
    print("⚙️ Raising ValueError")
    raise ValueError(
        "This is intentionally suppressed."
    )

print("✅ Program continued")


# ============================================================
# 🧹 06 — Cleanup with finally
# ============================================================

class CleanupDemo:

    def __enter__(self):
        print("🔓 Setup")
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🧹 Cleanup")
        return False


print("\n🧹 CLEANUP GUARANTEE")

try:
    with CleanupDemo():
        print("⚙️ Body")
        raise RuntimeError(
            "Demo error"
        )

except RuntimeError:
    print("🚨 Error handled outside context")


# ============================================================
# 🛠️ 07 — @contextmanager
# ============================================================

@contextmanager
def managed_resource(name: str):
    """🌱 Generator-based context manager."""

    print(f"🔓 {name}: setup")

    try:
        yield name

    finally:
        print(f"🧹 {name}: cleanup")


print("\n🛠️ @CONTEXTMANAGER")

with managed_resource("Cache") as resource_name:
    print(
        f"⚙️ Using {resource_name}"
    )


# ============================================================
# 🚨 08 — @contextmanager Exception Flow
# ============================================================

@contextmanager
def transaction():
    """🗄️ Commit on success, rollback on failure."""

    print("🟢 BEGIN TRANSACTION")

    try:
        yield

    except Exception as error:
        print(
            f"🔴 ROLLBACK → {error}"
        )
        raise

    else:
        print("✅ COMMIT")

    finally:
        print("🧹 CLOSE TRANSACTION")


print("\n🗄️ TRANSACTION SUCCESS")

with transaction():
    print("💾 Saving records")


print("\n🗄️ TRANSACTION FAILURE")

try:
    with transaction():
        print("💾 Saving records")
        raise ValueError(
            "Invalid record"
        )

except ValueError:
    print(
        "🚨 Failure propagated to caller"
    )


# ============================================================
# 🧹 09 — closing()
# ============================================================

class ClosableResource:
    """📦 Object exposing close() but not context protocol."""

    def __init__(self):
        self.closed = False

    def use(self):
        print("⚙️ Resource used")

    def close(self):
        self.closed = True
        print("🧹 Resource closed")


print("\n🧹 CLOSING()")

resource = ClosableResource()

with closing(resource) as managed:
    managed.use()

print(
    f"✅ closed → {resource.closed}"
)


# ============================================================
# 🫥 10 — suppress()
# ============================================================

optional_file = Path(
    "optional_context_file.txt"
)

print("\n🫥 SUPPRESS()")

with suppress(FileNotFoundError):
    optional_file.unlink()

print(
    "✅ Missing-file error intentionally ignored."
)


# ============================================================
# 📤 11 — redirect_stdout()
# ============================================================

print("\n📤 REDIRECT_STDOUT")

stdout_buffer = io.StringIO()

with redirect_stdout(stdout_buffer):
    print("🐍 Captured Python")
    print("🔗 Captured Context Manager")

captured_stdout = stdout_buffer.getvalue()

print(
    f"📦 Captured output → "
    f"{captured_stdout!r}"
)


# ============================================================
# 📤 12 — redirect_stderr()
# ============================================================

print("\n📤 REDIRECT_STDERR")

stderr_buffer = io.StringIO()

with redirect_stderr(stderr_buffer):
    print(
        "🚨 Captured error stream",
        file=sys.stderr,
    )

captured_stderr = stderr_buffer.getvalue()

print(
    f"📦 Captured stderr → "
    f"{captured_stderr!r}"
)


# ============================================================
# 📁 13 — chdir()
# ============================================================

print("\n📁 CHDIR()")

original_cwd = Path.cwd()

with tempfile.TemporaryDirectory() as temp_directory:
    temp_dir = Path(temp_directory)

    with chdir(temp_dir):
        print(
            f"📍 Inside → {Path.cwd()}"
        )

    print(
        f"📍 Restored? → "
        f"{Path.cwd() == original_cwd}"
    )


# ============================================================
# 🧰 14 — ExitStack
# ============================================================

print("\n🧰 EXITSTACK")

with ExitStack() as stack:

    first_file = stack.enter_context(
        (Path("stack_a.txt")).open(
            "w",
            encoding="utf-8",
        )
    )

    second_file = stack.enter_context(
        (Path("stack_b.txt")).open(
            "w",
            encoding="utf-8",
        )
    )

    first_file.write("A\n")
    second_file.write("B\n")

    print("✍️ Both resources registered")


print("✅ ExitStack closed resources")


# ============================================================
# 🔄 15 — ExitStack with Dynamic Resources
# ============================================================

print("\n🔄 EXITSTACK + DYNAMIC FILES")

dynamic_paths = [
    Path("dynamic_1.txt"),
    Path("dynamic_2.txt"),
    Path("dynamic_3.txt"),
]

with ExitStack() as stack:

    files = [
        stack.enter_context(
            path.open(
                "w",
                encoding="utf-8",
            )
        )
        for path in dynamic_paths
    ]

    for index, file in enumerate(files):
        file.write(
            f"📄 File {index}\n"
        )

print("✅ Dynamic resources cleaned up")


# ============================================================
# 🧩 16 — nullcontext()
# ============================================================

print("\n🧩 NULLCONTEXT")

optional_manager = (
    managed_resource("Optional Resource")
    if False
    else nullcontext("No resource")
)

with optional_manager as value:
    print(f"📦 value → {value}")


# ============================================================
# 🪄 17 — ContextDecorator
# ============================================================

class Timer(ContextDecorator):
    """⏱️ Usable as context manager and decorator."""

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        elapsed = (
            time.perf_counter()
            - self.start
        )

        print(
            f"⏱️ elapsed → {elapsed:.6f}s"
        )

        return False


print("\n🪄 CONTEXTDECORATOR")

with Timer():
    total = sum(range(100_000))

print(f"📊 total → {total}")


@Timer()
def decorated_work():
    return sum(range(50_000))


print(
    f"📞 decorated_work → "
    f"{decorated_work()}"
)


# ============================================================
# 🔒 18 — Lock Context
# ============================================================

lock = Lock()
shared_state = {
    "count": 0,
}


print("\n🔒 LOCK CONTEXT")

with lock:
    shared_state["count"] += 1

print(
    f"🔢 shared count → "
    f"{shared_state['count']}"
)


# ============================================================
# 🧵 19 — Multiple Lock Operations
# ============================================================

print("\n🧵 THREAD-SAFE CRITICAL SECTION")

for _ in range(3):
    with lock:
        shared_state["count"] += 1

print(
    f"🔢 final count → "
    f"{shared_state['count']}"
)


# ============================================================
# 📁 20 — File Context
# ============================================================

print("\n📁 FILE CONTEXT")

context_file = Path(
    "context_manager_text.txt"
)

with context_file.open(
    "w",
    encoding="utf-8",
) as file:
    file.write(
        "🐍 Python\n"
        "🔗 Context Manager\n"
    )

with context_file.open(
    "r",
    encoding="utf-8",
) as file:
    for line in file:
        print(
            f"📄 {line.strip()}"
        )


# ============================================================
# 🧪 21 — Temporary Resource
# ============================================================

print("\n🧪 TEMPORARY RESOURCE")

with tempfile.TemporaryDirectory() as directory:
    temp_path = Path(directory) / "data.txt"

    temp_path.write_text(
        "🧪 Temporary data",
        encoding="utf-8",
    )

    print(
        f"📄 Exists inside → "
        f"{temp_path.exists()}"
    )

print(
    f"🧹 Directory cleaned → "
    f"{temp_path.exists()}"
)


# ============================================================
# 📦 22 — Nested Context Managers
# ============================================================

class NamedContext:
    """📦 Context that prints enter/exit order."""

    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(
            f"🔓 ENTER {self.name}"
        )
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print(
            f"🧹 EXIT {self.name}"
        )
        return False


print("\n📦 NESTED CONTEXTS")

with (
    NamedContext("A"),
    NamedContext("B"),
):
    print("⚙️ BODY")


# ============================================================
# 🧠 23 — Enter Left-to-Right / Exit Right-to-Left
# ============================================================

print(
    """
🧠 Order:
A.__enter__()
    ↓
B.__enter__()
    ↓
BODY
    ↓
B.__exit__()
    ↓
A.__exit__()
"""
)


# ============================================================
# 🔄 24 — Reusable Context Manager
# ============================================================

class ReusableContext:
    """🔄 Safe for repeated independent with blocks."""

    def __enter__(self):
        print("🔓 Reusable enter")
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🧹 Reusable exit")
        return False


print("\n🔄 REUSABLE CONTEXT")

reusable = ReusableContext()

with reusable:
    print("1️⃣ Work")

with reusable:
    print("2️⃣ Work")


# ============================================================
# ⚠️ 25 — One-Shot Generator Context
# ============================================================

@contextmanager
def one_shot_demo():
    print("🔓 One-shot enter")

    try:
        yield

    finally:
        print("🧹 One-shot exit")


print("\n⚠️ ONE-SHOT GENERATOR CONTEXT")

with one_shot_demo():
    print("✅ First use")

print(
    "🧠 Create a fresh manager for each separate use."
)


# ============================================================
# ⚡ 26 — Async Context Manager
# ============================================================

class AsyncResource:
    """⚡ Basic async context manager."""

    async def __aenter__(self):
        print("🔓 Async acquire")
        await asyncio.sleep(0.01)
        return self

    async def use(self):
        print("⚙️ Async work")
        await asyncio.sleep(0.01)

    async def __aexit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("🧹 Async release")
        await asyncio.sleep(0.01)
        return False


async def async_resource_demo():
    async with AsyncResource() as resource:
        await resource.use()


print("\n⚡ ASYNC CONTEXT")

asyncio.run(
    async_resource_demo()
)


# ============================================================
# 🌱 27 — @asynccontextmanager
# ============================================================

@asynccontextmanager
async def async_transaction():
    print("🟢 ASYNC BEGIN")

    try:
        yield

    except Exception as error:
        print(
            f"🔴 ASYNC ROLLBACK → {error}"
        )
        raise

    else:
        print("✅ ASYNC COMMIT")

    finally:
        print("🧹 ASYNC CLEANUP")


async def async_transaction_demo():
    async with async_transaction():
        print("💾 Async save")


async def async_transaction_failure():
    try:
        async with async_transaction():
            print("💾 Async failing save")
            raise ValueError(
                "Async invalid data"
            )

    except ValueError:
        print(
            "🚨 Async exception propagated"
        )


print("\n🌱 ASYNCCONTEXTMANAGER")

asyncio.run(
    async_transaction_demo()
)

asyncio.run(
    async_transaction_failure()
)


# ============================================================
# 🧵 28 — Async Resource Exception Flow
# ============================================================

async def async_failure_demo():
    try:
        async with AsyncResource():
            print("⚙️ Before failure")
            raise RuntimeError(
                "💥 Async failure"
            )

    except RuntimeError as error:
        print(
            f"✅ Caught async error → {error}"
        )


print("\n🧵 ASYNC EXCEPTION FLOW")

asyncio.run(
    async_failure_demo()
)


# ============================================================
# 🧠 29 — Context Manager vs try/finally
# ============================================================

print("\n🧠 CONTEXT vs TRY/FINALLY")

print(
    """
Manual:

resource = acquire()

try:
    work(resource)
finally:
    release(resource)

Context manager:

with acquire_resource() as resource:
    work(resource)
"""
)


# ============================================================
# 🏗️ 30 — Production Resource Pattern
# ============================================================

class FakeClient:
    """🗄️ Simulated production-style client."""

    def __init__(self):
        self.connected = False
        self.committed = False

    def connect(self):
        self.connected = True
        print("🔌 Client connected")

    def commit(self):
        self.committed = True
        print("✅ Client commit")

    def rollback(self):
        self.committed = False
        print("🔴 Client rollback")

    def close(self):
        self.connected = False
        print("🧹 Client closed")


@contextmanager
def managed_client(client: FakeClient):
    client.connect()

    try:
        yield client

    except Exception:
        client.rollback()
        raise

    else:
        client.commit()

    finally:
        client.close()


print("\n🏗️ PRODUCTION RESOURCE PATTERN")

client = FakeClient()

with managed_client(client) as active_client:
    print(
        f"⚙️ Connected → "
        f"{active_client.connected}"
    )


# ============================================================
# 🧪 31 — Production Failure Path
# ============================================================

client = FakeClient()

try:
    with managed_client(client):
        print("⚙️ Doing work")
        raise ValueError(
            "Invalid transaction"
        )

except ValueError:
    print(
        f"🚨 Failure propagated | "
        f"connected={client.connected}"
    )


# ============================================================
# 🧰 32 — ExitStack + Optional Resources
# ============================================================

print("\n🧰 EXITSTACK + OPTIONAL RESOURCES")

use_log = True
use_extra = False

with ExitStack() as stack:

    if use_log:
        log_file = stack.enter_context(
            Path("optional_log.txt").open(
                "w",
                encoding="utf-8",
            )
        )

        log_file.write(
            "🪵 Optional log enabled\n"
        )

    if use_extra:
        extra_file = stack.enter_context(
            Path("optional_extra.txt").open(
                "w",
                encoding="utf-8",
            )
        )

        extra_file.write(
            "📦 Extra resource\n"
        )

    print(
        f"📦 use_log={use_log}, "
        f"use_extra={use_extra}"
    )


# ============================================================
# 🧪 33 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

class PredictionContext:

    def __enter__(self):
        print("A")
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("B")
        return False


with PredictionContext():
    print("C")


# ============================================================
# 🧪 34 — Suppression Prediction
# ============================================================

class SuppressingContext:

    def __enter__(self):
        print("A")
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        print("B")
        return True


with SuppressingContext():
    print("C")
    raise ValueError("D")

print("E")


# ============================================================
# 🧪 35 — Nested Order Prediction
# ============================================================

print("\n🧪 NESTED ORDER PREDICTION")

with (
    NamedContext("Outer"),
    NamedContext("Inner"),
):
    print("⚙️ Inside body")


# ============================================================
# 🧪 36 — Exception Context Prediction
# ============================================================

print("\n🧪 EXCEPTION CONTEXT PREDICTION")

try:
    with NamedContext("Failure"):
        print("⚙️ Work")
        raise RuntimeError(
            "Failure"
        )

except RuntimeError:
    print(
        "🚨 Outer handler"
    )


# ============================================================
# ⚠️ 37 — Common Mistake Awareness
# ============================================================

print("\n⚠️ COMMON MISTAKES")

print("1️⃣ ❌ Accidentally returning True from __exit__.")
print("2️⃣ ❌ Forgetting finally around yield in @contextmanager.")
print("3️⃣ ❌ Reusing one-shot generator context managers.")
print("4️⃣ ❌ Assuming every context manager is reentrant.")
print("5️⃣ ❌ Using suppress(Exception) and hiding real bugs.")
print("6️⃣ ❌ Putting unrelated business logic into cleanup.")
print("7️⃣ ❌ Using process-wide chdir casually in concurrent code.")
print("8️⃣ ❌ Using sync context protocol for async-only resources.")


# ============================================================
# 🧠 38 — Context Manager Master Model
# ============================================================

print("\n" + "=" * 80)
print("🧠 CONTEXT MANAGER MASTER MODEL")
print("=" * 80)

print(
    """
🔗 with
  ↓
__enter__()
  ↓
📦 Resource
  ↓
⚙️ Body
  ↓
__exit__()
  ↓
🧹 Cleanup

Exception:
⚙️ Body
  ↓
💥 Error
  ↓
__exit__(type, value, traceback)
  ↓
├── True  → 🫥 suppress
└── False → 🔁 propagate

@contextmanager:
setup
  ↓
try:
    yield
finally:
    cleanup

async:
async with
  ↓
__aenter__()
  ↓
await body operations
  ↓
__aexit__()
"""
)


# ============================================================
# 🎯 39 — Checklist
# ============================================================

checklist = [
    "🧠 Context manager",
    "with",
    "__enter__",
    "__exit__",
    "🔙 __enter__ return",
    "🛡️ __exit__ suppression",
    "🚨 exception flow",
    "🧹 cleanup",
    "🏗️ class-based manager",
    "🛠️ contextlib",
    "@contextmanager",
    "yield",
    "closing()",
    "suppress()",
    "redirect_stdout()",
    "redirect_stderr()",
    "chdir()",
    "ExitStack",
    "nullcontext()",
    "ContextDecorator",
    "🔒 Lock context",
    "📁 File context",
    "🗄️ transaction context",
    "🧪 temporary resources",
    "📦 nested contexts",
    "🧠 enter/exit order",
    "🔄 reusable managers",
    "⚠️ one-shot managers",
    "🧬 reentrant concept",
    "⚡ async with",
    "__aenter__",
    "__aexit__",
    "@asynccontextmanager",
    "🧵 async resources",
    "🏗️ production patterns",
    "🧪 prediction tracing",
    "⚠️ common mistakes",
]

print("\n🎯 CONTEXT MANAGER CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 80)
print("🚀 Python Context Managers practice completed successfully!")
print("=" * 80)
