"""
🪝 Python Decorators — Complete Practice
========================================

Covers:
🧠 Functions as objects
📦 Function references
📞 Functions as arguments
📤 Functions as return values
🧠 Closures
🪄 Basic decorators
@decorator syntax
🔄 Decoration time vs call time
📥 *args / **kwargs
📤 Return preservation
🚨 Exception preservation
🏷️ functools.wraps
🔗 __wrapped__
🪜 Multiple decorators
🎯 Decorator order
🏭 Decorator factories
📦 Parameterized decorators
⏱️ Timing
🪵 Logging
🔐 Authorization
✅ Validation
💾 Caching
🔄 Retry
🏷️ Method decorators
@staticmethod
@classmethod
@property
🏛️ Class decorators
📚 Registry pattern
⚡ Async decorators
🧠 Decorator state
🧪 Debugging
📊 Performance awareness
🔒 Security awareness
🏗️ Production composition
🧪 Prediction practice
"""

from __future__ import annotations

import asyncio
import functools
import time
from typing import Any, Callable, TypeVar


# ============================================================
# 🧠 01 — Functions Are Objects
# ============================================================

print("🪝 Python Decorators")
print("=" * 80)


def greet():
    return "👋 Hello"


greet_reference = greet

print("\n🧠 FUNCTIONS AS OBJECTS")
print(f"greet()           → {greet()}")
print(f"reference()       → {greet_reference()}")
print(f"same object?      → {greet is greet_reference}")


# ============================================================
# 📞 02 — Function as Argument
# ============================================================

def execute(function: Callable[[], Any]) -> Any:
    return function()


def say_hi():
    return "👋 Hi from callback"


print("\n📞 FUNCTION AS ARGUMENT")
print(execute(say_hi))


# ============================================================
# 📤 03 — Function as Return Value
# ============================================================

def make_greeter(prefix: str):
    def greeter(name: str) -> str:
        return f"{prefix}, {name}!"

    return greeter


print("\n📤 FUNCTION AS RETURN VALUE")

hello = make_greeter("Hello")
welcome = make_greeter("Welcome")

print(hello("Kaushik"))
print(welcome("Kaushik"))


# ============================================================
# 🧠 04 — Closure
# ============================================================

def make_multiplier(factor: int):
    def multiply(value: int) -> int:
        return value * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

print("\n🧠 CLOSURE")
print(f"double(10) → {double(10)}")
print(f"triple(10) → {triple(10)}")


# ============================================================
# 🪄 05 — Basic Decorator
# ============================================================

def basic_logger(function: Callable[..., Any]):
    def wrapper(*args, **kwargs):
        print("🚀 Before")
        result = function(*args, **kwargs)
        print("🏁 After")
        return result

    return wrapper


@basic_logger
def basic_greet(name: str) -> str:
    print(f"👋 Hello {name}")
    return "✅ done"


print("\n🪄 BASIC DECORATOR")
print(f"📤 result → {basic_greet('Kaushik')}")


# ============================================================
# 🔄 06 — Decoration Time vs Call Time
# ============================================================

def decoration_trace(function):
    print(f"🏗️ Decorating → {function.__name__}")

    def wrapper(*args, **kwargs):
        print(f"📞 Calling → {function.__name__}")
        return function(*args, **kwargs)

    return wrapper


print("\n🔄 DECORATION TIME")

@decoration_trace
def decorated_function():
    print("⚙️ Original function body")


print("📄 Definition completed")
decorated_function()


# ============================================================
# 📥 07 — Generic *args / **kwargs
# ============================================================

