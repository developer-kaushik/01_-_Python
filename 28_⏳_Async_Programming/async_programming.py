"""
🐍 Python Async Programming — Deep Dive Runnable Lab

Run:
    python async_programming.py

Covers:
- async def
- coroutine objects
- await
- asyncio.run
- event loop mental model
- sequential vs concurrent execution
- create_task
- gather
- TaskGroup
- timeout / wait_for
- cancellation
- locks
- semaphores
- queues
- async generators
- async comprehensions
- async context managers
- to_thread
- retry/backoff
- backpressure
- fan-out / fan-in
- blocking vs non-blocking
- production-style dashboard example
- output prediction
"""


from __future__ import annotations

import asyncio
import time
from contextlib import asynccontextmanager
from dataclasses import dataclass


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 76)
    print(title)
    print("=" * 76)


# ============================================================
# 01. BASIC ASYNC FUNCTION
# ============================================================

async def hello() -> str:
    print("Hello")
    await asyncio.sleep(0.2)
    print("World")
    return "done"


async def basic_async_demo() -> None:
    section("01 ⚡ Basic async def + await")

    result = await hello()
    print("result:", result)


# ============================================================
# 02. COROUTINE OBJECT
# ============================================================

async def simple_coroutine() -> int:
    return 42


async def coroutine_object_demo() -> None:
    section("02 🌀 Coroutine Object")

    coroutine = simple_coroutine()

    print("coroutine object:", coroutine)
    print("type:", type(coroutine).__name__)

    result = await coroutine
    print("after await:", result)


# ============================================================
# 03. ASYNCIO.RUN
# ============================================================

async def run_entrypoint_demo() -> None:
    section("03 🚀 asyncio.run()")

    print(
        "This file itself uses asyncio.run(main()) "
        "as the application entry point."
    )


# ============================================================
# 04. NON-BLOCKING SLEEP
# ============================================================

async def sleep_worker(name: str, delay: float) -> str:
    print(f"{name} start")
    await asyncio.sleep(delay)
    print(f"{name} end")
    return name


async def non_blocking_sleep_demo() -> None:
    section("04 ⏳ asyncio.sleep()")

    start = time.perf_counter()

    await asyncio.gather(
        sleep_worker("A", 0.3),
        sleep_worker("B", 0.2),
    )

    elapsed = time.perf_counter() - start
    print(f"elapsed ≈ {elapsed:.2f}s")


# ============================================================
# 05. SEQUENTIAL ASYNC
# ============================================================

async def sequential_demo() -> None:
    section("05 🐢 Sequential Async")

    start = time.perf_counter()

    a = await sleep_worker("A", 0.3)
    b = await sleep_worker("B", 0.2)

    elapsed = time.perf_counter() - start

    print("results:", a, b)
    print(f"elapsed ≈ {elapsed:.2f}s")


# ============================================================
# 06. CREATE TASK
# ============================================================

async def create_task_demo() -> None:
    section("06 🪄 asyncio.create_task()")

    task_a = asyncio.create_task(
        sleep_worker("Task-A", 0.4)
    )

    task_b = asyncio.create_task(
        sleep_worker("Task-B", 0.2)
    )

    print("tasks created")

    result_a = await task_a
    result_b = await task_b

    print("results:", result_a, result_b)


# ============================================================
# 07. GATHER
# ============================================================

async def gather_demo() -> None:
    section("07 ⚡ asyncio.gather()")

    start = time.perf_counter()

    results = await asyncio.gather(
        sleep_worker("A", 0.4),
        sleep_worker("B", 0.2),
        sleep_worker("C", 0.3),
    )

    elapsed = time.perf_counter() - start

    print("results:", results)
    print(f"elapsed ≈ {elapsed:.2f}s")


# ============================================================
# 08. GATHER EXCEPTIONS
# ============================================================

async def successful_job() -> str:
    await asyncio.sleep(0.1)
    return "success"


async def failing_job() -> str:
    await asyncio.sleep(0.05)
    raise ValueError("something went wrong")


