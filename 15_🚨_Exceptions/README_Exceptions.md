# 🚨 Python Exceptions

> 🎯 **Goal:** Python exceptions ko deeply understand karna — **errors vs exceptions, exception hierarchy, `try/except/else/finally`, `raise`, custom exceptions, exception chaining, traceback, cleanup, EAFP vs LBYL, context managers, logging aur production-level error handling**.

---

# 🗺️ Exceptions Learning Map

| # | 🚨 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Exception kya hai | Exceptional runtime flow |
| 02 | ⚠️ Error vs Exception | Important distinction |
| 03 | 🌳 Exception Hierarchy | `BaseException` tree |
| 04 | `Exception` | Normal application exceptions |
| 05 | 🧮 `ArithmeticError` | Arithmetic failures |
| 06 | `ZeroDivisionError` | Division by zero |
| 07 | 🔤 `ValueError` | Correct type, invalid value |
| 08 | `TypeError` | Wrong/incompatible type usage |
| 09 | 🔎 `NameError` | Name not found |
| 10 | 🧩 `UnboundLocalError` | Local binding trap |
| 11 | 📦 `IndexError` | Sequence index failure |
| 12 | 🔑 `KeyError` | Mapping key failure |
| 13 | 📁 `FileNotFoundError` | Missing file |
| 14 | 🔐 `PermissionError` | Access denied |
| 15 | ⏱️ `TimeoutError` | Timeout condition |
| 16 | 🛑 `StopIteration` | Iterator completion |
| 17 | 🧱 `try` | Risky operation block |
| 18 | 🛡️ `except` | Exception handling |
| 19 | 🎯 Specific Exceptions | Catch only what you handle |
| 20 | 📦 Multiple Exceptions | Several exception types |
| 21 | `as error` | Exception object |
| 22 | `else` | Success-only path |
| 23 | 🧹 `finally` | Cleanup path |
| 24 | `raise` | Explicit exception |
| 25 | 🔁 Re-raise | `raise` inside handler |
| 26 | 🧩 Custom Exceptions | Domain errors |
| 27 | 🌳 Custom Hierarchy | Domain exception tree |
| 28 | 🔗 Exception Chaining | `raise ... from ...` |
| 29 | 🫥 Suppress Context | `from None` |
| 30 | 🧠 Traceback | Debugging failure path |
| 31 | 📚 `traceback` Module | Programmatic tracebacks |
| 32 | ✅ Assertions | `assert` |
| 33 | 🛑 `KeyboardInterrupt` | User interruption |
| 34 | 🚪 `SystemExit` | Process exit |
| 35 | ⚠️ `BaseException` | Why not to catch broadly |
| 36 | 🧠 EAFP | Easier to ask forgiveness |
| 37 | 🔍 LBYL | Look before you leap |
| 38 | 📁 File Handling | Real exception flow |
| 39 | 🌐 API / Network | Production handling |
| 40 | 🔄 Retry | Transient failure strategy |
| 41 | ⏱️ Timeout | Bounded failure |
| 42 | 🪵 Logging | Observability |
| 43 | 🧩 Context Managers | Cleanup guarantees |
| 44 | ⚠️ Anti-Patterns | Bad exception handling |
| 45 | 🧪 Prediction Practice | Trace execution |
| 46 | 🏗️ Production Patterns | Robust design |
| 47 | 🏆 Exception Mastery | Complete mental model |

---

# 🧠 01. Exception Kya Hai?

**Exception** Python runtime mein exceptional condition ko represent karne wala object/event hai jo normal execution flow ko interrupt kar sakta hai.

Example:

```python
result = 10 / 0
```

Python:

```text
🧮 10 / 0
   ↓
💥 ZeroDivisionError
```

Mental model:

```text
Normal Flow
   ↓
⚙️ Operation
   ↓
💥 Exception
   ↓
🛡️ Handler
   ↓
➡️ Recovery / Cleanup / Propagation
```

---

# ⚠️ 02. Error vs Exception

