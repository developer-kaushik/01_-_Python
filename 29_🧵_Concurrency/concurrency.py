"""
🐍 Python Concurrency — Deep Dive Runnable Lab

Run:
    python concurrency.py

Covers:
- concurrency vs parallelism
- threading
- thread.start() vs run()
- join()
- race conditions
- Lock / RLock
- Semaphore
- Event
- Condition
- thread-safe Queue
- producer-consumer
- ThreadPoolExecutor
- ProcessPoolExecutor
- Future
- submit() / map()
- callbacks
- multiprocessing
- shared state concepts
- graceful thread shutdown
- bounded concurrency
- async comparison
- Amdahl's law calculation
- output/behavior prediction
- production-style worker pool
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import math
import multiprocessing
import threading
import time
from queue import Queue
from typing import Callable


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 76)
    print(title)
    print("=" * 76)


def thread_name() -> str:
    return threading.current_thread().name


# ============================================================
# 01. BASIC THREAD
# ============================================================

def basic_thread_worker(name: str, delay: float) -> None:
    print(f"{thread_name()} → {name} started")
    time.sleep(delay)
    print(f"{thread_name()} → {name} finished")


def basic_thread_demo() -> None:
    section("01 🧵 Basic Thread")

    t1 = threading.Thread(
        target=basic_thread_worker,
        args=("A", 0.2),
        name="Worker-A",
    )

    t2 = threading.Thread(
        target=basic_thread_worker,
        args=("B", 0.1),
        name="Worker-B",
    )

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("main thread: all workers finished")


# ============================================================
# 02. START VS RUN
# ============================================================

def print_worker(label: str) -> None:
    print(
        f"{label} executed in thread={thread_name()}"
    )


def start_vs_run_demo() -> None:
    section("02 ▶️ start() vs run()")

    thread = threading.Thread(
        target=print_worker,
        args=("start()",),
        name="Real-Worker",
    )

    thread.start()
    thread.join()

    print(
        "After start(), execution happened on the worker thread."
    )

    direct = threading.Thread(
        target=print_worker,
        args=("run()",),
        name="Not-Started-Worker",
    )

    direct.run()

    print(
        "Direct run() simply calls the target in the current thread."
    )


# ============================================================
# 03. THREAD JOIN
# ============================================================

def join_demo() -> None:
    section("03 ⏳ join()")

    completed: list[str] = []

    def worker() -> None:
        time.sleep(0.15)
        completed.append("done")

    thread = threading.Thread(target=worker)
    thread.start()

    print("before join:", completed)

    thread.join()

    print("after join:", completed)


# ============================================================
# 04. RACE CONDITION
# ============================================================

unsafe_counter = 0


def unsafe_increment() -> None:
    global unsafe_counter

    current = unsafe_counter
    time.sleep(0.0001)
    unsafe_counter = current + 1


def race_condition_demo() -> None:
    section("04 🚨 Race Condition")

    global unsafe_counter
    unsafe_counter = 0

    threads = [
        threading.Thread(
            target=unsafe_increment
        )
        for _ in range(50)
    ]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    print("expected:", len(threads))
    print("actual:", unsafe_counter)

    print(
        "\n🧠 The lost updates demonstrate why multi-step shared "
        "state operations need synchronization."
    )


# ============================================================
# 05. LOCK
# ============================================================

safe_counter = 0
counter_lock = threading.Lock()


def safe_increment() -> None:
    global safe_counter

    with counter_lock:
        current = safe_counter
        time.sleep(0.0001)
        safe_counter = current + 1


def lock_demo() -> None:
    section("05 🔐 Lock")

    global safe_counter
    safe_counter = 0

    threads = [
        threading.Thread(
            target=safe_increment
        )
        for _ in range(50)
    ]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    print("expected:", len(threads))
    print("actual:", safe_counter)


# ============================================================
# 06. RLOCK
# ============================================================

def rlock_demo() -> None:
    section("06 🔒 RLock")

    lock = threading.RLock()

    def nested(level: int) -> None:
        if level == 0:
            return

        with lock:
            print(
                f"{thread_name()} acquired RLock at level {level}"
            )
            nested(level - 1)

    thread = threading.Thread(target=nested, args=(3,))
    thread.start()
    thread.join()

    print("nested re-entry completed")


# ============================================================
# 07. SEMAPHORE
# ============================================================

active = 0
maximum_active = 0
active_lock = threading.Lock()


def limited_worker(
    semaphore: threading.Semaphore,
    name: str,
) -> None:
    global active, maximum_active

    with semaphore:
        with active_lock:
            active += 1
            maximum_active = max(
                maximum_active,
                active,
            )

        print(f"{name} entered | active={active}")
        time.sleep(0.1)

        with active_lock:
            active -= 1

        print(f"{name} leaving | active={active}")


def semaphore_demo() -> None:
    section("07 🚦 Semaphore")

    global active, maximum_active
    active = 0
    maximum_active = 0

    semaphore = threading.Semaphore(2)

    threads = [
        threading.Thread(
            target=limited_worker,
            args=(semaphore, f"Job-{i}"),
        )
        for i in range(6)
    ]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    print("maximum simultaneous workers:", maximum_active)


# ============================================================
# 08. EVENT
# ============================================================

def event_demo() -> None:
    section("08 📣 Event")

    ready = threading.Event()

    def waiter() -> None:
        print("worker: waiting for signal")
        ready.wait()
        print("worker: signal received")

    thread = threading.Thread(target=waiter)
    thread.start()

    time.sleep(0.1)

    print("main: sending signal")
    ready.set()

    thread.join()


# ============================================================
# 09. CONDITION
# ============================================================

def condition_demo() -> None:
    section("09 🚦 Condition")

    condition = threading.Condition()
    data: list[str] = []

    def consumer() -> None:
        with condition:
            condition.wait_for(lambda: bool(data))
            print("consumer received:", data[0])

    def producer() -> None:
        time.sleep(0.1)

        with condition:
            data.append("data-ready")
            condition.notify_all()

    consumer_thread = threading.Thread(
        target=consumer
    )
    producer_thread = threading.Thread(
        target=producer
    )

    consumer_thread.start()
    producer_thread.start()

    consumer_thread.join()
    producer_thread.join()


# ============================================================
# 10. THREAD-SAFE QUEUE
# ============================================================

def queue_demo() -> None:
    section("10 📦 Thread-Safe Queue")

    queue: Queue[int | None] = Queue()

    def producer() -> None:
        for item in range(1, 6):
            print("producer →", item)
            queue.put(item)
            time.sleep(0.03)

        queue.put(None)

    def consumer() -> None:
        while True:
            item = queue.get()

            try:
                if item is None:
                    print("consumer: stop")
                    return

                print("consumer processing →", item)
                time.sleep(0.08)

            finally:
                queue.task_done()

    producer_thread = threading.Thread(
        target=producer,
        name="Producer",
    )

    consumer_thread = threading.Thread(
        target=consumer,
        name="Consumer",
    )

    producer_thread.start()
    consumer_thread.start()

    producer_thread.join()

    queue.join()
    consumer_thread.join()

    print("queue pipeline complete")


# ============================================================
# 11. MULTI-WORKER PRODUCER CONSUMER
# ============================================================

def multi_worker_queue_demo() -> None:
    section("11 👷 Producer-Consumer Worker Pool")

    queue: Queue[int | None] = Queue()

    def worker(worker_id: int) -> None:
        while True:
            item = queue.get()

            try:
                if item is None:
                    print(f"worker-{worker_id}: stopping")
                    return

                print(
                    f"worker-{worker_id}: processing {item}"
                )
                time.sleep(0.05)

            finally:
                queue.task_done()

    workers = [
        threading.Thread(
            target=worker,
            args=(worker_id,),
            name=f"Worker-{worker_id}",
        )
        for worker_id in range(3)
    ]

    for thread in workers:
        thread.start()

    for item in range(1, 10):
        queue.put(item)

    for _ in workers:
        queue.put(None)

    queue.join()

    for thread in workers:
        thread.join()

    print("all workers finished")


# ============================================================
# 12. GRACEFUL THREAD SHUTDOWN
# ============================================================

def graceful_shutdown_demo() -> None:
    section("12 🛑 Graceful Thread Shutdown")

    stop_event = threading.Event()

    def worker() -> None:
        while not stop_event.is_set():
            print("worker: doing small unit of work")
            time.sleep(0.05)

        print("worker: stopping cleanly")

    thread = threading.Thread(
        target=worker,
        name="Graceful-Worker",
    )

    thread.start()

    time.sleep(0.2)

    print("main: requesting stop")
    stop_event.set()

    thread.join()

    print("shutdown complete")


# ============================================================
# 13. THREADPOOL EXECUTOR
# ============================================================

def io_like_work(number: int) -> int:
    time.sleep(0.1)
    return number * 10


def thread_pool_demo() -> None:
    section("13 🧵 ThreadPoolExecutor")

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=3,
        thread_name_prefix="Pool",
    ) as executor:
        results = list(
            executor.map(
                io_like_work,
                range(1, 7),
            )
        )

    print("results:", results)


# ============================================================
# 14. EXECUTOR SUBMIT + FUTURE
# ============================================================

def executor_submit_demo() -> None:
    section("14 🔮 submit() + Future")

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=2,
        thread_name_prefix="SubmitPool",
    ) as executor:
        futures = [
            executor.submit(
                io_like_work,
                number,
            )
            for number in range(1, 5)
        ]

        print("futures submitted")

        for future in futures:
            print(
                "done before result:",
                future.done(),
            )

        results = [
            future.result()
            for future in futures
        ]

    print("results:", results)


# ============================================================
# 15. CALLBACK
# ============================================================

def callback_demo() -> None:
    section("15 📣 Future Callback")

    def on_done(
        future: concurrent.futures.Future[int],
    ) -> None:
        print(
            "callback result:",
            future.result(),
        )

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=2,
        thread_name_prefix="CallbackPool",
    ) as executor:
        future = executor.submit(
            io_like_work,
            7,
        )

        future.add_done_callback(on_done)

        result = future.result()

    print("main got:", result)


# ============================================================
# 16. PROCESS WORK
# ============================================================

def cpu_work(number: int) -> int:
    total = 0

    for value in range(10_000):
        total += (
            value * value * number
        )

    return total


def process_pool_demo() -> None:
    section("16 🏎️ ProcessPoolExecutor")

    with concurrent.futures.ProcessPoolExecutor(
        max_workers=2
    ) as executor:
        results = list(
            executor.map(
                cpu_work,
                range(1, 5),
            )
        )

    print("results:", results)


# ============================================================
# 17. MULTIPROCESSING BASIC
# ============================================================

def process_worker(name: str) -> None:
    print(
        f"process worker: {name} "
        f"pid={multiprocessing.current_process().pid}"
    )
    time.sleep(0.1)
    print(f"process worker: {name} done")


def multiprocessing_demo() -> None:
    section("17 🏎️ multiprocessing.Process")

    processes = [
        multiprocessing.Process(
            target=process_worker,
            args=(f"P{i}",),
        )
        for i in range(2)
    ]

    for process in processes:
        process.start()

    for process in processes:
        process.join()

    print("all processes finished")


# ============================================================
# 18. PROCESS ISOLATED MEMORY
# ============================================================

def isolated_process_worker(shared_like_value: int) -> None:
    print(
        "child received value:",
        shared_like_value,
    )

    shared_like_value += 100

    print(
        "child changed local copy:",
        shared_like_value,
    )


def process_memory_demo() -> None:
    section("18 🧠 Process Memory Isolation")

    value = 10

    process = multiprocessing.Process(
        target=isolated_process_worker,
        args=(value,),
    )

    process.start()
    process.join()

    print(
        "parent value after child:",
        value,
    )

    print(
        "🧠 Normal process arguments are passed into "
        "separate process execution; plain mutation in child "
        "does not mutate parent's ordinary variable."
    )


# ============================================================
# 19. BOUNDED CONCURRENCY
# ============================================================

def bounded_thread_pool_demo() -> None:
    section("19 🚦 Bounded Concurrency")

    max_workers = 2

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=max_workers
    ) as executor:
        futures = [
            executor.submit(
                io_like_work,
                item,
            )
            for item in range(8)
        ]

        results = [future.result() for future in futures]

    print("max workers configured:", max_workers)
    print("results:", results)


# ============================================================
# 20. FUTURE EXCEPTION
# ============================================================

def failing_work() -> int:
    raise ValueError("worker failed")


def future_exception_demo() -> None:
    section("20 🚨 Future Exception")

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=1
    ) as executor:
        future = executor.submit(failing_work)

        try:
            future.result()
        except ValueError as exc:
            print("caught:", exc)

        print("done:", future.done())


# ============================================================
# 21. FUTURE CANCELLATION
# ============================================================

def future_cancel_demo() -> None:
    section("21 🛑 Future Cancellation")

    started = threading.Event()

    def slow_job() -> str:
        started.set()
        time.sleep(0.3)
        return "completed"

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=1
    ) as executor:
        running_future = executor.submit(slow_job)

        started.wait()

        print(
            "cancel already-running future:",
            running_future.cancel(),
        )

        print(
            "running future result:",
            running_future.result(),
        )

        queued_future = executor.submit(
            time.sleep,
            0.2,
        )

        # This second job may still be queued depending on timing.
        cancelled = queued_future.cancel()

        print(
            "cancel queued future:",
            cancelled,
        )

        if not cancelled:
            queued_future.result()


# ============================================================
# 22. A/B LOCK ORDERING CONCEPT
# ============================================================

def deadlock_avoidance_demo() -> None:
    section("22 🔐 Deadlock Avoidance by Lock Ordering")

    lock_a = threading.Lock()
    lock_b = threading.Lock()

    # Every thread follows the same order:
    # A → B

    def worker(name: str) -> None:
        with lock_a:
            print(name, "acquired A")

            time.sleep(0.02)

            with lock_b:
                print(name, "acquired B")

    threads = [
        threading.Thread(
            target=worker,
            args=(f"T{i}",),
        )
        for i in range(2)
    ]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    print(
        "consistent lock ordering reduces deadlock risk."
    )


# ============================================================
# 23. MESSAGE PASSING
# ============================================================

def message_passing_demo() -> None:
    section("23 📬 Message Passing")

    messages: Queue[str | None] = Queue()

    def producer() -> None:
        for message in [
            "hello",
            "process",
            "these",
        ]:
            messages.put(message)

        messages.put(None)

    def consumer() -> None:
        while True:
            message = messages.get()

            try:
                if message is None:
                    return

                print(
                    "consumer received:",
                    message,
                )

            finally:
                messages.task_done()

    producer_thread = threading.Thread(target=producer)
    consumer_thread = threading.Thread(target=consumer)

    producer_thread.start()
    consumer_thread.start()

    producer_thread.join()

    messages.join()
    consumer_thread.join()


# ============================================================
# 24. THREAD TIMING / I-O OVERLAP
# ============================================================

def timing_comparison_demo() -> None:
    section("24 ⏱️ Sequential vs Concurrent Timing")

    def wait_job(_: int) -> None:
        time.sleep(0.15)

    start = time.perf_counter()

    for value in range(4):
        wait_job(value)

    sequential_elapsed = time.perf_counter() - start

    start = time.perf_counter()

    threads = [
        threading.Thread(
            target=wait_job,
            args=(value,),
        )
        for value in range(4)
    ]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    concurrent_elapsed = time.perf_counter() - start

    print(
        f"sequential ≈ {sequential_elapsed:.2f}s"
    )
    print(
        f"threads    ≈ {concurrent_elapsed:.2f}s"
    )


# ============================================================
# 25. ASYNC COMPARISON
# ============================================================

async def async_wait_job(delay: float) -> None:
    await asyncio.sleep(delay)


async def asyncio_comparison() -> None:
    start = time.perf_counter()

    await asyncio.gather(
        async_wait_job(0.15),
        async_wait_job(0.15),
        async_wait_job(0.15),
        async_wait_job(0.15),
    )

    elapsed = time.perf_counter() - start

    print(
        f"asyncio concurrent I/O-like work ≈ {elapsed:.2f}s"
    )


def asyncio_comparison_demo() -> None:
    section("25 ⚡ Asyncio Comparison")
    asyncio.run(asyncio_comparison())


# ============================================================
# 26. CPU PARALLEL WORK WITH PROCESSES
# ============================================================

def cpu_batch_demo() -> None:
    section("26 🧮 CPU Batch with Processes")

    numbers = [1, 2, 3, 4]

    with concurrent.futures.ProcessPoolExecutor(
        max_workers=2
    ) as executor:
        start = time.perf_counter()

        results = list(
            executor.map(
                cpu_work,
                numbers,
            )
        )

        elapsed = time.perf_counter() - start

    print("results:", results)
    print(f"elapsed ≈ {elapsed:.2f}s")


# ============================================================
# 27. AMDAHL'S LAW
# ============================================================

def amdahl_speedup(
    parallel_fraction: float,
    workers: int,
) -> float:
    return 1 / (
        (1 - parallel_fraction)
        + (parallel_fraction / workers)
    )


def amdahl_demo() -> None:
    section("27 📐 Amdahl's Law")

    parallel_fraction = 0.80
    workers = 4

    speedup = amdahl_speedup(
        parallel_fraction,
        workers,
    )

    print(
        f"P={parallel_fraction}, N={workers}"
    )
    print(
        f"speedup ≈ {speedup:.2f}×"
    )

    print(
        "Formula: 1 / ((1-P) + (P/N))"
    )


# ============================================================
# 28. MAX CONCURRENCY MONITOR
# ============================================================

def concurrency_monitor_demo() -> None:
    section("28 📊 Concurrency Monitoring")

    lock = threading.Lock()

    current = 0
    maximum = 0

    def worker(number: int) -> None:
        nonlocal current, maximum

        with lock:
            current += 1
            maximum = max(maximum, current)

        print(
            f"job-{number} started | active={current}"
        )

        time.sleep(0.05)

        with lock:
            current -= 1

        print(
            f"job-{number} finished | active={current}"
        )

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=3
    ) as executor:
        futures = [
            executor.submit(worker, number)
            for number in range(8)
        ]

        for future in futures:
            future.result()

    print("maximum observed concurrency:", maximum)


# ============================================================
# 29. PRODUCTION-STYLE SERVICE
# ============================================================

class WorkService:
    """
    Simple production-style bounded worker abstraction.

    It uses ThreadPoolExecutor so callers don't manually
    manage individual thread lifecycle.
    """

    def __init__(self, max_workers: int = 3):
        self.executor = concurrent.futures.ThreadPoolExecutor(
            max_workers=max_workers,
            thread_name_prefix="WorkService",
        )

    def submit(
        self,
        func: Callable[[int], int],
        value: int,
    ) -> concurrent.futures.Future[int]:
        return self.executor.submit(func, value)

    def close(self) -> None:
        self.executor.shutdown(
            wait=True,
            cancel_futures=True,
        )


def production_service_demo() -> None:
    section("29 🏭 Production-Style Worker Service")

    service = WorkService(max_workers=3)

    try:
        futures = [
            service.submit(
                io_like_work,
                value,
            )
            for value in range(1, 6)
        ]

        results = [
            future.result()
            for future in futures
        ]

        print("service results:", results)

    finally:
        service.close()

    print("service shutdown complete")


# ============================================================
# 30. QUEUE BACKPRESSURE
# ============================================================

def queue_backpressure_demo() -> None:
    section("30 🌊 Queue Backpressure")

    queue: Queue[int | None] = Queue(maxsize=2)

    def producer() -> None:
        for item in range(6):
            print(
                "producer wants:",
                item,
                "| queue:",
                queue.qsize(),
            )

            queue.put(item)

            print(
                "producer queued:",
                item,
                "| queue:",
                queue.qsize(),
            )

        queue.put(None)

    def consumer() -> None:
        while True:
            item = queue.get()

            try:
                if item is None:
                    return

                print(
                    "consumer processing:",
                    item,
                )

                time.sleep(0.12)

            finally:
                queue.task_done()

    consumer_thread = threading.Thread(
        target=consumer
    )

    producer_thread = threading.Thread(
        target=producer
    )

    consumer_thread.start()
    producer_thread.start()

    producer_thread.join()

    queue.join()
    consumer_thread.join()

    print("bounded queue completed")


# ============================================================
# 31. EXECUTOR MAP ORDER
# ============================================================

def executor_map_order_demo() -> None:
    section("31 🔢 Executor.map() Result Order")

    def delayed(number: int) -> int:
        time.sleep(
            0.05 * (4 - number)
        )
        return number

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=4
    ) as executor:
        results = list(
            executor.map(
                delayed,
                [1, 2, 3, 4],
            )
        )

    print(
        "map result order:",
        results,
    )

    print(
        "🧠 map() returns results corresponding to input order, "
        "even when completion times differ."
    )


# ============================================================
# 32. AS_COMPLETED
# ============================================================

def as_completed_demo() -> None:
    section("32 ⚡ as_completed()")

    def delayed(number: int) -> int:
        time.sleep(
            0.05 * (4 - number)
        )
        return number

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=4
    ) as executor:
        futures = [
            executor.submit(
                delayed,
                number,
            )
            for number in [1, 2, 3, 4]
        ]

        completion_order = []

        for future in concurrent.futures.as_completed(
            futures
        ):
            completion_order.append(
                future.result()
            )

    print(
        "completion order:",
        completion_order,
    )


# ============================================================
# 33. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("33 🎯 Output / Behavior Prediction")

    print(
        """
