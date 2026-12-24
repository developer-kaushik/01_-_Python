# ============================================================
# 🐍 PYTHON TIME MODULE — COMPLETE ALL-IN-ONE
# ============================================================
#
# import time
#
# Topics:
# 1️⃣ Import
# 2️⃣ time()
# 3️⃣ time_ns()
# 4️⃣ sleep()
# 5️⃣ ctime()
# 6️⃣ gmtime()
# 7️⃣ localtime()
# 8️⃣ mktime()
# 9️⃣ strftime()
# 🔟 strptime()
# 1️⃣1️⃣ Timestamp Conversion
# 1️⃣2️⃣ UTC vs Local Time
# 1️⃣3️⃣ perf_counter()
# 1️⃣4️⃣ perf_counter_ns()
# 1️⃣5️⃣ monotonic()
# 1️⃣6️⃣ monotonic_ns()
# 1️⃣7️⃣ process_time()
# 1️⃣8️⃣ thread_time()
# 1️⃣9️⃣ struct_time
# 2️⃣0️⃣ Timezone Information
# 2️⃣1️⃣ Practical Timing
# 2️⃣2️⃣ Retry / Delay
# 2️⃣3️⃣ Cache TTL
# 2️⃣4️⃣ Benchmarking
# 2️⃣5️⃣ Real-World Examples
#
# ============================================================


import time


# ============================================================
# 1️⃣ CHECK MODULE
# ============================================================

print("🐍 time module:", time)


# ============================================================
# 2️⃣ time.time()
# ============================================================
# Current time as Unix timestamp.
# Returns floating-point seconds since Unix epoch.

timestamp = time.time()

print("⏱️ Unix timestamp:", timestamp)


# ============================================================
# 3️⃣ time.time_ns()
# ============================================================
# Current Unix timestamp in nanoseconds.

timestamp_ns = time.time_ns()

print("⏱️ Unix timestamp ns:", timestamp_ns)


# ============================================================
# 4️⃣ CONVERT TIMESTAMP TO SECONDS
# ============================================================

timestamp = time.time()

seconds = int(timestamp)

print("🔢 Whole seconds:", seconds)


# ============================================================
# 5️⃣ time.ctime()
# ============================================================
# Timestamp -> human-readable local time string.

current_time = time.ctime()

print("🕐 Current local time:", current_time)


# Using specific timestamp
timestamp = time.time()

print(
    "📅 Timestamp as date:",
    time.ctime(timestamp)
)


# ============================================================
# 6️⃣ time.gmtime()
# ============================================================
# Timestamp -> UTC struct_time

utc_time = time.gmtime()

print("🌍 UTC:", utc_time)


# Specific timestamp
timestamp = time.time()

print(
    "🌍 UTC from timestamp:",
    time.gmtime(timestamp)
)


# ============================================================
# 7️⃣ time.localtime()
# ============================================================
# Timestamp -> local struct_time

local_time = time.localtime()

print("🇮🇳 Local time:", local_time)


# ============================================================
# 8️⃣ struct_time COMPONENTS
# ============================================================

current = time.localtime()

print("Year        :", current.tm_year)
print("Month       :", current.tm_mon)
print("Day         :", current.tm_mday)
print("Hour        :", current.tm_hour)
print("Minute      :", current.tm_min)
print("Second      :", current.tm_sec)
print("Weekday     :", current.tm_wday)
print("Year day    :", current.tm_yday)
print("DST         :", current.tm_isdst)


# ============================================================
# 9️⃣ sleep()
# ============================================================
# Pause program execution.

print("🚀 Start")

time.sleep(2)

print("✅ After 2 seconds")


# ============================================================
# 🔟 sleep() WITH FLOAT
# ============================================================

print("⏳ Waiting...")

time.sleep(0.5)

print("✅ Done")


# ============================================================
# 1️⃣1️⃣ COUNTDOWN USING sleep()
# ============================================================