async def gather_exception_demo() -> None:
    section("08 🚨 gather() Exceptions")

    try:
        await asyncio.gather(
            successful_job(),
            failing_job(),
        )
    except ValueError as exc:
        print("caught:", exc)

    print("\nWith return_exceptions=True:")

    results = await asyncio.gather(
        successful_job(),
        failing_job(),
        return_exceptions=True,
    )

    for result in results:
        print(type(result).__name__, "→", result)


# ============================================================
# 09. TASKGROUP
# ============================================================

async def taskgroup_demo() -> None:
    section("09 🏗️ asyncio.TaskGroup")

    async with asyncio.TaskGroup() as group:
        task_a = group.create_task(
            sleep_worker("A", 0.3)
        )
        task_b = group.create_task(
            sleep_worker("B", 0.2)
        )
        task_c = group.create_task(
            sleep_worker("C", 0.1)
        )

    print("group results:")
    print(task_a.result())
    print(task_b.result())
    print(task_c.result())


# ============================================================
# 10. TIMEOUT
# ============================================================

async def slow_operation() -> str:
    await asyncio.sleep(0.5)
    return "finished"


async def timeout_demo() -> None:
    section("10 ⏰ asyncio.timeout()")

    try:
        async with asyncio.timeout(0.2):
            result = await slow_operation()

        print(result)
    except TimeoutError:
        print("operation timed out")


# ============================================================
# 11. WAIT_FOR
# ============================================================

async def wait_for_demo() -> None:
    section("11 ⏰ asyncio.wait_for()")

    try:
        result = await asyncio.wait_for(
            slow_operation(),
            timeout=0.2,
        )
        print(result)
    except TimeoutError:
        print("wait_for timed out")


# ============================================================
# 12. CANCELLATION
# ============================================================

async def cancellable_worker() -> None:
    print("worker: starting")

    try:
        for step in range(10):
            print("worker: step", step)
            await asyncio.sleep(0.1)

    except asyncio.CancelledError:
        print("worker: cancellation received")
        raise

    finally:
        print("worker: cleanup")


async def cancellation_demo() -> None:
    section("12 🛑 Task Cancellation")

    task = asyncio.create_task(
        cancellable_worker()
    )

    await asyncio.sleep(0.25)

    print("main: cancelling task")
    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        print("main: task cancelled")


# ============================================================
# 13. LOCK
# ============================================================

shared_counter = 0


async def unsafe_increment() -> None:
    global shared_counter

    current = shared_counter
    await asyncio.sleep(0)
    shared_counter = current + 1


async def safe_increment(lock: asyncio.Lock) -> None:
    global shared_counter

    async with lock:
        current = shared_counter
        await asyncio.sleep(0)
        shared_counter = current + 1


async def lock_demo() -> None:
    section("13 🔐 asyncio.Lock")

    global shared_counter

    shared_counter = 0

    await asyncio.gather(
        unsafe_increment(),
        unsafe_increment(),
        unsafe_increment(),
    )

    print("without lock:", shared_counter)

    shared_counter = 0

    lock = asyncio.Lock()

    await asyncio.gather(
        safe_increment(lock),
        safe_increment(lock),
        safe_increment(lock),
    )

    print("with lock:", shared_counter)


# ============================================================
# 14. SEMAPHORE
# ============================================================

active_requests = 0
max_active_requests = 0


async def limited_request(
    name: str,
    semaphore: asyncio.Semaphore,
) -> str:
    global active_requests, max_active_requests

    async with semaphore:
        active_requests += 1
        max_active_requests = max(
            max_active_requests,
            active_requests,
        )

        print(
            f"{name} entered | active={active_requests}"
        )

        await asyncio.sleep(0.1)

        active_requests -= 1

        print(
            f"{name} leaving | active={active_requests}"
        )

    return name


async def semaphore_demo() -> None:
    section("14 🚦 asyncio.Semaphore")

    global active_requests, max_active_requests

    active_requests = 0
    max_active_requests = 0

    semaphore = asyncio.Semaphore(2)

    results = await asyncio.gather(
        *[
            limited_request(f"Request-{i}", semaphore)
            for i in range(6)
        ]
    )

    print("results:", results)
    print("maximum concurrent active:", max_active_requests)