Q1:
threading.Thread(...).start()
    → schedules execution on a separate thread.

threading.Thread(...).run()
    → directly invokes the target in the current thread.

Q2:
Two independent 0.2s sleep operations:
    sequential ≈ 0.4s
    concurrent ≈ 0.2s

Q3:
future.result()
    → waits if the result is not ready.

Q4:
ThreadPoolExecutor(max_workers=2)
with 10 submitted jobs:
    only up to the configured worker count execute at once.

Q5:
Process child mutates a normal local argument:
    parent variable does not automatically change.

Q6:
Queue(maxsize=2):
    a fast producer can block when the queue is full,
    creating backpressure.
"""
    )


# ============================================================
# 34. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("34 🚨 Common Concurrency Mistakes")

    print(
        """
❌ More threads always means more speed.
❌ Threading automatically makes CPU-bound Python code parallel.
❌ Shared mutable state without synchronization.
❌ Acquiring locks in inconsistent order.
❌ Very large unbounded task/queue submissions.
❌ Calling Future.result() immediately for every submitted task
   when the surrounding design expected useful overlap.
❌ Trying to forcibly kill threads.
❌ Ignoring worker exceptions.
❌ Using processes for tiny jobs where IPC/startup overhead dominates.
❌ Treating concurrency as a replacement for backpressure,
   timeouts, retries or graceful shutdown.