for i in range(5, 0, -1):

    print("⏳", i)

    time.sleep(1)

print("🚀 Go!")


# ============================================================
# 1️⃣2️⃣ mktime()
# ============================================================
# struct_time / local time tuple -> Unix timestamp

local = time.localtime()

timestamp = time.mktime(local)

print(
    "🕐 Local struct_time -> timestamp:",
    timestamp
)


# ============================================================
# 1️⃣3️⃣ strftime()
# ============================================================
# struct_time -> string

current = time.localtime()

formatted = time.strftime(
    "%Y-%m-%d %H:%M:%S",
    current
)

print("📝 Formatted:", formatted)


# ============================================================
# 1️⃣4️⃣ DIFFERENT strftime() FORMATS
# ============================================================

current = time.localtime()

print(
    "📅 Date:",
    time.strftime("%Y-%m-%d", current)
)

print(
    "🕐 Time:",
    time.strftime("%H:%M:%S", current)
)

print(
    "📝 Human:",
    time.strftime(
        "%A, %B %d, %Y",
        current
    )
)

print(
    "📝 12-hour:",
    time.strftime(
        "%I:%M:%S %p",
        current
    )
)


# ============================================================
# 1️⃣5️⃣ strptime()
# ============================================================
# String -> struct_time

date_string = "2026-09-11 16:30:45"

parsed = time.strptime(
    date_string,
    "%Y-%m-%d %H:%M:%S"
)

print("🔄 Parsed:", parsed)


# ============================================================
# 1️⃣6️⃣ STRING -> TIMESTAMP
# ============================================================

date_string = "2026-09-11 16:30:45"

parsed = time.strptime(
    date_string,
    "%Y-%m-%d %H:%M:%S"
)

timestamp = time.mktime(parsed)

print(
    "⏱️ Timestamp:",
    timestamp
)


# ============================================================
# 1️⃣7️⃣ TIMESTAMP -> UTC
# ============================================================

timestamp = time.time()

utc = time.gmtime(timestamp)

print(
    "🌍 UTC:",
    time.strftime(
        "%Y-%m-%d %H:%M:%S",
        utc
    )
)


# ============================================================
# 1️⃣8️⃣ TIMESTAMP -> LOCAL
# ============================================================

timestamp = time.time()

local = time.localtime(timestamp)

print(
    "🇮🇳 Local:",
    time.strftime(
        "%Y-%m-%d %H:%M:%S",
        local
    )
)


# ============================================================
# 1️⃣9️⃣ perf_counter()
# ============================================================
# High-resolution timer for measuring elapsed time.
# Best for benchmarking.

start = time.perf_counter()

total = 0

for i in range(1_000_000):
    total += i

end = time.perf_counter()

elapsed = end - start

print(
    "⚡ Execution time:",
    elapsed,
    "seconds"
)


# ============================================================
# 2️⃣0️⃣ perf_counter_ns()
# ============================================================
# High-resolution timing in nanoseconds.

start = time.perf_counter_ns()

total = 0

for i in range(100_000):
    total += i

end = time.perf_counter_ns()

elapsed_ns = end - start

print(
    "⚡ Execution:",
    elapsed_ns,
    "ns"
)


# ============================================================
# 2️⃣1️⃣ monotonic()
# ============================================================
# Monotonic clock:
# - never goes backward
# - useful for durations/timeouts

start = time.monotonic()

time.sleep(1)

end = time.monotonic()

print(
    "⏳ Elapsed:",
    end - start,
    "seconds"
)


# ============================================================
# 2️⃣2️⃣ monotonic_ns()
# ============================================================

start = time.monotonic_ns()

time.sleep(0.1)

end = time.monotonic_ns()

print(
    "⏳ Elapsed:",
    end - start,
    "ns"
)


# ============================================================
# 2️⃣3️⃣ process_time()
# ============================================================
# CPU time consumed by current process.
# sleep() is NOT counted.

