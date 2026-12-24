"""
🚨 Python Exceptions — Complete Practice
========================================

Covers:
🧠 Exception basics
⚠️ Error vs Exception
🌳 Exception hierarchy
🧮 ArithmeticError / ZeroDivisionError
🔤 ValueError
🧬 TypeError
🔎 NameError / UnboundLocalError
📦 IndexError / KeyError
📁 FileNotFoundError / PermissionError
⏱️ TimeoutError
🛑 StopIteration
🧱 try
🛡️ except
🎯 Specific exception handling
📦 Multiple exception types
🧩 Exception object
✅ else
🧹 finally
🚨 raise
🔁 Re-raise
🧩 Custom exceptions
🌳 Custom hierarchy
🔗 Exception chaining
🫥 from None
🧠 traceback
✅ assert
🛑 KeyboardInterrupt / SystemExit awareness
🧠 EAFP / LBYL
🔄 Retry strategy
⏱️ Timeout strategy
🪵 Logging
🧩 Context managers
🏗️ Production error boundary
🧪 Prediction practice
⚠️ Anti-pattern awareness
"""

from pathlib import Path
import logging
import time
import traceback


# ============================================================
# 🪵 01 — Logging Setup
# ============================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)

print("🚨 Python Exceptions")
print("=" * 75)


# ============================================================
# 🧠 02 — Basic Exception
# ============================================================

print("\n🧠 BASIC EXCEPTION")

try:
    result = 10 / 0
except ZeroDivisionError:
    print("🚨 Cannot divide by zero")


# ============================================================
# 🧮 03 — ArithmeticError
# ============================================================

print("\n🧮 ARITHMETIC ERROR")

try:
    result = 10 / 0
except ArithmeticError as error:
    print(
        f"🧮 Caught {type(error).__name__} → {error}"
    )


# ============================================================
# 🔤 04 — ValueError
# ============================================================

print("\n🔤 VALUEERROR")

try:
    age = int("hello")
except ValueError as error:
    print(f"❌ Invalid value → {error}")


# ============================================================
# 🧬 05 — TypeError
# ============================================================

print("\n🧬 TYPEERROR")

try:
    result = "10" + 5
except TypeError as error:
    print(f"❌ Incompatible types → {error}")


# ============================================================
# 🔎 06 — NameError
# ============================================================

print("\n🔎 NAMEERROR")

try:
    print(undefined_variable)
except NameError as error:
    print(f"🔎 Name not found → {error}")


# ============================================================
# 🧩 07 — UnboundLocalError
# ============================================================

scope_value = 10


def unbound_local_demo():
    try:
        print(scope_value)
        scope_value = 20
    except UnboundLocalError as error:
        print(
            f"⚠️ UnboundLocalError → {error}"
        )


print("\n🧩 UNBOUNDLOCALERROR")

unbound_local_demo()


# ============================================================
# 📦 08 — IndexError
# ============================================================

print("\n📦 INDEXERROR")

numbers = [10, 20]

try:
    print(numbers[5])
except IndexError as error:
    print(f"📦 Invalid index → {error}")


# ============================================================
# 🔑 09 — KeyError
# ============================================================

print("\n🔑 KEYERROR")

user = {
    "name": "Kaushik",
}

try:
    print(user["age"])
except KeyError as error:
    print(f"🔑 Missing key → {error}")

print(
    f"🛡️ Expected missing-key alternative → "
    f"{user.get('age')}"
)


# ============================================================
# 📁 10 — FileNotFoundError
# ============================================================

print("\n📁 FILENOTFOUNDERROR")

try:
    with open(
        "definitely_missing_file.txt",
        "r",
        encoding="utf-8",
    ) as file:
        file.read()

except FileNotFoundError as error:
    print(f"📁 File missing → {error}")


# ============================================================
# 🔐 11 — PermissionError Awareness
# ============================================================

print("\n🔐 PERMISSIONERROR")

print(
    "⚠️ PermissionError depends on OS/file permissions; "
    "demonstration handled below without intentionally "
    "changing system permissions."
)


def safe_read_file(path: str):
    try:
        with open(
            path,
            "r",
            encoding="utf-8",
        ) as file:
            return file.read()

    except FileNotFoundError:
        return None

    except PermissionError:
        print("🔐 Permission denied")
        return None


# ============================================================
# ⏱️ 12 — TimeoutError
# ============================================================

print("\n⏱️ TIMEOUTERROR")

try:
    raise TimeoutError(
        "⏱️ Simulated operation timeout"
    )
except TimeoutError as error:
    print(f"⏱️ Timeout handled → {error}")