# ============================================================
# 15. QUEUE
# ============================================================

async def producer(
    queue: asyncio.Queue[int],
) -> None:
    section_items = [10, 20, 30, 40, 50]

    for item in section_items:
        await queue.put(item)
        print("produced:", item)
        await asyncio.sleep(0.05)

    print("producer: done")


async def consumer(
    name: str,
    queue: asyncio.Queue[int],
) -> None:
    while True:
        item = await queue.get()

        try:
            if item == -1:
                print(f"{name}: stopping")
                return

            print(f"{name}: processing {item}")
            await asyncio.sleep(0.1)

        finally:
            queue.task_done()


async def queue_demo() -> None:
    section("15 📦 asyncio.Queue")

    queue: asyncio.Queue[int] = asyncio.Queue()

    worker_task = asyncio.create_task(
        consumer("Worker-1", queue)
    )

    await producer(queue)

    await queue.put(-1)
    await queue.join()
    await worker_task

    print("queue pipeline complete")


# ============================================================
# 16. MULTI-WORKER QUEUE
# ============================================================

async def multi_worker_queue_demo() -> None:
    section("16 👷 Multi-Worker Queue")

    queue: asyncio.Queue[int] = asyncio.Queue()

    workers = [
        asyncio.create_task(
            consumer(f"Worker-{i}", queue)
        )
        for i in range(3)
    ]

    for item in range(1, 10):
        await queue.put(item)

    for _ in workers:
        await queue.put(-1)

    await queue.join()

    for worker in workers:
        await worker

    print("all workers stopped")


# ============================================================
# 17. ASYNC GENERATOR
# ============================================================

async def number_stream(limit: int):
    for number in range(limit):
        await asyncio.sleep(0.05)
        yield number


async def async_generator_demo() -> None:
    section("17 🌊 Async Generator")

    async for number in number_stream(5):
        print("received:", number)


# ============================================================
# 18. ASYNC COMPREHENSION
# ============================================================

async def async_comprehension_demo() -> None:
    section("18 🔄 Async Comprehension")

    values = [
        number * 10
        async for number in number_stream(5)
    ]

    print("values:", values)


# ============================================================
# 19. ASYNC CONTEXT MANAGER
# ============================================================

class AsyncResource:
    async def __aenter__(self) -> "AsyncResource":
        print("resource: OPEN")
        await asyncio.sleep(0.05)
        return self

    async def __aexit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ) -> None:
        print("resource: CLOSE")
        await asyncio.sleep(0.05)

    async def use(self) -> str:
        await asyncio.sleep(0.05)
        return "resource used"


async def async_context_manager_demo() -> None:
    section("19 🔗 Async Context Manager")

    async with AsyncResource() as resource:
        result = await resource.use()
        print(result)


# ============================================================
# 20. ASYNCCONTEXTMANAGER DECORATOR
# ============================================================

@asynccontextmanager
async def managed_resource():
    print("decorator manager: OPEN")

    try:
        yield "managed-value"

    finally:
        print("decorator manager: CLOSE")


async def asynccontextmanager_demo() -> None:
    section("20 🪄 @asynccontextmanager")

    async with managed_resource() as value:
        print("inside:", value)


# ============================================================
# 21. TO_THREAD
# ============================================================

def blocking_function(value: int) -> int:
    print("blocking function: running in thread")
    time.sleep(0.2)
    return value * 2


async def to_thread_demo() -> None:
    section("21 🧵 asyncio.to_thread()")

    start = time.perf_counter()

    result = await asyncio.to_thread(
        blocking_function,
        21,
    )

    elapsed = time.perf_counter() - start

    print("result:", result)
    print(f"elapsed ≈ {elapsed:.2f}s")


# ============================================================
# 22. RETRY + BACKOFF
# ============================================================

class TemporaryError(Exception):
    """Transient failure for retry demonstration."""


async def unstable_operation(
    state: dict[str, int],
) -> str:
    state["attempt"] += 1

    if state["attempt"] < 3:
        raise TemporaryError(
            f"temporary failure on attempt {state['attempt']}"
        )

    return "success"