Beginner language mein "error" broad term hai.

Python context mein:

```text
⚠️ Error
→ broad concept / failure

🚨 Exception
→ runtime exception object that can be raised/caught
```

Examples:

```python
ValueError
TypeError
KeyError
IndexError
OSError
```

Some failures are represented by exception subclasses.

---

# 🌳 03. Exception Hierarchy

High-level hierarchy:

```text
BaseException
│
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
│
└── Exception
    │
    ├── ArithmeticError
    │   ├── ZeroDivisionError
    │   └── OverflowError
    │
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    │
    ├── ValueError
    ├── TypeError
    ├── NameError
    │   └── UnboundLocalError
    ├── OSError
    │   ├── FileNotFoundError
    │   ├── PermissionError
    │   └── TimeoutError
    │
    └── RuntimeError
```

> 💡 This is a simplified learning map, not the complete built-in hierarchy.

---

# 🧱 04. `Exception`

Most application-level exceptions derive from:

```python
Exception
```

Common catch-all for ordinary application failures:

```python
try:
    ...
except Exception:
    ...
```

But only use a broad `Exception` catch when you have a meaningful handling strategy.

---

# 🧮 05. `ArithmeticError`

Arithmetic-related exception family:

```text
ArithmeticError
├── ZeroDivisionError
├── OverflowError
└── FloatingPointError
```

Example:

```python
try:
    result = 10 / 0
except ArithmeticError:
    print("🧮 Arithmetic problem")
```

More specific handling is usually better.

---

# 0️⃣ 06. `ZeroDivisionError`

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("🚨 Cannot divide by zero")
```

---

# 🔤 07. `ValueError`

Type generally correct ho sakta hai, but value invalid ho:

```python
int("hello")
```

Raises:

```text
ValueError
```

Handle:

```python
try:
    age = int("hello")
except ValueError:
    print("❌ Invalid integer")
```

---

# 🧬 08. `TypeError`

Wrong/incompatible type usage:

```python
"10" + 5
```

Raises:

```text
TypeError
```

Example:

```python
try:
    result = "10" + 5
except TypeError:
    print("🚨 Incompatible types")
```

---

# 🔎 09. `NameError`

Name lookup fail:

```python
try:
    print(username)
except NameError:
    print("🔎 Name not found")
```

---

# 🧩 10. `UnboundLocalError`

Local name scope issue:

```python
count = 10


def test():
    print(count)
    count = 20
```

This can raise:

```text
UnboundLocalError
```

because assignment makes `count` local inside the function.

---

# 📦 11. `IndexError`

Sequence index invalid:

```python
numbers = [10, 20]

try:
    print(numbers[5])
except IndexError:
    print("📦 Index does not exist")
```

---

# 🔑 12. `KeyError`

Dictionary key absent:

```python
user = {
    "name": "Kaushik"
}

try:
    print(user["age"])
except KeyError:
    print("🔑 Key not found")
```

Safer lookup:

```python
age = user.get("age")
```

Use exceptions when missing-key state itself is exceptional; use `.get()` when absence is expected.

---

# 📁 13. `FileNotFoundError`

```python
try:
    with open(
        "missing.txt",
        "r",
        encoding="utf-8",
    ) as file:
        data = file.read()

except FileNotFoundError:
    print("📁 File does not exist")
```

---

# 🔐 14. `PermissionError`

```python
try:
    with open(
        "protected.txt",
        "r",
        encoding="utf-8",
    ) as file:
        data = file.read()

except PermissionError:
    print("🔐 Permission denied")
```

Actual OS permissions determine whether it occurs.

---

# ⏱️ 15. `TimeoutError`

Some operations can signal timeout through:

```python
TimeoutError
```

Example pattern:

```python
try:
    perform_operation()
except TimeoutError:
    print("⏱️ Operation timed out")
```

---

# 🛑 16. `StopIteration`

Iterators signal exhaustion using `StopIteration`.

```python
iterator = iter([1, 2])