# ============================================================
# 🛑 13 — StopIteration
# ============================================================

print("\n🛑 STOPITERATION")

iterator = iter([1, 2])

print(next(iterator))
print(next(iterator))

try:
    next(iterator)
except StopIteration:
    print("🛑 Iterator exhausted")


# ============================================================
# 🧱 14 — try / except / else / finally
# ============================================================

print("\n🧱 TRY / EXCEPT / ELSE / FINALLY")

try:
    result = 10 / 2

except ZeroDivisionError:
    print("🚨 Division failed")

else:
    print(f"✅ Success → {result}")

finally:
    print("🧹 finally always reaches this path unless control exits the process")


# ============================================================
# 🎯 15 — Specific Exception Handling
# ============================================================

def parse_age(value):
    try:
        return int(value)

    except ValueError:
        print(f"❌ Invalid age value → {value!r}")
        return None


print("\n🎯 SPECIFIC EXCEPTION")

print(parse_age("25"))
print(parse_age("hello"))


# ============================================================
# 📦 16 — Multiple Exception Types
# ============================================================

print("\n📦 MULTIPLE EXCEPTIONS")

values = [
    "100",
    None,
]

for value in values:
    try:
        print(int(value))

    except (TypeError, ValueError) as error:
        print(
            f"🚨 {type(error).__name__} → {error}"
        )


# ============================================================
# 🧩 17 — Exception Object
# ============================================================

print("\n🧩 EXCEPTION OBJECT")

try:
    int("abc")

except ValueError as error:
    print(f"🔴 type → {type(error).__name__}")
    print(f"💬 message → {error}")
    print(f"📦 args → {error.args}")


# ============================================================
# 🚨 18 — raise
# ============================================================

def withdraw(balance, amount):
    if amount < 0:
        raise ValueError(
            "Amount cannot be negative"
        )

    if amount > balance:
        raise ValueError(
            "Insufficient balance"
        )

    return balance - amount


print("\n🚨 RAISE")

try:
    print(withdraw(1000, 1500))
except ValueError as error:
    print(f"💳 Withdrawal failed → {error}")


# ============================================================
# 🔁 19 — Re-raise
# ============================================================

def parse_config(value):
    try:
        return int(value)

    except ValueError:
        logger.exception(
            "🪵 Low-level parsing failed"
        )
        raise


print("\n🔁 RE-RAISE")

try:
    parse_config("not-a-number")
except ValueError:
    print("⬆️ Exception propagated to caller")


# ============================================================
# 🧩 20 — Custom Exceptions
# ============================================================

class PaymentError(Exception):
    """💳 Base payment exception."""


def charge_payment(amount):
    if amount <= 0:
        raise PaymentError(
            "💳 Payment amount must be positive"
        )

    return f"✅ Charged {amount}"


print("\n🧩 CUSTOM EXCEPTION")

try:
    print(charge_payment(0))
except PaymentError as error:
    print(f"💳 {error}")


# ============================================================
# 🌳 21 — Custom Exception Hierarchy
# ============================================================

class ApplicationError(Exception):
    """🧱 Base application error."""


class AuthenticationError(ApplicationError):
    """🔐 Authentication failure."""


class AuthorizationError(ApplicationError):
    """🚫 Authorization failure."""


class UserNotFoundError(ApplicationError):
    """🔎 User not found."""


print("\n🌳 CUSTOM EXCEPTION HIERARCHY")

try:
    raise UserNotFoundError(
        "User 404 not found"
    )

except ApplicationError as error:
    print(
        f"🧩 Caught through parent class → "
        f"{type(error).__name__}: {error}"
    )


# ============================================================
# 🔗 22 — Exception Chaining
# ============================================================

def load_user_data():
    try:
        raise OSError(
            "🗄️ Database connection failed"
        )

    except OSError as error:
        raise UserNotFoundError(
            "Could not load user"
        ) from error


print("\n🔗 EXCEPTION CHAINING")

try:
    load_user_data()

except UserNotFoundError as error:
    print(f"🔎 Domain error → {error}")
    print(
        f"🔗 Original cause → "
        f"{type(error.__cause__).__name__}: "
        f"{error.__cause__}"
    )


# ============================================================
# 🫥 23 — from None
# ============================================================

def user_friendly_parse(value):
    try:
        int(value)

    except ValueError:
        raise ValueError(
            "❌ Invalid user input"
        ) from None


print("\n🫥 FROM NONE")

try:
    user_friendly_parse("abc")
except ValueError as error:
    print(f"💬 {error}")


