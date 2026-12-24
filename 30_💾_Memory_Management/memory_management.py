"""
🐍 Python Memory Management — Deep Dive Runnable Lab

Run:
    python memory_management.py

Covers:
- names / references / objects
- id() and identity
- aliasing
- shallow vs deep copy
- reference counting experiments on CPython
- del and object lifetime
- cyclic references
- gc module
- weak references
- WeakKeyDictionary / WeakValueDictionary
- cache retention
- lru_cache
- closures retaining data
- __slots__
- dataclass(slots=True)
- string interning experiment
- sys.getsizeof()
- tracemalloc
- generators and lazy memory
- unnecessary copies
- bounded caches / queues
- async task retention concept
- process memory concept
- finalizer caveats
- memory leak investigation
- output prediction
"""

from __future__ import annotations

import copy
import gc
import sys
import tracemalloc
import weakref
from dataclasses import dataclass
from functools import lru_cache
from typing import Any


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


class Tracked:
    """Simple object whose construction/destruction can be observed."""

    def __init__(self, name: str):
        self.name = name
        print(f"Tracked({self.name}) created")

    def __repr__(self) -> str:
        return f"Tracked({self.name!r})"

    def __del__(self) -> None:
        # Demonstration only. Do not use __del__ for critical resource cleanup.
        print(f"Tracked({self.name}) __del__ called")


def attempt(label: str, func) -> None:
    try:
        result = func()
        print(f"{label}: {result}")
    except Exception as exc:
        print(f"{label}: {type(exc).__name__}: {exc}")


# ============================================================
# 01. NAME -> REFERENCE -> OBJECT
# ============================================================

def names_references_demo() -> None:
    section("01 🔗 Name → Reference → Object")

    values = [1, 2, 3]

    print("values:", values)
    print("type:", type(values).__name__)
    print("id:", id(values))

    alias = values

    print("alias is values:", alias is values)

    values.append(4)

    print("values:", values)
    print("alias:", alias)

    print(
        "\n🧠 Assignment created another reference to the same list."
    )


# ============================================================
# 02. IDENTITY VS EQUALITY
# ============================================================

def identity_demo() -> None:
    section("02 🆔 Identity vs Equality")

    first = [1, 2]
    second = [1, 2]
    alias = first

    print("first == second:", first == second)
    print("first is second:", first is second)
    print("first is alias:", first is alias)

    print("id(first):", id(first))
    print("id(second):", id(second))
    print("id(alias):", id(alias))


# ============================================================
# 03. ASSIGNMENT DOES NOT COPY
# ============================================================

def assignment_demo() -> None:
    section("03 📌 Assignment Does Not Copy")

    a = ["python", "ai"]
    b = a

    b.append("ml")

    print("a:", a)
    print("b:", b)
    print("same object:", a is b)


# ============================================================
# 04. SHALLOW COPY
# ============================================================

def shallow_copy_demo() -> None:
    section("04 🪞 Shallow Copy")

    original = [[1, 2], [3, 4]]
    shallow = original.copy()

    print("outer same?:", original is shallow)
    print("inner same?:", original[0] is shallow[0])

    shallow[0].append(99)

    print("original:", original)
    print("shallow:", shallow)


# ============================================================
# 05. DEEP COPY
# ============================================================

def deep_copy_demo() -> None:
    section("05 🪆 Deep Copy")

    original = [[1, 2], [3, 4]]
    deep = copy.deepcopy(original)

    print("outer same?:", original is deep)
    print("inner same?:", original[0] is deep[0])

    deep[0].append(99)

    print("original:", original)
    print("deep:", deep)


# ============================================================
# 06. MUTABLE VS IMMUTABLE
# ============================================================

def mutability_demo() -> None:
    section("06 🔄 Mutable vs Immutable")

    number = 10
    text = "hello"
    items = [1, 2]

    print("number id:", id(number))
    number += 1
    print("new number id:", id(number))

    print("text id:", id(text))
    text += " world"
    print("new text id:", id(text))

    print("list id:", id(items))
    items.append(3)
    print("same list id after mutation:", id(items))

    print(
        "\n🧠 Rebinding immutable values commonly creates/binds "
        "to another object; mutating a list changes the existing object."
    )