start = time.process_time()

for i in range(1_000_000):
    total = i * i

end = time.process_time()

print(
    "🧠 CPU time:",
    end - start,
    "seconds"
)


# ============================================================
# 2️⃣4️⃣ process_time() VS sleep()
# ============================================================

start = time.process_time()

time.sleep(1)

end = time.process_time()

print(
    "😴 CPU time after sleep:",
    end - start
)


# ============================================================
# 2️⃣5️⃣ thread_time()
# ============================================================
# CPU time consumed by current thread.

start = time.thread_time()

for i in range(500_000):
    total = i + 1

end = time.thread_time()

print(
    "🧵 Thread CPU time:",
    end - start
)


# ============================================================
# 2️⃣6️⃣ thread_time() VS sleep()
# ============================================================

start = time.thread_time()

time.sleep(1)

end = time.thread_time()

print(
    "😴 Thread CPU time:",
    end - start
)


# ============================================================
# 2️⃣7️⃣ get_clock_info()
# ============================================================

print(
    "⏱️ time clock:",
    time.get_clock_info("time")
)

print(
    "⚡ perf_counter:",
    time.get_clock_info("perf_counter")
)

print(
    "⏳ monotonic:",
    time.get_clock_info("monotonic")
)

print(
    "🧠 process_time:",
    time.get_clock_info("process_time")
)

print(
    "🧵 thread_time:",
    time.get_clock_info("thread_time")
)


# ============================================================
# 2️⃣8️⃣ TIMEZONE OFFSET
# ============================================================

print(
    "🌍 timezone:",
    time.timezone
)

print(
    "🌍 altzone:",
    time.altzone
)


# ============================================================
# 2️⃣9️⃣ DAYLIGHT SAVING TIME
# ============================================================

print(
    "☀️ daylight:",
    time.daylight
)


# ============================================================
# 3️⃣0️⃣ TZNAME
# ============================================================

print(
    "🌍 Timezone names:",
    time.tzname
)


# ============================================================
# 3️⃣1️⃣ UTC DATE
# ============================================================

utc = time.gmtime()

print(
    "🌍 UTC date:",
    time.strftime(
        "%d-%m-%Y",
        utc
    )
)


# ============================================================
# 3️⃣2️⃣ UTC TIME
# ============================================================

utc = time.gmtime()

print(
    "🌍 UTC time:",
    time.strftime(
        "%H:%M:%S",
        utc
    )
)


# ============================================================
# 3️⃣3️⃣ LOCAL DATE
# ============================================================

local = time.localtime()

print(
    "📅 Local date:",
    time.strftime(
        "%d-%m-%Y",
        local
    )
)


# ============================================================
# 3️⃣4️⃣ LOCAL TIME
# ============================================================

local = time.localtime()

print(
    "🕐 Local time:",
    time.strftime(
        "%H:%M:%S",
        local
    )
)


# ============================================================
# 3️⃣5️⃣ CURRENT YEAR
# ============================================================

current = time.localtime()

print(
    "📅 Year:",
    current.tm_year
)


# ============================================================
# 3️⃣6️⃣ CURRENT MONTH
# ============================================================

print(
    "📅 Month:",
    current.tm_mon
)


# ============================================================
# 3️⃣7️⃣ CURRENT DAY
# ============================================================

print(
    "📅 Day:",
    current.tm_mday
)


# ============================================================
# 3️⃣8️⃣ CURRENT HOUR
# ============================================================

print(
    "🕐 Hour:",
    current.tm_hour
)


# ============================================================
# 3️⃣9️⃣ CURRENT MINUTE
# ============================================================

print(
    "⏱️ Minute:",
    current.tm_min
)


# ============================================================
# 4️⃣0️⃣ CURRENT SECOND
# ============================================================

print(
    "⏱️ Second:",
    current.tm_sec
)


# ============================================================
# 4️⃣1️⃣ WEEKDAY
# ============================================================
# Monday = 0
# Sunday = 6