print(next(iterator))
print(next(iterator))

try:
    print(next(iterator))
except StopIteration:
    print("🛑 Iterator exhausted")
```

`for` loops handle normal iterator exhaustion internally.

---

# 🧱 17. `try`

Risky operation:

```python
try:
    result = 10 / 0
```

Flow:

```text
try
 ↓
operation
 ↓
💥 exception?
```

---

# 🛡️ 18. `except`

Exception handle:

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("🚨 Handled")
```

---

# 🎯 19. Catch Specific Exceptions

Prefer:

```python
try:
    age = int(value)
except ValueError:
    print("❌ Invalid age")
```

Over:

```python
try:
    age = int(value)
except Exception:
    print("❌ Something happened")
```

Why?

```text
✅ Precise
✅ Safer
✅ Easier debugging
✅ Less accidental swallowing
```

---

# 📦 20. Multiple Exception Types

Tuple syntax:

```python
try:
    ...
except (ValueError, TypeError):
    print("🚨 Input error")
```

Separate handlers when responses differ:

```python
try:
    ...
except ValueError:
    ...
except TypeError:
    ...
```

---

# `as error` 21. Exception Object

```python
try:
    int("hello")

except ValueError as error:
    print(f"🚨 Error: {error}")
```

Exception object contains useful information.

Some exceptions expose attributes such as:

```python
error.args
```

Specific exception types may provide more structured attributes.

---

# 📦 22. `else`

`try` ka `else` tab execute hota hai jab `try` block mein exception nahi aayi.

```python
try:
    result = 10 / 2

except ZeroDivisionError:
    print("🚨 Failed")

else:
    print(f"✅ Success: {result}")
```

Flow:

```text
try
 │
 ├── 💥 error → except
 │
 └── ✅ success → else
```

---

# 🧹 23. `finally`

`finally` cleanup ke liye hota hai.

```python
try:
    print("🔧 Work")

except Exception:
    print("🚨 Error")

finally:
    print("🧹 Cleanup")
```

Typical use:

```text
🗂️ Close resources
🔌 Release connection
🔓 Unlock
🧹 Cleanup
```

Context managers (`with`) often cleanup ko cleaner banate hain.

---

# 🚨 24. `raise`

Apni condition ke basis par exception raise:

```python
def withdraw(balance, amount):

    if amount > balance:
        raise ValueError(
            "Insufficient balance"
        )

    return balance - amount
```

Flow:

```text
❓ Invalid state?
   ↓
🚨 raise
   ↓
⬆️ propagate to caller
```

---

# 🔁 25. Re-Raise

Handler mein exception ko further propagate:

```python
try:
    risky_operation()

except ValueError:
    print("🪵 Logging context")
    raise
```

Bare:

```python
raise
```

current exception ko re-raise karta hai.

---

# 🧩 26. Custom Exceptions

Domain-specific errors:

```python
class PaymentError(Exception):
    pass
```

Then:

```python
raise PaymentError(
    "💳 Payment failed"
)
```

Why?

```text
✅ Domain meaning
✅ Specific catching
✅ Cleaner architecture
```

---

# 🌳 27. Custom Exception Hierarchy

```python
class ApplicationError(Exception):
    pass


class AuthenticationError(ApplicationError):
    pass


class AuthorizationError(ApplicationError):
    pass


class PaymentError(ApplicationError):
    pass
```

Hierarchy:

```text
ApplicationError
├── AuthenticationError
├── AuthorizationError
└── PaymentError
```

Now:

```python
except ApplicationError:
    ...
```

can handle all domain errors at one boundary.

---

# 🔗 28. Exception Chaining

Lower-level failure ko higher-level domain error mein translate:

```python
def load_user():
    try:
        data = fetch_data()

    except OSError as error:
        raise RuntimeError(
            "User data unavailable"
        ) from error
```

Flow:

```text
OSError
  ↓
🔗 caused by
  ↓
RuntimeError
```