# ============================================================
# 07. CPYTHON REFERENCE COUNT
# ============================================================

def refcount_demo() -> None:
    section("07 🧮 CPython Reference Count Experiment")

    value = []

    print(
        "sys.getrefcount(value):",
        sys.getrefcount(value),
    )

    alias = value

    print(
        "after alias:",
        sys.getrefcount(value),
    )

    del alias

    print(
        "after del alias:",
        sys.getrefcount(value),
    )

    print(
        "\n⚠️ This is a CPython implementation experiment. "
        "getrefcount() itself temporarily creates another reference."
    )


# ============================================================
# 08. DEL REMOVES BINDING
# ============================================================

def del_binding_demo() -> None:
    section("08 🗑️ del Removes a Binding")

    obj = [1, 2, 3]
    other = obj

    print("before del:", other)

    del obj

    print("after del obj:", other)
    print("object still alive via other")


# ============================================================
# 09. OBJECT LIFETIME
# ============================================================

def object_lifetime_demo() -> None:
    section("09 ♻️ Object Lifetime")

    print("Creating object inside local scope...")

    def create() -> None:
        item = Tracked("temporary")
        print("inside scope:", item)

    create()

    print(
        "After function returns, object may be finalized "
        "according to runtime implementation/lifetime rules."
    )


# ============================================================
# 10. CYCLIC REFERENCE
# ============================================================

class Node:
    def __init__(self, name: str):
        self.name = name
        self.other: Node | None = None

    def __repr__(self) -> str:
        return f"Node({self.name!r})"


def cyclic_reference_demo() -> None:
    section("10 🔄 Cyclic Reference")

    a = Node("A")
    b = Node("B")

    a.other = b
    b.other = a

    print("a:", a)
    print("b:", b)
    print("a.other:", a.other)
    print("b.other:", b.other)

    del a
    del b

    print(
        "External names removed; cyclic GC can detect unreachable cycles."
    )

    collected = gc.collect()

    print("gc.collect():", collected)


# ============================================================
# 11. GC STATUS
# ============================================================

def gc_demo() -> None:
    section("11 🧹 gc Module")

    print("gc enabled:", gc.isenabled())
    print("thresholds:", gc.get_threshold())

    before = gc.get_count()
    print("generation counts before:", before)

    collected = gc.collect()

    after = gc.get_count()
    print("explicit collection:", collected)
    print("generation counts after:", after)


# ============================================================
# 12. WEAK REFERENCE
# ============================================================

class User:
    def __init__(self, name: str):
        self.name = name

    def __repr__(self) -> str:
        return f"User({self.name!r})"


def weakref_demo() -> None:
    section("12 🌿 Weak Reference")

    user = User("Kaushik")
    reference = weakref.ref(user)

    print("strong object:", user)
    print("weak reference:", reference())
    print("same object:", reference() is user)

    del user

    print("after deleting strong reference:")
    print("weak reference:", reference())


# ============================================================
# 13. WEAK KEY DICTIONARY
# ============================================================

def weak_key_dictionary_demo() -> None:
    section("13 🗝️ WeakKeyDictionary")

    class Widget:
        def __init__(self, name: str):
            self.name = name

        def __repr__(self) -> str:
            return f"Widget({self.name!r})"

    first = Widget("first")
    second = Widget("second")

    metadata = weakref.WeakKeyDictionary()

    metadata[first] = {"color": "blue"}
    metadata[second] = {"color": "red"}

    print("metadata size:", len(metadata))
    print("first:", metadata[first])

    del first
    gc.collect()

    print(
        "metadata size after first deletion:",
        len(metadata),
    )
    print("second still present:", second in metadata)


# ============================================================
# 14. WEAK VALUE DICTIONARY
# ============================================================

def weak_value_dictionary_demo() -> None:
    section("14 💧 WeakValueDictionary")

    cache = weakref.WeakValueDictionary()

    first = User("A")
    second = User("B")

    cache["first"] = first
    cache["second"] = second

    print("cache keys:", list(cache.keys()))

    del first
    gc.collect()

    print(
        "cache keys after first deletion:",
        list(cache.keys()),
    )

    print(
        "second still alive:",
        cache["second"],
    )