# ============================================================
# 🧠 24 — Traceback Module
# ============================================================

print("\n🧠 TRACEBACK")

try:
    10 / 0

except ZeroDivisionError:
    formatted_traceback = traceback.format_exc()

    print(
        "📝 Traceback captured as string:"
    )
    print(formatted_traceback)


# ============================================================
# ✅ 25 — assert
# ============================================================

print("\n✅ ASSERT")

age = 25

assert age >= 0, (
    "Age must not be negative"
)

print("✅ Assertion passed")

print(
    "⚠️ Use assertions for internal/development assumptions, "
    "not as the only validation for untrusted input."
)


# ============================================================
# 🛑 26 — BaseException Awareness
# ============================================================

print("\n🛑 BASEEXCEPTION AWARENESS")

print(
    "⚠️ SystemExit and KeyboardInterrupt inherit from "
    "BaseException rather than Exception."
)

print(
    "✅ Normal application handlers should usually catch "
    "specific exceptions or Exception, not BaseException."
)


# ============================================================
# 🧠 27 — EAFP
# ============================================================

print("\n🧠 EAFP")

data = {
    "name": "Kaushik",
}

try:
    value = data["name"]
except KeyError:
    value = "Guest"

print(f"✅ EAFP result → {value}")


# ============================================================
# 🔍 28 — LBYL
# ============================================================

print("\n🔍 LBYL")

if "name" in data:
    value = data["name"]
else:
    value = "Guest"

print(f"✅ LBYL result → {value}")


# ============================================================
# 📁 29 — Real File Error Boundary
# ============================================================

print("\n📁 FILE ERROR BOUNDARY")

demo_file = Path("exceptions_demo.txt")

demo_file.write_text(
    "🐍 Python\n"
    "🚨 Exceptions\n",
    encoding="utf-8",
)

try:
    text = demo_file.read_text(
        encoding="utf-8"
    )

except FileNotFoundError:
    print("📁 File missing")

except PermissionError:
    print("🔐 Permission denied")

else:
    print("✅ File loaded")
    print(text)

finally:
    print("🧹 File operation finished")


# ============================================================
# 🔄 30 — Retry Strategy
# ============================================================

class TemporaryError(Exception):
    """🔄 Simulated transient error."""


attempts = 0


def unstable_operation():
    global attempts

    attempts += 1

    if attempts < 3:
        raise TemporaryError(
            f"Temporary failure on attempt {attempts}"
        )

    return "✅ Operation succeeded"


print("\n🔄 RETRY STRATEGY")

max_retries = 5

for attempt in range(1, max_retries + 1):

    try:
        result = unstable_operation()
        print(result)
        break

    except TemporaryError as error:
        print(f"⚠️ Attempt {attempt}: {error}")

        if attempt == max_retries:
            print("❌ Retry limit reached")
            break

        delay = 0.05 * (2 ** (attempt - 1))
        print(f"⏳ Backoff → {delay:.2f}s")

        time.sleep(delay)


# ============================================================
# ⏱️ 31 — Timeout Boundary
# ============================================================

def bounded_operation():
    # Simulated timeout condition.
    raise TimeoutError(
        "⏱️ Simulated timeout"
    )


print("\n⏱️ TIMEOUT BOUNDARY")

try:
    bounded_operation()

except TimeoutError as error:
    print(
        f"⏱️ Timeout handled → {error}"
    )


# ============================================================
# 🪵 32 — Logging Exceptions
# ============================================================

print("\n🪵 LOGGING")

try:
    result = 10 / 0

except ZeroDivisionError:
    logger.exception(
        "🚨 Arithmetic operation failed"
    )


# ============================================================
# 🧩 33 — Context Manager Cleanup
# ============================================================

print("\n🧩 CONTEXT MANAGER")

context_file = Path(
    "context_manager_demo.txt"
)

try:
    with context_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        file.write(
            "🧹 Resource will be closed automatically."
        )

    print("✅ Context manager completed")

except OSError as error:
    print(f"🚨 File operation failed → {error}")


# ============================================================
# 🏗️ 34 — Domain Service Boundary
# ============================================================

class ValidationError(ApplicationError):
    """📝 Request validation failed."""


class PaymentServiceError(ApplicationError):
    """💳 Payment service failed."""


def validate_payment_request(request):
    if "amount" not in request:
        raise ValidationError(
            "Missing amount"
        )

    if request["amount"] <= 0:
        raise ValidationError(
            "Amount must be positive"
        )