This preserves causal context.

---

# 🫥 29. `raise ... from None`

Sometimes underlying context intentionally hide karna:

```python
try:
    int("hello")
except ValueError:
    raise RuntimeError(
        "Invalid configuration"
    ) from None
```

This suppresses exception context display.

Use carefully; hiding causal information can hurt debugging.

---

# 🧠 30. Traceback

Unhandled exception par Python traceback show karta hai.

Example:

```python
def divide():
    return 10 / 0


def run():
    return divide()


run()
```

Traceback roughly tells:

```text
run()
 ↓
divide()
 ↓
ZeroDivisionError
```

Traceback ka purpose:

```text
📍 Where
📞 Call path
🚨 What failed
```

---

# 📚 31. `traceback` Module

Programmatically traceback inspect/log:

```python
import traceback

try:
    10 / 0

except ZeroDivisionError:
    traceback.print_exc()
```

String form:

```python
trace = traceback.format_exc()
```

Useful for logging systems.

---

# ✅ 32. `assert`

Development-time assumptions:

```python
age = 25

assert age >= 0
```

With message:

```python
assert age >= 0, "Age cannot be negative"
```

Important:

```text
assert
≠
production input validation
```

Assertions can be disabled with Python optimization (`-O`), so user-controlled input validation should use explicit checks and exceptions.

---

# 🛑 33. `KeyboardInterrupt`

Ctrl+C se commonly raised:

```python
KeyboardInterrupt
```

It inherits from `BaseException`, not `Exception`.

Usually don't catch it with:

```python
except Exception:
```

because it isn't an `Exception` subclass.

---

# 🚪 34. `SystemExit`

`sys.exit()` raises `SystemExit`.

```python
import sys

sys.exit("👋 Exiting")
```

Also inherits directly from `BaseException`.

---

# ⚠️ 35. Why Not Catch `BaseException`?

Avoid:

```python
except BaseException:
    ...
```

in normal application code.

Why?

It also catches:

```text
🛑 KeyboardInterrupt
🚪 SystemExit
🌱 GeneratorExit
```

Usually application handlers should catch:

```python
Exception
```

or, even better, the specific exception types they can meaningfully handle.

---

# 🧠 36. EAFP

**EAFP = Easier to Ask Forgiveness than Permission**

Try operation directly:

```python
try:
    value = data["name"]
except KeyError:
    value = "Guest"
```

This style can be natural in Python.

---

# 🔍 37. LBYL

**LBYL = Look Before You Leap**

Check first:

```python
if "name" in data:
    value = data["name"]
else:
    value = "Guest"
```

Which one is better depends on semantics and whether the check accurately predicts the operation.

---

# 🧠 EAFP vs LBYL

```text
EAFP
  ↓
Try
  ↓
Handle failure

LBYL
  ↓
Check
  ↓
Perform
```

Python often favors EAFP when the operation itself is the best source of truth.

---

# 📁 38. File Handling

Production-style:

```python
from pathlib import Path

path = Path("config.json")

try:
    text = path.read_text(
        encoding="utf-8"
    )

except FileNotFoundError:
    print("📁 Config missing")

except PermissionError:
    print("🔐 No permission")

else:
    print("✅ Config loaded")

finally:
    print("🧹 File operation finished")
```

Using `Path` + context managers can make file handling clearer.

---

# 🌐 39. API / Network Error Handling

Conceptually:

```python
try:
    response = call_api()

except TimeoutError:
    print("⏱️ Request timed out")

except ConnectionError:
    print("🌐 Connection failed")

else:
    print("✅ Request succeeded")
```

Different errors may need different policies:

```text
Timeout
→ maybe retry

Authentication
→ refresh/login

Validation
→ fix request

Permanent failure
→ don't blindly retry
```

---

# 🔄 40. Retry Strategy

Not every exception should be retried.

Transient:

```text
⏱️ timeout
🌐 temporary connection issue
🚦 rate limiting
```

Often retryable with:

```text
⏳ backoff
🎯 retry limit
🎲 jitter
```

Permanent:

```text
❌ validation error
❌ authentication failure
❌ malformed request
```

Usually not blindly retryable.

---

# ⏱️ 41. Timeout as Error Boundary

Always bound operations that can otherwise wait indefinitely.

Conceptually:

```text
🌐 Request
   ↓
⏱️ Timeout
   ↓
🚨 TimeoutError
   ↓
🔄 Retry / Fail
```

A retry without a timeout can make failure recovery worse.

---

# 🪵 42. Logging Exceptions

Use logging rather than only `print()` in production services.

```python
import logging

logger = logging.getLogger(__name__)

try:
    risky_operation()

except ValueError:
    logger.exception(
        "🚨 Failed to process value"
    )
```

`logger.exception()` is intended for use inside an exception handler and includes traceback information.

---

# 🧩 43. Context Managers

Instead of manually managing cleanup:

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

Prefer:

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
🔓 Acquire resource
 ↓
⚙️ Work
 ↓
🧹 Cleanup automatically
```

---

# 🚨 44. Exception Anti-Patterns

## ❌ Bare `except`

```python
try:
    risky()
except:
    pass
```

Problems:

```text
❌ Swallows bugs
❌ Hides interrupts/system exits
❌ Hard to debug
```

---

## ❌ Catch and ignore

```python
except Exception:
    pass
```

If failure genuinely doesn't matter, document why. Otherwise handle/log/propagate appropriately.

---

## ❌ Catch too broadly

```python
except Exception:
    print("Something failed")
```

Can hide unrelated programming bugs.

---

## ❌ Use exceptions for ordinary control flow everywhere

Exceptions are appropriate for exceptional/failure paths; ordinary expected branching often reads better with normal control flow.

---

## ❌ Raise generic exception for every domain failure

Instead of:

```python
raise Exception("Payment failed")
```

Prefer:

```python
raise PaymentError("Payment failed")
```

---

## ❌ Lose causal context

Avoid unnecessarily replacing:

```python
except OSError:
    raise RuntimeError("Failed")
```

Prefer when causality matters:

```python
except OSError as error:
    raise RuntimeError("Failed") from error
```

---

# 🧠 45. Exception Flow Diagram

```text
                    ⚙️ NORMAL EXECUTION
                           │
                           ▼
                         try
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
          ✅ Success                 💥 Exception
              │                         │
              ▼                         ▼
            else                    except
              │                         │
              └────────────┬────────────┘
                           ▼
                        finally
                           │
                           ▼
                       ➡️ Continue
                    or propagate/return
```

---

# 🌳 46. Exception Hierarchy Mental Model

```text
                 🧱 BaseException
                        │
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
   SystemExit      KeyboardInterrupt   Exception
                                          │
                  ┌───────────────────────┼────────────────────┐
                  ▼                       ▼                    ▼
             ValueError               TypeError            OSError
                  │                       │                    │
                  │                       │          ┌─────────┼─────────┐
                  │                       │          ▼         ▼         ▼
                  │                       │      FileNotFound Permission Timeout
                  │                       │
                  ▼                       ▼
               your domain errors
```

---

# 🧩 47. Custom Domain Example

```python
class AppError(Exception):
    """Base application exception."""


class UserNotFoundError(AppError):
    """Raised when a user cannot be found."""


class PermissionDeniedError(AppError):
    """Raised when access is not allowed."""


def get_user(user_id):
    users = {
        1: "Kaushik",
    }

    try:
        return users[user_id]

    except KeyError as error:
        raise UserNotFoundError(
            f"User {user_id} not found"
        ) from error
```

Boundary:

```python
try:
    get_user(99)

except UserNotFoundError as error:
    print(f"🔎 {error}")
```

---

# 🧪 48. Prediction Practice

### Challenge 1

```python
try:
    print(10 / 0)
except ZeroDivisionError:
    print("A")
else:
    print("B")
finally:
    print("C")