# ============================================================
# 15. LRU CACHE
# ============================================================

@lru_cache(maxsize=3)
def expensive_square(value: int) -> int:
    print(f"calculating square({value})")
    return value * value


def lru_cache_demo() -> None:
    section("15 🗃️ Bounded Cache with lru_cache")

    for value in [2, 2, 3, 4, 5, 2]:
        print(value, "→", expensive_square(value))

    print("cache_info:", expensive_square.cache_info())


# ============================================================
# 16. CACHE RETENTION
# ============================================================

def unbounded_cache_demo() -> None:
    section("16 🚨 Unbounded Cache Retention")

    cache: dict[int, list[int]] = {}

    for number in range(1000):
        cache[number] = list(range(100))

    print("cache entries:", len(cache))
    print(
        "🧠 Strong references inside the cache keep those lists alive "
        "until entries are removed."
    )

    # Bounded/evicted cache design is preferable for growing workloads.


# ============================================================
# 17. CLOSURE RETENTION
# ============================================================

def closure_retention_demo() -> None:
    section("17 🧲 Closure Retention")

    large_data = list(range(100_000))

    def make_handler(data: list[int]):
        def handler(index: int) -> int:
            return data[index]

        return handler

    handler = make_handler(large_data)

    print("handler result:", handler(999))
    print(
        "The returned function retains access to the captured data."
    )

    del large_data

    print(
        "large_data name deleted, but closure still owns the captured object."
    )


# ============================================================
# 18. __SLOTS__
# ============================================================

class NormalUser:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age


class SlottedUser:
    __slots__ = ("name", "age")

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age


def slots_demo() -> None:
    section("18 🪶 __slots__")

    normal = NormalUser("Kaushik", 25)
    slotted = SlottedUser("Kaushik", 25)

    print("normal has __dict__:", hasattr(normal, "__dict__"))
    print("slotted has __dict__:", hasattr(slotted, "__dict__"))

    attempt(
        "add arbitrary attr to slotted",
        lambda: setattr(slotted, "city", "Delhi"),
    )


# ============================================================
# 19. DATACLASS SLOTS
# ============================================================

@dataclass(slots=True)
class SlottedRecord:
    name: str
    age: int


def dataclass_slots_demo() -> None:
    section("19 🧩 dataclass(slots=True)")

    record = SlottedRecord("Kaushik", 25)

    print("record:", record)
    print("has __dict__:", hasattr(record, "__dict__"))

    attempt(
        "add new field",
        lambda: setattr(record, "city", "Delhi"),
    )


# ============================================================
# 20. STRING INTERNING
# ============================================================

def interning_demo() -> None:
    section("20 🔤 String Interning")

    import sys

    first = sys.intern("some_repeated_identifier")
    second = sys.intern("some_repeated_identifier")

    print("first == second:", first == second)
    print("first is second:", first is second)

    print(
        "🧠 Explicit interning can reuse equal strings, "
        "but it should be used only when the workload benefits."
    )


# ============================================================
# 21. SMALL INTEGER REUSE / IDENTITY WARNING
# ============================================================

def integer_identity_demo() -> None:
    section("21 🔢 Integer Identity Warning")

    a = 10
    b = 10

    print("a == b:", a == b)
    print("a is b:", a is b)

    print(
        "\n⚠️ CPython may reuse/cache some integers. "
        "Never use `is` as a generic numeric equality check."
    )


# ============================================================
# 22. SYS.GETSIZEOF
# ============================================================

def getsizeof_demo() -> None:
    section("22 📏 sys.getsizeof()")

    numbers = [1, 2, 3]
    nested = [[1, 2], [3, 4]]

    print("numbers immediate size:", sys.getsizeof(numbers))
    print("nested immediate size:", sys.getsizeof(nested))
    print("integer immediate size:", sys.getsizeof(1))

    print(
        "\n🧠 getsizeof() measures the object's immediate runtime size; "
        "it is not a recursive deep object-graph size calculator."
    )


# ============================================================
# 23. TRACEMALLOC BASIC
# ============================================================