async def retry(
    operation,
    attempts: int = 3,
) -> str:
    for attempt_number in range(1, attempts + 1):
        try:
            return await operation()

        except TemporaryError:
            if attempt_number == attempts:
                raise

            delay = 0.05 * (2 ** (attempt_number - 1))
            print(
                f"retrying after {delay:.2f}s "
                f"(attempt {attempt_number})"
            )

            await asyncio.sleep(delay)

    raise RuntimeError("unreachable")


async def retry_demo() -> None:
    section("22 🔁 Retry + Backoff")

    state = {"attempt": 0}

    result = await retry(
        lambda: unstable_operation(state),
        attempts=3,
    )

    print("result:", result)
    print("total attempts:", state["attempt"])


# ============================================================
# 23. BACKPRESSURE WITH BOUNDED QUEUE
# ============================================================

async def backpressure_demo() -> None:
    section("23 🌊 Backpressure")

    queue: asyncio.Queue[int] = asyncio.Queue(maxsize=2)

    async def producer_with_pressure() -> None:
        for item in range(6):
            print("producer wants:", item)
            await queue.put(item)
            print(
                "producer queued:",
                item,
                "| queue size:",
                queue.qsize(),
            )

        await queue.put(-1)

    async def slow_consumer() -> None:
        while True:
            item = await queue.get()

            try:
                if item == -1:
                    print("consumer stopping")
                    return

                print(
                    "consumer processing:",
                    item,
                    "| queue size:",
                    queue.qsize(),
                )

                await asyncio.sleep(0.15)

            finally:
                queue.task_done()

    consumer_task = asyncio.create_task(
        slow_consumer()
    )

    await producer_with_pressure()
    await queue.join()
    await consumer_task

    print(
        "bounded queue prevents unlimited producer buffering."
    )


# ============================================================
# 24. FAN-OUT / FAN-IN
# ============================================================

async def fetch_profile(user_id: int) -> dict:
    await asyncio.sleep(0.12)
    return {
        "id": user_id,
        "name": "Kaushik",
    }


async def fetch_posts(user_id: int) -> list[str]:
    await asyncio.sleep(0.20)
    return [
        "post-1",
        "post-2",
    ]


async def fetch_recommendations(
    user_id: int,
) -> list[str]:
    await asyncio.sleep(0.08)
    return [
        "python",
        "ai",
    ]


async def fanout_fanin_demo() -> None:
    section("24 🔀 Fan-out / Fan-in")

    profile, posts, recommendations = await asyncio.gather(
        fetch_profile(1),
        fetch_posts(1),
        fetch_recommendations(1),
    )

    dashboard = {
        "profile": profile,
        "posts": posts,
        "recommendations": recommendations,
    }

    print("dashboard:", dashboard)


# ============================================================
# 25. PRODUCTION DASHBOARD WITH TASKGROUP
# ============================================================

@dataclass
class Dashboard:
    profile: dict
    posts: list[str]
    recommendations: list[str]


async def build_dashboard(user_id: int) -> Dashboard:
    async with asyncio.TaskGroup() as group:
        profile_task = group.create_task(
            fetch_profile(user_id)
        )

        posts_task = group.create_task(
            fetch_posts(user_id)
        )

        recommendations_task = group.create_task(
            fetch_recommendations(user_id)
        )

    return Dashboard(
        profile=profile_task.result(),
        posts=posts_task.result(),
        recommendations=recommendations_task.result(),
    )


async def production_dashboard_demo() -> None:
    section("25 🏗️ Production Dashboard")

    start = time.perf_counter()

    dashboard = await build_dashboard(101)

    elapsed = time.perf_counter() - start

    print("dashboard:", dashboard)
    print(f"elapsed ≈ {elapsed:.2f}s")


# ============================================================
# 26. TASK RESULT / STATUS
# ============================================================

async def task_status_demo() -> None:
    section("26 📊 Task State")

    task = asyncio.create_task(
        asyncio.sleep(0.1, result="done")
    )

    print("done before await:", task.done())

    result = await task

    print("result:", result)
    print("done after await:", task.done())
    print("cancelled:", task.cancelled())
    print("result again:", task.result())