print(
    "📅 Weekday:",
    current.tm_wday
)


# ============================================================
# 4️⃣2️⃣ DAY OF YEAR
# ============================================================

print(
    "📅 Day of year:",
    current.tm_yday
)


# ============================================================
# 4️⃣3️⃣ DATE FORMATTER FUNCTION
# ============================================================

def current_date():

    return time.strftime(
        "%Y-%m-%d",
        time.localtime()
    )


print(
    "📅 Date:",
    current_date()
)


# ============================================================
# 4️⃣4️⃣ TIME FORMATTER FUNCTION
# ============================================================

def current_time():

    return time.strftime(
        "%H:%M:%S",
        time.localtime()
    )


print(
    "🕐 Time:",
    current_time()
)


# ============================================================
# 4️⃣5️⃣ DATETIME-LIKE FORMATTER
# ============================================================

def current_datetime():

    return time.strftime(
        "%Y-%m-%d %H:%M:%S",
        time.localtime()
    )


print(
    "📅🕐 DateTime:",
    current_datetime()
)


# ============================================================
# 4️⃣6️⃣ UNIX TIMESTAMP FUNCTION
# ============================================================

def get_timestamp():

    return time.time()


print(
    "⏱️ Timestamp:",
    get_timestamp()
)


# ============================================================
# 4️⃣7️⃣ DELAY FUNCTION
# ============================================================

def wait(seconds):

    print(
        f"⏳ Waiting {seconds} seconds..."
    )

    time.sleep(seconds)

    print("✅ Finished waiting")


wait(1)


# ============================================================
# 4️⃣8️⃣ RETRY WITH DELAY
# ============================================================

def retry():

    for attempt in range(3):

        print(
            f"🔄 Attempt {attempt + 1}"
        )

        time.sleep(1)

    print("❌ All attempts finished")


retry()


# ============================================================
# 4️⃣9️⃣ SIMPLE COUNTDOWN FUNCTION
# ============================================================

def countdown(seconds):

    while seconds > 0:

        print(
            f"⏳ {seconds}"
        )

        time.sleep(1)

        seconds -= 1

    print("🚀 Done!")


countdown(3)


# ============================================================
# 5️⃣0️⃣ BENCHMARK FUNCTION
# ============================================================

def benchmark(function, *args, **kwargs):

    start = time.perf_counter()

    result = function(
        *args,
        **kwargs
    )

    end = time.perf_counter()

    elapsed = end - start

    return result, elapsed


def calculate():

    total = 0

    for i in range(1_000_000):
        total += i

    return total


result, elapsed = benchmark(calculate)

print(
    "📊 Result:",
    result
)

print(
    "⚡ Time:",
    elapsed
)


# ============================================================
# 5️⃣1️⃣ CACHE EXPIRATION USING time.time()
# ============================================================

created_at = time.time()

ttl = 10

expires_at = created_at + ttl

print(
    "📦 Created:",
    created_at
)

print(
    "⏳ Expires:",
    expires_at
)

if time.time() < expires_at:
    print("✅ Cache is valid")
else:
    print("❌ Cache expired")


# ============================================================
# 5️⃣2️⃣ TIMEOUT CHECK USING monotonic()
# ============================================================

start = time.monotonic()

timeout = 5

# Example operation
time.sleep(1)

elapsed = time.monotonic() - start

if elapsed >= timeout:
    print("❌ Timeout")
else:
    print(
        "✅ Still within timeout:",
        elapsed
    )


# ============================================================
# 5️⃣3️⃣ REQUEST TIMING
# ============================================================

start = time.perf_counter()

# Simulating request
time.sleep(0.5)

end = time.perf_counter()

print(
    "🌐 Request took:",
    end - start,
    "seconds"
)


# ============================================================
# 5️⃣4️⃣ API LATENCY
# ============================================================

start = time.perf_counter()