def tracemalloc_basic_demo() -> None:
    section("23 🔬 tracemalloc Basic")

    tracemalloc.start()

    before = tracemalloc.take_snapshot()

    data = [
        {
            "id": number,
            "payload": "x" * 100,
        }
        for number in range(10_000)
    ]

    after = tracemalloc.take_snapshot()

    stats = after.compare_to(
        before,
        "lineno",
    )

    print("top allocation sites:")

    for stat in stats[:5]:
        print(stat)

    print("data length:", len(data))

    del data
    tracemalloc.stop()


# ============================================================
# 24. TRACEMALLOC CURRENT / PEAK
# ============================================================

def tracemalloc_peak_demo() -> None:
    section("24 📈 tracemalloc Current / Peak")

    tracemalloc.start()

    data = [
        "payload" * 100
        for _ in range(5_000)
    ]

    current, peak = tracemalloc.get_traced_memory()

    print(
        "current traced memory:",
        current,
    )

    print(
        "peak traced memory:",
        peak,
    )

    del data
    tracemalloc.stop()


# ============================================================
# 25. GENERATOR VS LIST
# ============================================================

def generator_memory_demo() -> None:
    section("25 🌊 Generator vs List")

    list_values = [
        number * 2
        for number in range(100_000)
    ]

    generator_values = (
        number * 2
        for number in range(100_000)
    )

    print(
        "list immediate size:",
        sys.getsizeof(list_values),
    )

    print(
        "generator immediate size:",
        sys.getsizeof(generator_values),
    )

    print("first generator value:", next(generator_values))
    print("second generator value:", next(generator_values))

    del list_values
    del generator_values


# ============================================================
# 26. AVOIDING UNNECESSARY COPIES
# ============================================================

def unnecessary_copy_demo() -> None:
    section("26 ✂️ Avoid Unnecessary Copies")

    original = list(range(10_000))

    copied = original[:]

    print("same object:", original is copied)
    print("original length:", len(original))
    print("copied length:", len(copied))

    print(
        "\n🧠 Slices create a new container. For huge collections, "
        "unnecessary copies can significantly increase peak memory."
    )


# ============================================================
# 27. STREAMING CHUNKS
# ============================================================

def chunk_stream(
    total: int,
    chunk_size: int,
):
    for start in range(0, total, chunk_size):
        yield range(
            start,
            min(start + chunk_size, total),
        )


def streaming_demo() -> None:
    section("27 🌊 Streaming / Chunk Processing")

    total = 100_000

    processed = 0

    for chunk in chunk_stream(
        total,
        chunk_size=10_000,
    ):
        chunk_count = sum(1 for _ in chunk)
        processed += chunk_count

        print(
            "processed chunk:",
            chunk_count,
            "| total:",
            processed,
        )

    print("all processed:", processed)


# ============================================================
# 28. FINALIZER CAVEAT
# ============================================================

def finalizer_demo() -> None:
    section("28 ⚠️ __del__ Caveat")

    print(
        """
`__del__` can be useful for experiments, but it is not a reliable
replacement for deterministic resource management.

For files, sockets, DB connections etc. prefer:

    with resource:
        ...

or:

    try:
        ...
    finally:
        cleanup()
"""
    )


# ============================================================
# 29. RETENTION THROUGH LIST
# ============================================================

def strong_reference_retention_demo() -> None:
    section("29 🧲 Strong Reference Retention")

    retained: list[Tracked] = []

    obj = Tracked("retained")

    retained.append(obj)

    del obj

    print(
        "object name deleted, but retained list still owns it."
    )

    retained.clear()
    gc.collect()

    print("retained list cleared")


# ============================================================
# 30. RETENTION THROUGH CALLBACK
# ============================================================

def callback_retention_demo() -> None:
    section("30 📣 Callback Retention")

    callbacks: list[Any] = []

    payload = bytearray(500_000)

    def callback() -> int:
        return len(payload)

    callbacks.append(callback)

    del payload
    gc.collect()

    print(
        "callback still returns payload length:",
        callbacks[0](),
    )

    print(
        "🧠 Closure captured the payload, so deleting the outer "
        "name did not delete the object."
    )


# ============================================================
# 31. BOUNDED COLLECTION
# ============================================================