def process_payment(request):
    try:
        validate_payment_request(request)

        if request["amount"] > 10_000:
            raise PaymentError(
                "Payment limit exceeded"
            )

        return {
            "success": True,
            "amount": request["amount"],
        }

    except PaymentError as error:
        raise PaymentServiceError(
            "Payment processing failed"
        ) from error


print("\n🏗️ SERVICE ERROR BOUNDARY")

requests = [
    {"amount": 500},
    {"amount": 20_000},
    {},
]

for request in requests:

    try:
        result = process_payment(request)
        print(f"✅ Success → {result}")

    except ValidationError as error:
        print(
            f"📝 Validation error → {error}"
        )

    except PaymentServiceError as error:
        print(
            f"💳 Payment service error → {error}"
        )


# ============================================================
# 🧠 35 — Exception Flow Trace
# ============================================================

def level_three():
    raise RuntimeError(
        "💥 Failure at level three"
    )


def level_two():
    return level_three()


def level_one():
    return level_two()


print("\n🧠 EXCEPTION PROPAGATION")

try:
    level_one()

except RuntimeError as error:
    print(f"🚨 Caught at boundary → {error}")


# ============================================================
# 🧪 36 — Prediction Practice
# ============================================================

print("\n🧪 PREDICTION PRACTICE")

try:
    print(10 / 0)

except ZeroDivisionError:
    print("1️⃣ A")

else:
    print("1️⃣ B")

finally:
    print("1️⃣ C")


try:
    int("10")

except ValueError:
    print("2️⃣ A")

else:
    print("2️⃣ B")


def return_finally():
    try:
        return "A"
    finally:
        print("3️⃣ finally executed")


print(
    f"3️⃣ result → {return_finally()}"
)


# ============================================================
# ⚠️ 37 — Anti-Pattern Awareness
# ============================================================

print("\n⚠️ ANTI-PATTERN AWARENESS")

print("❌ Avoid bare except: except:")
print("❌ Avoid except Exception: pass without a reason.")
print("❌ Avoid swallowing useful traceback information.")
print("❌ Don't blindly retry permanent failures.")
print("❌ Don't use assert as the only untrusted-input validation.")
print("❌ Don't normally catch BaseException.")


# ============================================================
# 🧠 38 — Exception Decision Model
# ============================================================

print("\n" + "=" * 75)
print("🧠 EXCEPTION DECISION MODEL")
print("=" * 75)

print(
    """
🚨 Failure
   │
   ▼
Can I handle it here?
   │
 ┌─┴─┐
 ✅   ❌
 │    │
 🛡️   🔁 propagate
 │
 ▼
Specific handling

Need abstraction?
   ↓
🔗 Wrap / translate
   ↓
raise ... from original

Cleanup needed?
   ↓
🧹 finally / context manager

Transient failure?
   ↓
🔄 bounded retry + backoff

Unexpected application failure?
   ↓
🪵 log traceback + propagate/boundary handling
"""
)


# ============================================================
# 🎯 39 — Checklist
# ============================================================

checklist = [
    "🧠 Exception basics",
    "⚠️ Error vs exception",
    "🌳 Exception hierarchy",
    "🧮 ArithmeticError",
    "🚨 ZeroDivisionError",
    "🔤 ValueError",
    "🧬 TypeError",
    "🔎 NameError",
    "🧩 UnboundLocalError",
    "📦 IndexError",
    "🔑 KeyError",
    "📁 FileNotFoundError",
    "🔐 PermissionError",
    "⏱️ TimeoutError",
    "🛑 StopIteration",
    "🧱 try",
    "🛡️ except",
    "🎯 Specific exceptions",
    "📦 Multiple exceptions",
    "🧩 Exception object",
    "✅ else",
    "🧹 finally",
    "🚨 raise",
    "🔁 re-raise",
    "🧩 Custom exceptions",
    "🌳 Custom hierarchy",
    "🔗 Exception chaining",
    "🫥 from None",
    "🧠 traceback",
    "✅ assert",
    "🛑 BaseException awareness",
    "🧠 EAFP",
    "🔍 LBYL",
    "🔄 Retry strategy",
    "⏱️ Timeout boundary",
    "🪵 Logging",
    "🧩 Context managers",
    "🏗️ Service error boundary",
    "🧪 Prediction",
    "⚠️ Anti-patterns",
]

print("\n🎯 EXCEPTION CHECKLIST")

for item in checklist:
    print(f"✅ {item}")


# ============================================================
# 🚀 Entry Point
# ============================================================

print("\n" + "=" * 75)
print("🚀 Python Exceptions practice completed successfully!")
print("=" * 75)