# Simulated API operation
time.sleep(0.2)

latency_ms = (
    time.perf_counter() - start
) * 1000

print(
    "🌐 API latency:",
    latency_ms,
    "ms"
)


# ============================================================
# 5️⃣5️⃣ DEBOUNCE-LIKE DELAY EXAMPLE
# ============================================================

print("⌨️ User typing...")

time.sleep(1)

print(
    "🔎 Search triggered after delay"
)


# ============================================================
# 5️⃣6️⃣ RATE LIMIT DELAY
# ============================================================

requests = 3

for i in range(requests):

    print(
        f"🌐 Request {i + 1}"
    )

    # Wait 1 second between requests
    if i < requests - 1:
        time.sleep(1)


# ============================================================
# 5️⃣7️⃣ SCHEDULE-LIKE LOOP
# ============================================================

for i in range(3):

    print(
        "⏰ Task running:",
        i + 1
    )

    time.sleep(2)


# ============================================================
# 5️⃣8️⃣ MEASURE SLEEP
# ============================================================

start = time.perf_counter()

time.sleep(1)

end = time.perf_counter()

print(
    "😴 Actual sleep duration:",
    end - start
)


# ============================================================
# 5️⃣9️⃣ HIGH PRECISION MEASUREMENT
# ============================================================

start = time.perf_counter_ns()

total = sum(
    range(100_000)
)

end = time.perf_counter_ns()

print(
    "🧮 Result:",
    total
)

print(
    "⚡ Nanoseconds:",
    end - start
)


# ============================================================
# 6️⃣0️⃣ CONVERT SECONDS
# ============================================================

seconds = 3661

hours = seconds // 3600

minutes = (
    seconds % 3600
) // 60

remaining_seconds = seconds % 60

print(
    f"⏱️ {hours}h "
    f"{minutes}m "
    f"{remaining_seconds}s"
)


# ============================================================
# 6️⃣1️⃣ UNIX TIMESTAMP TO HUMAN TIME
# ============================================================

timestamp = time.time()

human = time.strftime(
    "%Y-%m-%d %H:%M:%S",
    time.localtime(timestamp)
)

print(
    "⏱️ Timestamp:",
    timestamp
)

print(
    "📅 Human:",
    human
)


# ============================================================
# 6️⃣2️⃣ HUMAN TIME TO TIMESTAMP
# ============================================================

date_string = "2026-09-11 18:00:00"

parsed = time.strptime(
    date_string,
    "%Y-%m-%d %H:%M:%S"
)

timestamp = time.mktime(parsed)

print(
    "📅 Date:",
    date_string
)

print(
    "⏱️ Timestamp:",
    timestamp
)


# ============================================================
# 6️⃣3️⃣ BUILD A struct_time
# ============================================================

custom = time.struct_time(
    (
        2026,  # year
        9,     # month
        11,    # day
        16,    # hour
        30,    # minute
        0,     # second
        4,     # weekday
        254,   # yearday
        -1     # dst unknown
    )
)

print(
    "🧱 Custom struct_time:",
    custom
)


# ============================================================
# 6️⃣4️⃣ FORMAT CUSTOM struct_time
# ============================================================

print(
    time.strftime(
        "%Y-%m-%d %H:%M:%S",
        custom
    )
)


# ============================================================
# 6️⃣5️⃣ UTC TIMESTAMP
# ============================================================

timestamp = time.time()

utc = time.gmtime(timestamp)

print(
    "🌍 UTC:",
    time.strftime(
        "%Y-%m-%d %H:%M:%S UTC",
        utc
    )
)


# ============================================================
# 6️⃣6️⃣ LOCAL TIMESTAMP
# ============================================================

timestamp = time.time()

local = time.localtime(timestamp)

print(
    "🕐 Local:",
    time.strftime(
        "%Y-%m-%d %H:%M:%S",
        local
    )
)