def generic_logger(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(f"📞 {function.__name__}")
        print(f"📥 args   → {args}")
        print(f"🏷️ kwargs → {kwargs}")

        result = function(*args, **kwargs)

        print(f"📤 result → {result}")
        return result

    return wrapper


@generic_logger
def add(a: int, b: int) -> int:
    return a + b


print("\n📥 *ARGS / **KWARGS")
print(add(10, b=20))


# ============================================================
# 📤 08 — Return Value Preservation
# ============================================================

def preserve_return(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)
        return result

    return wrapper


@preserve_return
def multiply(a: int, b: int) -> int:
    return a * b


print("\n📤 RETURN PRESERVATION")
print(f"multiply(6, 7) → {multiply(6, 7)}")


# ============================================================
# 🚨 09 — Exception Preservation
# ============================================================

def log_errors(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except Exception as error:
            print(
                f"🚨 {function.__name__} failed → "
                f"{type(error).__name__}: {error}"
            )
            raise

    return wrapper


@log_errors
def divide(a: float, b: float) -> float:
    return a / b


print("\n🚨 EXCEPTION PRESERVATION")

try:
    divide(10, 0)
except ZeroDivisionError:
    print("✅ Exception propagated to caller")


# ============================================================
# 🏷️ 10 — functools.wraps
# ============================================================

def plain_wrapper(function):
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


def wrapped_wrapper(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


@plain_wrapper
def plain_example():
    """📝 Original plain-example docstring."""
    return "plain"


@wrapped_wrapper
def wrapped_example():
    """📝 Original wrapped-example docstring."""
    return "wrapped"


print("\n🏷️ FUNCTOOLS.WRAPS")

print(f"plain __name__ → {plain_example.__name__}")
print(f"wrapped __name__ → {wrapped_example.__name__}")
print(f"wrapped __doc__ → {wrapped_example.__doc__}")


# ============================================================
# 🔗 11 — __wrapped__
# ============================================================

print("\n🔗 __WRAPPED__")

original_function = wrapped_example.__wrapped__

print(f"Original object → {original_function}")
print(f"Original call   → {original_function()}")


# ============================================================
# 🪜 12 — Multiple Decorators
# ============================================================

def decorator_a(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print("🅰️ A before")
        result = function(*args, **kwargs)
        print("🅰️ A after")
        return result

    return wrapper


def decorator_b(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print("🅱️ B before")
        result = function(*args, **kwargs)
        print("🅱️ B after")
        return result

    return wrapper


@decorator_a
@decorator_b
def stacked():
    print("⚙️ Original")


print("\n🪜 DECORATOR STACKING")
stacked()


# ============================================================
# 🏭 13 — Decorator Factory
# ============================================================

def repeat(times: int):
    if times < 1:
        raise ValueError("times must be >= 1")

    def decorator(function: Callable[..., Any]):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            result = None

            for index in range(times):
                print(
                    f"🔁 Run {index + 1}/{times}"
                )
                result = function(*args, **kwargs)

            return result

        return wrapper

    return decorator


@repeat(3)
def say_repeat():
    print("👋 Hello")


print("\n🏭 DECORATOR FACTORY")
say_repeat()


# ============================================================
# 📦 14 — Parameterized Decorator
# ============================================================

def require_role(required_role: str):
    def decorator(function: Callable[..., Any]):
        @functools.wraps(function)
        def wrapper(
            user: dict[str, Any],
            *args,
            **kwargs,
        ):
            roles = set(user.get("roles", ()))

            if required_role not in roles:
                raise PermissionError(
                    f"🚫 Role required: {required_role}"
                )

            return function(
                user,
                *args,
                **kwargs,
            )

        return wrapper

    return decorator


@require_role("admin")
def delete_user(
    user: dict[str, Any],
    user_id: int,
) -> str:
    return f"🗑️ Deleted user {user_id}"


print("\n🔐 PARAMETERIZED AUTH DECORATOR")

admin_user = {
    "name": "Kaushik",
    "roles": {"admin", "developer"},
}

print(delete_user(admin_user, 42))

try:
    delete_user(
        {
            "name": "Alex",
            "roles": {"developer"},
        },
        42,
    )
except PermissionError as error:
    print(error)


# ============================================================
# ⏱️ 15 — Timing Decorator
# ============================================================

def timed(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = function(
            *args,
            **kwargs,
        )

        elapsed = (
            time.perf_counter()
            - start
        )

        print(
            f"⏱️ {function.__name__} "
            f"→ {elapsed:.6f}s"
        )

        return result

    return wrapper


@timed
def compute_sum(limit: int) -> int:
    return sum(range(limit))


print("\n⏱️ TIMING DECORATOR")
print(f"📊 sum → {compute_sum(100_000)}")


# ============================================================
# 🪵 16 — Logging Decorator
# ============================================================

def log_call(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(
            f"🪵 CALL {function.__name__}"
        )

        result = function(
            *args,
            **kwargs,
        )

        print(
            f"🪵 RETURN {function.__name__}"
        )

        return result

    return wrapper


@log_call
def create_user(name: str) -> dict[str, str]:
    return {"name": name}


print("\n🪵 LOGGING DECORATOR")
print(create_user("Kaushik"))


# ============================================================
# ✅ 17 — Validation Decorator
# ============================================================

def positive_number(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(value: float):
        if value <= 0:
            raise ValueError(
                "❌ Value must be positive"
            )

        return function(value)

    return wrapper


@positive_number
def square_root_domain(value: float) -> float:
    return value**0.5


print("\n✅ VALIDATION DECORATOR")

print(
    f"√25 → "
    f"{square_root_domain(25)}"
)

try:
    square_root_domain(-1)
except ValueError as error:
    print(error)


# ============================================================
# 💾 18 — Caching with lru_cache
# ============================================================

@functools.lru_cache(maxsize=128)
def fibonacci(number: int) -> int:
    if number < 2:
        return number

    return (
        fibonacci(number - 1)
        + fibonacci(number - 2)
    )


print("\n💾 LRU CACHE")

print(f"fibonacci(20) → {fibonacci(20)}")
print(
    f"📊 cache_info → "
    f"{fibonacci.cache_info()}"
)


# ============================================================
# 🔄 19 — Retry Decorator
# ============================================================

class TemporaryError(Exception):
    """🔄 Simulated transient failure."""


def retry(
    attempts: int,
    delay: float = 0.05,
):
    if attempts < 1:
        raise ValueError(
            "attempts must be >= 1"
        )

    def decorator(function: Callable[..., Any]):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            last_error: Exception | None = None

            for attempt in range(1, attempts + 1):
                try:
                    return function(
                        *args,
                        **kwargs,
                    )

                except TemporaryError as error:
                    last_error = error

                    print(
                        f"⚠️ Attempt {attempt}/{attempts} "
                        f"failed → {error}"
                    )

                    if attempt < attempts:
                        time.sleep(delay)

            assert last_error is not None
            raise last_error

        return wrapper

    return decorator


retry_state = {
    "calls": 0,
}


@retry(
    attempts=4,
    delay=0.02,
)
def unstable_operation():
    retry_state["calls"] += 1

    if retry_state["calls"] < 3:
        raise TemporaryError(
            "Temporary service issue"
        )

    return "✅ Operation succeeded"


print("\n🔄 RETRY DECORATOR")
print(unstable_operation())


# ============================================================
# 🧠 20 — Stateful Decorator / Closure
# ============================================================

def count_calls(function: Callable[..., Any]):
    calls = 0

    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        nonlocal calls
        calls += 1

        print(
            f"📞 {function.__name__} "
            f"call #{calls}"
        )

        return function(
            *args,
            **kwargs,
        )

    return wrapper


@count_calls
def ping() -> str:
    return "🏓 pong"


print("\n🧠 STATEFUL DECORATOR")

print(ping())
print(ping())
print(ping())


# ============================================================
# 🏷️ 21 — Method Decorator
# ============================================================

def log_method(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(
        self,
        *args,
        **kwargs,
    ):
        print(
            f"📞 {type(self).__name__}."
            f"{function.__name__}"
        )

        return function(
            self,
            *args,
            **kwargs,
        )

    return wrapper


class UserService:

    @log_method
    def create(self, name: str):
        return {
            "name": name,
        }


print("\n🏷️ METHOD DECORATOR")

service = UserService()

print(service.create("Kaushik"))


# ============================================================
# 🏛️ 22 — staticmethod
# ============================================================

class MathTools:

    @staticmethod
    def add(a: int, b: int) -> int:
        return a + b


print("\n🏛️ STATICMETHOD")
print(MathTools.add(10, 20))


# ============================================================
# 🏛️ 23 — classmethod
# ============================================================

class User:

    total_users = 0

    def __init__(self, name: str):
        self.name = name
        type(self).total_users += 1

    @classmethod
    def count(cls) -> int:
        return cls.total_users


User("A")
User("B")

print("\n🏛️ CLASSMETHOD")
print(f"👥 User.count() → {User.count()}")


# ============================================================
# 🪄 24 — property
# ============================================================

class Account:

    def __init__(self, balance: float):
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError(
                "Balance cannot be negative"
            )

        self._balance = value


print("\n🪄 PROPERTY")

account = Account(100)

print(f"💰 balance → {account.balance}")

account.balance = 250

print(f"💰 balance → {account.balance}")


# ============================================================
# 🏛️ 25 — Class Decorator
# ============================================================

def add_marker(cls):
    cls.marker = "🚀"
    return cls


@add_marker
class Plugin:
    pass


print("\n🏛️ CLASS DECORATOR")
print(f"Plugin.marker → {Plugin.marker}")


# ============================================================
# 📚 26 — Class Registry Decorator
# ============================================================

registry: dict[str, type] = {}


def register(name: str):
    def decorator(cls: type):
        registry[name] = cls
        return cls

    return decorator


@register("payment")
class PaymentProcessor:

    def process(self):
        return "💳 Payment processed"


@register("refund")
class RefundProcessor:

    def process(self):
        return "↩️ Refund processed"


print("\n📚 CLASS REGISTRY")

for name, cls in registry.items():
    print(
        f"🔑 {name} → "
        f"{cls().__class__.__name__}"
    )

print(
    registry["payment"]().process()
)

print(
    registry["refund"]().process()
)


# ============================================================
# ⚡ 27 — Async Decorator
# ============================================================

def async_log(function):
    @functools.wraps(function)
    async def wrapper(*args, **kwargs):
        print(
            f"⚡ Async start → "
            f"{function.__name__}"
        )

        result = await function(
            *args,
            **kwargs,
        )

        print(
            f"⚡ Async end → "
            f"{function.__name__}"
        )

        return result

    return wrapper


@async_log
async def fetch_data() -> dict[str, str]:
    await asyncio.sleep(0.01)

    return {
        "status": "ok",
    }


print("\n⚡ ASYNC DECORATOR")

async_result = asyncio.run(
    fetch_data()
)

print(f"📦 async result → {async_result}")


# ============================================================
# 🧩 28 — Async Retry-Style Decorator
# ============================================================

async_retry_state = {
    "calls": 0,
}


def async_retry(
    attempts: int,
    delay: float = 0.02,
):
    if attempts < 1:
        raise ValueError(
            "attempts must be >= 1"
        )

    def decorator(function):
        @functools.wraps(function)
        async def wrapper(*args, **kwargs):
            last_error = None

            for attempt in range(
                1,
                attempts + 1,
            ):
                try:
                    return await function(
                        *args,
                        **kwargs,
                    )

                except TemporaryError as error:
                    last_error = error

                    print(
                        f"⚠️ Async attempt "
                        f"{attempt}/{attempts}"
                    )

                    if attempt < attempts:
                        await asyncio.sleep(delay)

            raise last_error

        return wrapper

    return decorator


@async_retry(
    attempts=3,
)
async def unstable_async_operation():
    async_retry_state["calls"] += 1

    if async_retry_state["calls"] < 2:
        raise TemporaryError(
            "Temporary async failure"
        )

    return "✅ Async success"


print("\n🧩 ASYNC RETRY")

print(
    asyncio.run(
        unstable_async_operation()
    )
)


# ============================================================
# 🧪 29 — Debug Decorator
# ============================================================

def debug(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(
            f"\n🔍 DEBUG → {function.__name__}"
        )
        print(f"📥 args   → {args}")
        print(f"🏷️ kwargs → {kwargs}")

        try:
            result = function(
                *args,
                **kwargs,
            )

        except Exception as error:
            print(
                f"🚨 error → "
                f"{type(error).__name__}: {error}"
            )
            raise

        else:
            print(f"📤 result → {result}")
            return result

    return wrapper


@debug
def calculate(a, b):
    return a * b


print("\n🧪 DEBUG DECORATOR")
print(calculate(7, 8))


# ============================================================
# 📊 30 — Decorator Overhead Awareness
# ============================================================

def identity_decorator(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


@identity_decorator
def fast_function(value):
    return value + 1


print("\n📊 PERFORMANCE AWARENESS")

start = time.perf_counter()

for number in range(10_000):
    fast_function(number)

elapsed = time.perf_counter() - start

print(
    f"⏱️ 10,000 decorated calls → "
    f"{elapsed:.6f}s"
)

print(
    "🧠 Decorators add wrapper overhead; "
    "measure before optimizing hot paths."
)


# ============================================================
# 🔒 31 — Security Awareness
# ============================================================

print("\n🔒 SECURITY AWARENESS")

print(
    """
🔐 Decorators can help enforce:
✅ Authorization
✅ Validation
✅ Auditing
✅ Rate-limit checks

But:
⚠️ A decorator alone is not a complete security boundary.
⚠️ Server-side trusted state must drive authorization.
"""
)


# ============================================================
# 🏗️ 32 — Production Decorator Stack
# ============================================================

def metrics(function: Callable[..., Any]):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(
            f"📊 metrics.start → {function.__name__}"
        )

        try:
            return function(
                *args,
                **kwargs,
            )
        finally:
            print(
                f"📊 metrics.end → {function.__name__}"
            )

    return wrapper


@log_call
@metrics
@timed
def process_order(order_id: int) -> str:
    return f"✅ Order {order_id} processed"


print("\n🏗️ PRODUCTION DECORATOR STACK")

print(process_order(101))

print(
    """
Decoration:
process_order
   ↓
timed
   ↓
metrics
   ↓
log_call

Call path:
log_call
   ↓
metrics
   ↓
timed
   ↓
original
"""
)


# ============================================================
# 🧪 33 — Decoration Order Trace
# ============================================================

events: list[str] = []


def record(name: str):
    def decorator(function):
        events.append(
            f"{name}:decorate"
        )

        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            events.append(
                f"{name}:before"
            )

            result = function(
                *args,
                **kwargs,
            )

            events.append(
                f"{name}:after"
            )

            return result

        return wrapper

    return decorator


@record("A")
@record("B")
def traced_function():
    events.append(
        "original"
    )


print("\n🧪 DECORATION ORDER")

print(
    "Before call →",
    events,
)

traced_function()

print(
    "After call  →",
    events,
)


# ============================================================
# ⚠️ 34 — Common Mistake Awareness
# ============================================================

print("\n⚠️ COMMON MISTAKES")

print("1️⃣ ❌ Forgetting functools.wraps.")
print("2️⃣ ❌ Losing the original return value.")
print("3️⃣ ❌ Swallowing exceptions unintentionally.")
print("4️⃣ ❌ Forgetting *args / **kwargs in generic wrappers.")
print("5️⃣ ❌ Ignoring decorator order.")
print("6️⃣ ❌ Using sync wrapper for async callable without awaiting.")
print("7️⃣ ❌ Sharing mutable decorator state unintentionally.")
print("8️⃣ ❌ Using decorators to hide important business logic.")
print("9️⃣ ❌ Assuming authorization decorator alone guarantees security.")
print("🔟 ❌ Blindly adding retry to permanent failures.")


# ============================================================
# 🧪 35 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

print(
    """
Given:

@A
@B
def test():
    ...

Equivalent:

test = A(
    B(test)
)

Therefore:
🪜 Decoration application:
B first → A second

📞 Call path:
A wrapper → B wrapper → original
"""
)


# ============================================================
# 🧠 36 — Decorator Mental Model
# ============================================================

print("\n" + "=" * 80)
print("🧠 DECORATOR MASTER MODEL")
print("=" * 80)

print(
    """
⚙️ Original Callable
        ↓
🪝 Decorator
        ↓
📦 Wrapper
        ↓
📥 *args / **kwargs
        ↓
⚙️ Original call
        ↓
📤 Result
        ↓
🔙 Wrapper return

Decorator factory:
🏭 config
   ↓
🪝 decorator
   ↓
📦 wrapper

Async:
⚡ async wrapper
   ↓
await original()

Class:
🏛️ class decorator
   ↓
📦 transformed/registered class
"""
)


# ============================================================
# 🎯 37 — Checklist
# ============================================================

checklist = [
    "🧠 Functions as objects",
    "📦 Function references",
    "📞 Function arguments",
    "📤 Function return values",
    "🧠 Closures",
    "🪄 Basic decorators",
    "@ syntax",
    "🔄 Decoration time",
    "📞 Call time",
    "*args",
    "**kwargs",
    "📤 Return preservation",
    "🚨 Exception preservation",
    "🏷️ functools.wraps",
    "🔗 __wrapped__",
    "🪜 Stacking",
    "🎯 Decorator order",
    "🏭 Decorator factory",
    "📦 Parameterized decorators",
    "⏱️ Timing",
    "🪵 Logging",
    "🔐 Authorization",
    "✅ Validation",
    "💾 Caching",
    "🔄 Retry",
    "🏷️ Method decorators",
    "@staticmethod",
    "@classmethod",
    "@property",
    "🏛️ Class decorators",
    "📚 Registry pattern",
    "⚡ Async decorators",
    "🧠 Decorator state",
    "🧪 Debugging",
    "📊 Performance awareness",
    "🔒 Security awareness",
    "🏗️ Production composition",
    "🧪 Prediction",
]

print("\n🎯 DECORATOR CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 80)
print("🚀 Python Decorators practice completed successfully!")
print("=" * 80)