```

### Challenge 2

```python
try:
    int("10")
except ValueError:
    print("A")
else:
    print("B")
```

### Challenge 3

```python
try:
    int("hello")
except (ValueError, TypeError):
    print("A")
```

### Challenge 4

```python
def test():
    try:
        return "A"
    finally:
        print("B")

print(test())
```

### Challenge 5

```python
class AppError(Exception):
    pass


try:
    raise AppError("Failed")
except AppError as error:
    print(error)
```

### Challenge 6

```python
try:
    raise ValueError("Original")
except ValueError as error:
    raise RuntimeError("Higher level") from error
```

Trace the cause chain.

---

# 🧪 49. Complete Exception Practice

```python
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class ApplicationError(Exception):
    """Base application exception."""


class InvalidAgeError(ApplicationError):
    """Invalid age supplied."""


class UserNotFoundError(ApplicationError):
    """Requested user was not found."""


def parse_age(value):
    try:
        age = int(value)

    except (TypeError, ValueError) as error:
        raise InvalidAgeError(
            f"Invalid age: {value!r}"
        ) from error

    if age < 0:
        raise InvalidAgeError(
            "Age cannot be negative"
        )

    return age


def find_user(user_id):
    users = {
        1: {
            "name": "Kaushik",
            "age": 25,
        }
    }

    try:
        return users[user_id]

    except KeyError as error:
        raise UserNotFoundError(
            f"User {user_id} not found"
        ) from error


# ✅ Successful operation
try:
    age = parse_age("25")

except InvalidAgeError as error:
    print(f"🚨 {error}")

else:
    print(f"✅ Age = {age}")

finally:
    print("🧹 Age processing complete")


# 🔎 Missing user
try:
    user = find_user(99)

except UserNotFoundError as error:
    print(f"🔎 {error}")


# 📁 File handling
path = Path("config.json")

try:
    text = path.read_text(
        encoding="utf-8"
    )

except FileNotFoundError:
    print("📁 Config file missing")

except PermissionError:
    print("🔐 Config access denied")

else:
    print("✅ Config loaded")


# 🪵 Logging
try:
    10 / 0

except ZeroDivisionError:
    logger.exception(
        "🚨 Division operation failed"
    )
```

---

# 🏗️ 50. Production Error Boundary

Service boundary:

```python
def process_payment(request):

    try:
        validate_request(request)
        charge_payment(request)
        save_receipt(request)

    except ValidationError as error:
        return {
            "success": False,
            "code": "VALIDATION_ERROR",
            "message": str(error),
        }

    except PaymentError as error:
        return {
            "success": False,
            "code": "PAYMENT_ERROR",
            "message": str(error),
        }
```

Architecture:

```text
📥 Request
   ↓
🔍 Validation
   ↓
💳 Payment
   ↓
💾 Persistence
   ↓
📤 Success

       💥 Failure
           ↓
      🚨 Domain Exception
           ↓
      🛡️ Boundary Handler
           ↓
      📤 Structured Response
```

---

# 🧠 51. Exception Handling Layers

Production system mein layers separate rakhna useful hota hai:

```text
🔹 Low level
   OS / DB / network exceptions

        ↓ translate

🔹 Domain layer
   UserNotFoundError
   PaymentError
   AuthorizationError

        ↓ propagate

🔹 Application boundary
   API response
   job failure
   retry decision

        ↓

🔹 Observability
   🪵 logs
   📊 metrics
   🔔 alerts
```

---

# 🎯 52. Exception Design Strategy

```text
❓ Can I handle this here?
        │
       YES
        ↓
🛡️ Handle specifically

        │ NO
        ▼
🔁 Propagate

        │
        ▼
Need abstraction?
        │
       YES
        ↓
🔗 Wrap / translate
   using exception chaining