def bounded_collection_demo() -> None:
    section("31 📦 Bounded Collection")

    max_items = 5
    cache: list[int] = []

    for value in range(10):
        cache.append(value)

        if len(cache) > max_items:
            cache.pop(0)

    print("bounded cache:", cache)
    print("size:", len(cache))


# ============================================================
# 32. ASYNC TASK RETENTION CONCEPT
# ============================================================

async def async_task_retention_demo() -> None:
    section("32 ⏳ Async Task Retention Concept")

    import asyncio

    async def hold_payload() -> int:
        payload = bytearray(200_000)
        await asyncio.sleep(0.05)
        return len(payload)

    task = asyncio.create_task(hold_payload())

    result = await task

    print("task result:", result)
    print(
        "While the coroutine/task was pending, its local state could "
        "keep referenced objects alive."
    )


# ============================================================
# 33. ASYNC TASKS + MANY OBJECTS
# ============================================================

async def async_task_batch_demo() -> None:
    section("33 ⚡ Async Task Batch")

    import asyncio

    async def worker(number: int) -> int:
        payload = [number] * 1_000
        await asyncio.sleep(0.001)
        return len(payload)

    tasks = [
        asyncio.create_task(worker(number))
        for number in range(100)
    ]

    results = await asyncio.gather(*tasks)

    print("tasks:", len(tasks))
    print("results:", sum(results))


# ============================================================
# 34. PROCESS MEMORY CONCEPT
# ============================================================

def process_memory_demo() -> None:
    section("34 🏎️ Process Memory Concept")

    print(
        """
Separate processes have separate address spaces.

Therefore:

    more worker processes
        ↓
    more baseline process memory

Large objects crossing process boundaries can also involve
serialization/copying costs.

For large-data CPU pipelines consider:
    - chunking
    - shared memory
    - memory maps
    - streaming
"""
    )


# ============================================================
# 35. MEMORY LEAK INVESTIGATION
# ============================================================

def leak_investigation_demo() -> None:
    section("35 🔍 Memory Leak Investigation")

    tracemalloc.start()

    before = tracemalloc.take_snapshot()

    retained: list[bytes] = []

    for _ in range(2_000):
        retained.append(b"x" * 512)

    after = tracemalloc.take_snapshot()

    stats = after.compare_to(
        before,
        "lineno",
    )

    print("largest allocation changes:")

    for stat in stats[:5]:
        print(stat)

    # Simulate cleanup.
    retained.clear()

    del retained

    tracemalloc.stop()


# ============================================================
# 36. OBJECT GRAPH IDEA
# ============================================================

def object_graph_demo() -> None:
    section("36 🕸️ Object Graph")

    user = User("Kaushik")

    profile = {
        "user": user,
        "tags": ["python", "memory"],
    }

    container = [profile]

    print("root container:", container)
    print("profile references user:", profile["user"] is user)
    print("user id:", id(user))

    print(
        "\nGraph concept:"
        "\ncontainer → profile → user"
        "\ncontainer → profile → tags"
    )


# ============================================================
# 37. REACHABILITY
# ============================================================

def reachability_demo() -> None:
    section("37 🌐 Reachability")

    obj = User("Reachable")

    root = {
        "user": obj,
    }

    print("root owns object:", root["user"] is obj)

    del obj

    print(
        "Even after deleting the original name, root still "
        "keeps the object strongly reachable."
    )

    print("root:", root)


# ============================================================
# 38. WEAK VS STRONG CACHE
# ============================================================

def weak_vs_strong_cache_demo() -> None:
    section("38 ⚖️ Strong Cache vs Weak Cache")

    strong_cache: dict[str, User] = {}
    weak_cache = weakref.WeakValueDictionary()

    user = User("Cached")

    strong_cache["user"] = user
    weak_cache["user"] = user

    print("strong cache:", strong_cache)
    print("weak cache:", dict(weak_cache))

    del user
    gc.collect()

    print(
        "strong cache still owns:",
        strong_cache["user"],
    )

    print(
        "weak cache after GC:",
        dict(weak_cache),
    )

    strong_cache.clear()
    gc.collect()


# ============================================================
# 39. COPY COST CONCEPT
# ============================================================