# ============================================================
# 6️⃣7️⃣ SIMPLE LOGGER
# ============================================================

def log(message):

    timestamp = time.strftime(
        "%Y-%m-%d %H:%M:%S",
        time.localtime()
    )

    print(
        f"[{timestamp}] {message}"
    )


log("🚀 Server started")
log("✅ Request received")
log("📦 Data processed")


# ============================================================
# 6️⃣8️⃣ PERFORMANCE LOGGER
# ============================================================

def timed_operation():

    start = time.perf_counter()

    total = sum(
        range(1_000_000)
    )

    elapsed = (
        time.perf_counter() -
        start
    )

    print(
        f"⚡ Operation completed "
        f"in {elapsed:.6f}s"
    )

    return total


result = timed_operation()

print(
    "📊 Result:",
    result
)


# ============================================================
# 6️⃣9️⃣ RETRY WITH EXPONENTIAL BACKOFF
# ============================================================

delay = 1

for attempt in range(5):

    print(
        f"🔄 Attempt {attempt + 1}"
    )

    # Simulated failure
    failed = True

    if not failed:
        print("✅ Success")
        break

    if attempt < 4:

        print(
            f"⏳ Waiting {delay}s..."
        )

        time.sleep(delay)

        delay *= 2


# ============================================================
# 7️⃣0️⃣ DEADLINE USING MONOTONIC CLOCK
# ============================================================

timeout = 3

deadline = (
    time.monotonic() +
    timeout
)

while True:

    remaining = (
        deadline -
        time.monotonic()
    )

    if remaining <= 0:
        print("⛔ Deadline reached")
        break

    print(
        f"⏳ Remaining: {remaining:.2f}s"
    )

    time.sleep(1)


# ============================================================
# 7️⃣1️⃣ RANDOM-LIKE PERIODIC TASK
# ============================================================

interval = 2

for _ in range(3):

    print(
        "🔄 Background-like task"
    )

    time.sleep(interval)


# ============================================================
# 7️⃣2️⃣ SIMPLE STOPWATCH
# ============================================================

start = time.perf_counter()

print("▶️ Stopwatch started")

time.sleep(2)

elapsed = (
    time.perf_counter() -
    start
)

print(
    f"⏱️ Elapsed: {elapsed:.3f}s"
)


# ============================================================
# 7️⃣3️⃣ CPU VS WALL CLOCK
# ============================================================

wall_start = time.perf_counter()
cpu_start = time.process_time()

total = 0

for i in range(500_000):
    total += i

wall_end = time.perf_counter()
cpu_end = time.process_time()

print(
    "🌍 Wall time:",
    wall_end - wall_start
)

print(
    "🧠 CPU time:",
    cpu_end - cpu_start
)


# ============================================================
# 7️⃣4️⃣ CHECK CURRENT UNIX TIME
# ============================================================

now = time.time()

print(
    "⏱️ Current Unix time:",
    now
)


# ============================================================
# 7️⃣5️⃣ FINAL REAL-WORLD DEMO
# ============================================================

print()
print("==============================================")
print("🚀 TIME MODULE MASTER DEMO")
print("==============================================")


# Current timestamp
started_at = time.time()

# Human-readable
started_text = time.strftime(
    "%Y-%m-%d %H:%M:%S",
    time.localtime(started_at)
)

print(
    "🟢 Started:",
    started_text
)


# High precision timer
timer_start = time.perf_counter()


# Simulated work
time.sleep(1)


# Measure work
elapsed = (
    time.perf_counter() -
    timer_start
)

print(
    f"⚡ Operation: {elapsed:.4f}s"
)


# Expiry
ttl = 10

expires_at = (
    started_at +
    ttl
)

print(
    "⏳ Expires at:",
    time.strftime(
        "%Y-%m-%d %H:%M:%S",
        time.localtime(expires_at)
    )
)


# UTC
print(
    "🌍 UTC:",
    time.strftime(
        "%Y-%m-%d %H:%M:%S UTC",
        time.gmtime()
    )
)