```

---

# 🏆 53. Exceptions Checklist

```text
☐ Explain exception
☐ Error vs exception distinction
☐ Exception hierarchy
☐ BaseException
☐ Exception
☐ ArithmeticError
☐ ZeroDivisionError
☐ ValueError
☐ TypeError
☐ NameError
☐ UnboundLocalError
☐ IndexError
☐ KeyError
☐ FileNotFoundError
☐ PermissionError
☐ TimeoutError
☐ StopIteration
☐ try
☐ except
☐ Specific exception handling
☐ Multiple exceptions
☐ Exception object with as
☐ try/except/else
☐ finally
☐ raise
☐ Re-raise
☐ Custom exceptions
☐ Custom hierarchy
☐ Exception chaining
☐ from None
☐ Traceback
☐ traceback module
☐ assert
☐ KeyboardInterrupt
☐ SystemExit
☐ BaseException handling
☐ EAFP
☐ LBYL
☐ File error handling
☐ Network error handling
☐ Retry strategy
☐ Timeout strategy
☐ Logging
☐ Context managers
☐ Anti-patterns
☐ Exception boundaries
☐ Production error design
☐ Failure-flow tracing
```

---

# 🏆 54. Mastery Standard

Tumhe ye flow instantly explain karna chahiye:

```python
def load_user(user_id):

    try:
        user = database.get(user_id)

    except DatabaseError as error:
        raise UserServiceError(
            "Could not load user"
        ) from error

    if user is None:
        raise UserNotFoundError(
            f"User {user_id} not found"
        )

    return user
```

Mental model:

```text
📞 load_user()
      ↓
🗄️ database.get()
      │
      ├── 💥 DatabaseError
      │       ↓
      │   🔗 UserServiceError
      │
      └── ✅ user
              │
              ├── None
              │    ↓
              │  🔎 UserNotFoundError
              │
              └── 📤 return user
```

Tumhe difference crystal clear hona chahiye:

```text
🚨 raise
→ exception generate/propagate

🛡️ except
→ exception handle

🧹 finally
→ cleanup

✅ else
→ no-error success path

🔗 from error
→ preserve causal chain

🪵 logger.exception()
→ record traceback in handler
```

---

# 🔥 Golden Rules

```text
1️⃣ 🚨 Exceptions abnormal/failure flow ko represent karte hain.

2️⃣ 🧱 Catch only exceptions you can meaningfully handle.

3️⃣ 🎯 Specific exception types > broad catch-all.

4️⃣ `try` → risky operation.

5️⃣ `except` → error handling.

6️⃣ `else` → try successful hone par.

7️⃣ `finally` → cleanup-oriented code.

8️⃣ `raise` → explicitly exception raise.

9️⃣ `raise` → current exception re-raise bhi kar sakta hai inside handler.

🔟 🧩 Custom exceptions domain meaning improve karte hain.

1️⃣1️⃣ 🔗 `raise ... from error` causal context preserve karta hai.

1️⃣2️⃣ 🫥 `from None` context display suppress karta hai; carefully use karo.

1️⃣3️⃣ 🪵 Production systems mein traceback + logging useful hai.

1️⃣4️⃣ ✅ `assert` production input validation ka replacement nahi.

1️⃣5️⃣ ⚠️ `except BaseException` normally avoid karo.

1️⃣6️⃣ 🧠 EAFP Python mein often natural hai, but LBYL bhi valid hai.

1️⃣7️⃣ 🔄 Retry only transient failures; permanent failures blindly retry mat karo.

1️⃣8️⃣ ⏱️ Timeouts failure boundaries ko bounded banate hain.

1️⃣9️⃣ 🧩 Context managers cleanup ko safer banate hain.

2️⃣0️⃣ 🏗️ Low-level exceptions ko appropriate layer par domain/application errors mein translate karo.
```

---

# 🚀 Next

➡️ **16_📁_File_Handling**

<div align="center">

### 🐍 Python Language Learning

**Exceptions → File Handling → Modules → Decorators → Context Managers**

🔥 **Don't hide failures. Handle them intentionally, preserve context, and recover only when recovery makes sense.**

</div>