"""
    )


# ============================================================
# 35. MODEL COMPARISON
# ============================================================

def model_comparison_demo() -> None:
    section("35 ⚖️ Concurrency Model Comparison")

    print(
        """
asyncio
    → cooperative async I/O

threading
    → blocking I/O / shared process memory

ThreadPoolExecutor
    → managed pool for sync callable workloads

multiprocessing / ProcessPoolExecutor
    → separate processes, suitable for CPU parallelism

Queue
    → communication + work distribution

Lock
    → shared-state synchronization

Semaphore
    → bounded concurrency
"""
    )


# ============================================================
# 36. MASTER SUMMARY
# ============================================================

def mastery_summary() -> None:
    section("36 🏆 Concurrency Master Mental Model")

    print(
        """
                    🧠 CONCURRENCY
                           │
          ┌────────────────┼────────────────┐
          ↓                ↓                ↓
       asyncio          Threads         Processes
          │                │                │
       async I/O       sync I/O         CPU work
          │                │                │
        await          Lock/Queue       IPC/Queue
          │                │                │
          └────────────────┼────────────────┘
                           ↓
                     Coordination
                           │
              ┌────────────┼────────────┐
              ↓            ↓            ↓
           semaphore      queue       event
              ↓            ↓            ↓
                     bounded work
                           ↓
                    observability
                           ↓
                    graceful shutdown
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    basic_thread_demo()
    start_vs_run_demo()
    join_demo()
    race_condition_demo()
    lock_demo()
    rlock_demo()
    semaphore_demo()
    event_demo()
    condition_demo()
    queue_demo()
    multi_worker_queue_demo()
    graceful_shutdown_demo()
    thread_pool_demo()
    executor_submit_demo()
    callback_demo()
    process_pool_demo()
    multiprocessing_demo()
    process_memory_demo()
    bounded_thread_pool_demo()
    future_exception_demo()
    future_cancel_demo()
    deadlock_avoidance_demo()
    message_passing_demo()
    timing_comparison_demo()
    asyncio_comparison_demo()
    cpu_batch_demo()
    amdahl_demo()
    concurrency_monitor_demo()
    production_service_demo()
    queue_backpressure_demo()
    executor_map_order_demo()
    as_completed_demo()
    prediction_demo()
    common_mistakes_demo()
    model_comparison_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