def copy_cost_demo() -> None:
    section("39 💸 Copy Cost")

    data = [
        {
            "id": number,
            "values": list(range(100)),
        }
        for number in range(1_000)
    ]

    shallow = data.copy()
    deep = copy.deepcopy(data)

    print("original objects:", len(data))
    print("shallow objects:", len(shallow))
    print("deep objects:", len(deep))

    print(
        "nested list shared in shallow:",
        data[0]["values"] is shallow[0]["values"],
    )

    print(
        "nested list shared in deep:",
        data[0]["values"] is deep[0]["values"],
    )

    del data
    del shallow
    del deep


# ============================================================
# 40. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("40 🎯 Output Prediction")

    print(
        """
Q1:
a = [1, 2]
b = a
b.append(3)

print(a)

→ [1, 2, 3]

Q2:
a = [[1]]
b = a.copy()
b[0].append(2)

print(a)

→ [[1, 2]]

Q3:
a = [1, 2]
b = copy.deepcopy(a)
b.append(3)

print(a)

→ [1, 2]

Q4:
obj = User("A")
ref = weakref.ref(obj)
del obj

What can ref() return?

→ None once the object has been reclaimed.

Q5:
cache = {}
obj = User("A")
cache["a"] = obj
del obj

Can the object still be alive?

→ Yes. The cache holds a strong reference.

Q6:
sys.getsizeof([[1, 2], [3, 4]])

Does this recursively count every nested integer object?

→ No. It reports the immediate size of the outer object.
"""
    )


# ============================================================
# 41. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("41 🚨 Common Memory Mistakes")

    print(
        """
❌ Thinking assignment copies objects.
❌ Using is instead of == for value comparison.
❌ Assuming del always destroys the object.
❌ Assuming GC means leaks are impossible.
❌ Unbounded dictionaries used as caches.
❌ Long-lived callbacks retaining large objects.
❌ Pending tasks retaining large local state.
❌ Large unnecessary list/deep copies.
❌ Using __del__ for deterministic resource cleanup.
❌ Assuming RSS directly equals Python object memory.
❌ Assuming getsizeof() is a deep memory profiler.
❌ Using weak references without understanding object lifetime.
"""
    )


# ============================================================
# 42. MASTER SUMMARY
# ============================================================

def mastery_summary() -> None:
    section("42 🏆 Memory Management Master Mental Model")

    print(
        """
                    💾 MEMORY
                       │
                 Name / Reference
                       │
                       ↓
                    Object
                       │
               ┌───────┴────────┐
               ↓                ↓
           reachable       unreachable
               │                │
               ↓                ↓
            keep alive      reclaimable
                                 │
                    ┌────────────┴────────────┐
                    ↓                         ↓
              Ref counting                 GC cycles
                (CPython)                    (CPython)
                    │
                    ↓
              Allocator / Heap
                    │
                    ↓
              Process Memory
                    │
                    ↓
                 OS / RSS

Memory leaks usually come from unintended retention:
cache / queue / global / callback / closure / task / registry
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    names_references_demo()
    identity_demo()
    assignment_demo()
    shallow_copy_demo()
    deep_copy_demo()
    mutability_demo()
    refcount_demo()
    del_binding_demo()
    object_lifetime_demo()
    cyclic_reference_demo()
    gc_demo()
    weakref_demo()
    weak_key_dictionary_demo()
    weak_value_dictionary_demo()
    lru_cache_demo()
    unbounded_cache_demo()
    closure_retention_demo()
    slots_demo()
    dataclass_slots_demo()
    interning_demo()
    integer_identity_demo()
    getsizeof_demo()
    tracemalloc_basic_demo()
    tracemalloc_peak_demo()
    generator_memory_demo()
    unnecessary_copy_demo()
    streaming_demo()
    finalizer_demo()
    strong_reference_retention_demo()
    callback_retention_demo()
    bounded_collection_demo()

    import asyncio
    asyncio.run(async_task_retention_demo())
    asyncio.run(async_task_batch_demo())

    process_memory_demo()
    leak_investigation_demo()
    object_graph_demo()
    reachability_demo()
    weak_vs_strong_cache_demo()
    copy_cost_demo()
    prediction_demo()
    common_mistakes_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