# ============================================================
# 27. WAITING FOR FIRST COMPLETIONS
# ============================================================

async def wait_demo() -> None:
    section("27 ⏳ asyncio.wait()")

    tasks = [
        asyncio.create_task(
            sleep_worker("A", 0.15)
        ),
        asyncio.create_task(
            sleep_worker("B", 0.05)
        ),
        asyncio.create_task(
            sleep_worker("C", 0.10)
        ),
    ]

    done, pending = await asyncio.wait(
        tasks,
        return_when=asyncio.FIRST_COMPLETED,
    )

    print("done count:", len(done))
    print("pending count:", len(pending))

    for task in pending:
        task.cancel()

    await asyncio.gather(
        *pending,
        return_exceptions=True,
    )

    print("remaining tasks cancelled")


# ============================================================
# 28. ASYNC EVENT
# ============================================================

async def event_demo() -> None:
    section("28 📣 asyncio.Event")

    event = asyncio.Event()

    async def waiter() -> None:
        print("waiter: waiting")
        await event.wait()
        print("waiter: received signal")

    task = asyncio.create_task(waiter())

    await asyncio.sleep(0.1)

    print("main: setting event")
    event.set()

    await task


# ============================================================
# 29. ASYNC CONDITION
# ============================================================

async def condition_demo() -> None:
    section("29 🚦 asyncio.Condition")

    condition = asyncio.Condition()
    shared: list[str] = []

    async def consumer() -> None:
        async with condition:
            await condition.wait_for(shared.__len__)
            print("consumer received:", shared[0])

    async def producer() -> None:
        await asyncio.sleep(0.1)

        async with condition:
            shared.append("data-ready")
            condition.notify_all()

    await asyncio.gather(
        consumer(),
        producer(),
    )


# ============================================================
# 30. CPU-BOUND WARNING
# ============================================================

def cpu_heavy_sync(limit: int) -> int:
    total = 0

    for number in range(limit):
        total += number * number

    return total


async def cpu_bound_demo() -> None:
    section("30 🧮 CPU-Bound Work")

    start = time.perf_counter()

    result = cpu_heavy_sync(200_000)

    elapsed = time.perf_counter() - start

    print("result:", result)
    print(
        f"sync CPU work elapsed ≈ {elapsed:.4f}s"
    )

    print(
        "\n🧠 Making a CPU-heavy function `async def` "
        "does not automatically make it parallel."
    )


# ============================================================
# 31. BLOCKING CALL WARNING
# ============================================================

async def blocking_call_warning_demo() -> None:
    section("31 🚨 Blocking Call Warning")

    print(
        """
Bad inside async code:

    time.sleep(5)

Why?
    It blocks the event-loop thread.

Better for an async timer:
    await asyncio.sleep(5)

For a blocking sync function:
    await asyncio.to_thread(blocking_function)
"""
    )


# ============================================================
# 32. COROUTINE VS TASK
# ============================================================

async def coroutine_vs_task_demo() -> None:
    section("32 🌀 Coroutine vs Task")

    async def work() -> str:
        await asyncio.sleep(0.1)
        return "done"

    coroutine = work()

    print("coroutine created:", coroutine)

    task = asyncio.create_task(work())

    print("task created:", task)

    print("coroutine result:", await coroutine)
    print("task result:", await task)


# ============================================================
# 33. STRUCTURED CONCURRENCY
# ============================================================

async def structured_concurrency_demo() -> None:
    section("33 🧱 Structured Concurrency")

    async with asyncio.TaskGroup() as group:
        group.create_task(
            sleep_worker("Child-A", 0.12)
        )

        group.create_task(
            sleep_worker("Child-B", 0.08)
        )

    print(
        "TaskGroup scope ended only after child tasks completed."
    )


# ============================================================
# 34. RETRY + TIMEOUT COMBINATION
# ============================================================