# ============================================================
# 🧠 TIME MODULE CHEAT SHEET
# ============================================================

"""
🐍 PYTHON time MODULE
=====================


⏱️ CURRENT CLOCK
----------------
time.time()
    → Unix timestamp in seconds

time.time_ns()
    → Unix timestamp in nanoseconds


😴 DELAY
--------
time.sleep(seconds)
    → pause execution


📅 CONVERSION
-------------
time.ctime(timestamp)
    → timestamp → readable local string

time.gmtime(timestamp)
    → timestamp → UTC struct_time

time.localtime(timestamp)
    → timestamp → local struct_time

time.mktime(struct_time)
    → local struct_time → timestamp


📝 FORMATTING
-------------
time.strftime(format, struct_time)
    → struct_time → string

time.strptime(string, format)
    → string → struct_time


⚡ PERFORMANCE
--------------
time.perf_counter()
    → high-resolution elapsed timer

time.perf_counter_ns()
    → high-resolution elapsed timer in ns


⏳ MONOTONIC
------------
time.monotonic()
    → clock that does not go backward

time.monotonic_ns()
    → nanosecond monotonic clock


🧠 CPU TIME
-----------
time.process_time()
    → CPU time of current process

time.thread_time()
    → CPU time of current thread


🔍 CLOCK INFO
-------------
time.get_clock_info("time")
time.get_clock_info("perf_counter")
time.get_clock_info("monotonic")
time.get_clock_info("process_time")
time.get_clock_info("thread_time")


🌍 TIMEZONE INFO
----------------
time.timezone
time.altzone
time.daylight
time.tzname


🧱 STRUCT_TIME
--------------
tm_year
tm_mon
tm_mday
tm_hour
tm_min
tm_sec
tm_wday
tm_yday
tm_isdst


📌 IMPORTANT DIFFERENCES
------------------------

time.time()
    → current Unix wall-clock time

time.perf_counter()
    → measure elapsed duration

time.monotonic()
    → measure timeout/duration
      without clock going backward

time.process_time()
    → CPU execution time
      sleep not counted

time.thread_time()
    → current thread CPU time


🔥 COMMON REAL-WORLD USES
-------------------------
🌐 API latency
⚡ Benchmarking
⏳ Timeout
🔄 Retry delay
📦 Cache TTL
📝 Logging
😴 Sleep
⏰ Countdown
🧠 CPU profiling
📊 Performance measurement
🔐 Expiry timestamps


⚠️ IMPORTANT
-------------
1️⃣ time.time() is wall-clock time.
2️⃣ It can change if system clock changes.
3️⃣ Use monotonic() for timeout logic.
4️⃣ Use perf_counter() for benchmarking.
5️⃣ sleep() pauses the current thread.
6️⃣ strftime() formats struct_time.
7️⃣ strptime() parses strings.
8️⃣ Unix timestamp = seconds from Unix epoch.
9️⃣ *_ns() functions return nanoseconds.
🔟 time module is lower-level than datetime.


🚀 CORE FLOW

                 🐍 time
                   │
       ┌───────────┼────────────┐
       ↓           ↓            ↓
    ⏱️ Clock     😴 Sleep    📅 Convert
       │                        │
   ┌───┼────┐             ┌────┼────┐
   ↓   ↓    ↓             ↓    ↓    ↓
 time  perf mono        local UTC  ctime
       │
       ↓
   📊 Benchmark
       │
       ↓
   ⚡ Performance


🧠 MOST IMPORTANT 5

time.time()
    → "Abhi wall-clock timestamp kya hai?"

time.sleep()
    → "Program ko thoda wait karao."

time.perf_counter()
    → "Ye operation kitne time mein complete hua?"

time.monotonic()
    → "Timeout/duration kitni hui?"

time.strftime()
    → "Time ko readable string mein convert karo."
"""