async def timeout_retry_demo() -> None:
    section("34 ⏰ Timeout + Retry")

    attempt_number = 0

    async def operation() -> str:
        nonlocal attempt_number
        attempt_number += 1

        if attempt_number < 2:
            await asyncio.sleep(0.3)
        else:
            await asyncio.sleep(0.05)

        return "success"

    for current_attempt in range(1, 4):
        try:
            async with asyncio.timeout(0.1):
                result = await operation()

            print("success:", result)
            break

        except TimeoutError:
            print(
                f"attempt {current_attempt} timed out"
            )

            if current_attempt == 3:
                raise

            await asyncio.sleep(
                0.05 * current_attempt
            )


# ============================================================
# 35. OUTPUT PREDICTION
# ============================================================

async def prediction_demo() -> None:
    section("35 🎯 Output Prediction")

    print(
        """
Q1:
async def hello():
    print("hello")

value = hello()

What is value?
→ coroutine object

Q2:
async def work():
    await asyncio.sleep(1)
    return 10

asyncio.create_task(work())

What happened?
→ coroutine was scheduled as a Task.

Q3:
await asyncio.gather(
    task_a(),
    task_b(),
)

Independent I/O often overlaps.

Q4:
time.sleep(5) inside async code?

→ event loop thread can be blocked.

Q5:
task.cancel()

→ cancellation is requested; cleanup/cancellation handling
   happens through the coroutine's cancellation flow.
"""
    )


# ============================================================
# 36. COMMON MISTAKES
# ============================================================

async def common_mistakes_demo() -> None:
    section("36 🚨 Common Mistakes")

    print(
        """
❌ Calling a coroutine and forgetting to await/schedule it.

❌ Using time.sleep() in an async path.

❌ Assuming async automatically makes CPU work faster.

❌ Creating unbounded numbers of tasks.

❌ Ignoring cancellation.

❌ Ignoring task exceptions.

❌ Using a blocking database/HTTP client directly inside the
   event loop.

❌ Treating create_task() as a durable background-job queue.

❌ Retrying everything without timeout, limits, backoff,
   jitter, idempotency and error classification.

❌ Building unbounded queues and ignoring backpressure.
"""
    )


# ============================================================
# 37. MASTER SUMMARY
# ============================================================

async def mastery_summary() -> None:
    section("37 🏆 Async Programming Master Mental Model")

    print(
        """
async def
   ↓
coroutine
   ↓
await
   ↓
event loop
   ↓
Task scheduling
   ├── create_task()
   ├── gather()
   └── TaskGroup
   ↓
I/O wait
   ↓
other tasks progress
   ↓
resume
   ↓
result

Control:
   ├── timeout
   ├── cancellation
   ├── Lock
   ├── Semaphore
   ├── Queue
   └── Event / Condition

Streaming:
   ├── async generator
   ├── async for
   └── async comprehension

Resource lifecycle:
   └── async with

Blocking compatibility:
   └── asyncio.to_thread()

CPU-heavy:
   └── processes / CPU-oriented execution strategy
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

async def main() -> None:
    await basic_async_demo()
    await coroutine_object_demo()
    await run_entrypoint_demo()
    await non_blocking_sleep_demo()
    await sequential_demo()
    await create_task_demo()
    await gather_demo()
    await gather_exception_demo()
    await taskgroup_demo()
    await timeout_demo()
    await wait_for_demo()
    await cancellation_demo()
    await lock_demo()
    await semaphore_demo()
    await queue_demo()
    await multi_worker_queue_demo()
    await async_generator_demo()
    await async_comprehension_demo()
    await async_context_manager_demo()
    await asynccontextmanager_demo()
    await to_thread_demo()
    await retry_demo()
    await backpressure_demo()
    await fanout_fanin_demo()
    await production_dashboard_demo()
    await task_status_demo()
    await wait_demo()
    await event_demo()
    await condition_demo()
    await cpu_bound_demo()
    await blocking_call_warning_demo()
    await coroutine_vs_task_demo()
    await structured_concurrency_demo()
    await timeout_retry_demo()
    await prediction_demo()
    await common_mistakes_demo()
    await mastery_summary()


if __name__ == "__main__":
    asyncio.run(main())
