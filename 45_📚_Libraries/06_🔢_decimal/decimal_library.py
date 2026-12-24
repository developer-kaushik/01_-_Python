"""
🐍 Python decimal Library — One-File Master Lab

Run:
    python decimal_library.py

Covers:
Decimal creation, exact decimal arithmetic, float pitfalls,
Context/precision, localcontext, rounding, quantize, comparison,
NaN/Infinity, traps/flags, Decimal methods, tuples, fma,
money/tax/discount/interest calculations, serialization,
validation, and production-style patterns.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import (
    BasicContext,
    Context,
    Decimal,
    DecimalException,
    DivisionByZero,
    FloatOperation,
    Inexact,
    InvalidOperation,
    Overflow,
    ROUND_05UP,
    ROUND_CEILING,
    ROUND_DOWN,
    ROUND_FLOOR,
    ROUND_HALF_DOWN,
    ROUND_HALF_EVEN,
    ROUND_HALF_UP,
    ROUND_UP,
    Rounded,
    Subnormal,
    Underflow,
    getcontext,
    localcontext,
    setcontext,
)
import json
import sys


def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def show(label: str, value: object) -> None:
    print(f"{label:<34} → {value!r}")


def attempt(label: str, fn) -> None:
    try:
        show(label, fn())
    except Exception as exc:
        print(
            f"{label:<34} → "
            f"{type(exc).__name__}: {exc}"
        )


# ============================================================
# 01. BASIC DECIMAL
# ============================================================

def basic_decimal() -> None:
    section("01 🧮 Basic Decimal")

    price = Decimal("19.99")
    tax = Decimal("1.80")
    total = price + tax

    show("price", price)
    show("tax", tax)
    show("total", total)
    show("type", type(total).__name__)


# ============================================================
# 02. EXACT DECIMAL FROM STRING
# ============================================================

def exact_string_input() -> None:
    section("02 🎯 Exact Decimal from String")

    a = Decimal("0.1")
    b = Decimal("0.2")
    c = a + b

    show("a", a)
    show("b", b)
    show("a + b", c)
    show("equals Decimal('0.3')", c == Decimal("0.3"))


# ============================================================
# 03. FLOAT PITFALL
# ============================================================

def float_pitfall() -> None:
    section("03 ⚠️ Float vs Decimal")

    float_result = 0.1 + 0.2
    decimal_result = (
        Decimal("0.1") + Decimal("0.2")
    )

    show("0.1 + 0.2 (float)", float_result)
    show("0.1 + 0.2 (Decimal)", decimal_result)
    show("float == 0.3", float_result == 0.3)
    show(
        "Decimal == Decimal('0.3')",
        decimal_result == Decimal("0.3"),
    )

    print(
        "\n🧠 Prefer Decimal('0.1') for exact human-decimal input."
    )


# ============================================================
# 04. DECIMAL FROM FLOAT
# ============================================================

def decimal_from_float() -> None:
    section("04 🚨 Decimal(float)")

    from_float = Decimal(0.1)
    from_string = Decimal("0.1")

    show("Decimal(0.1)", from_float)
    show("Decimal('0.1')", from_string)
    show("equal?", from_float == from_string)

    print(
        "\nDecimal(0.1) captures the exact binary float value."
    )


# ============================================================
# 05. INTEGER INPUT
# ============================================================

def integer_input() -> None:
    section("05 🔢 Integer Input")

    a = Decimal(100)
    b = Decimal(-25)

    show("Decimal(100)", a)
    show("Decimal(-25)", b)
    show("sum", a + b)


# ============================================================
# 06. CONTEXT / PRECISION
# ============================================================

def context_precision() -> None:
    section("06 🎯 Context Precision")

    print("current precision:", getcontext().prec)

    with localcontext() as ctx:
        ctx.prec = 6
        show(
            "1 / 7 (prec=6)",
            Decimal(1) / Decimal(7),
        )

    with localcontext() as ctx:
        ctx.prec = 20
        show(
            "1 / 7 (prec=20)",
            Decimal(1) / Decimal(7),
        )


# ============================================================
# 07. LOCALCONTEXT RESTORATION
# ============================================================

def local_context() -> None:
    section("07 🔒 localcontext()")

    before = getcontext().prec

    with localcontext() as ctx:
        ctx.prec = 4
        show(
            "inside",
            Decimal("12345") / Decimal("7"),
        )

    show("outside precision", getcontext().prec)
    assert getcontext().prec == before


# ============================================================
# 08. ROUNDING
# ============================================================

def rounding_demo() -> None:
    section("08 🎲 Rounding Modes")

    value = Decimal("2.5")
    quantum = Decimal("1")

    modes = [
        ROUND_CEILING,
        ROUND_FLOOR,
        ROUND_DOWN,
        ROUND_UP,
        ROUND_HALF_DOWN,
        ROUND_HALF_EVEN,
        ROUND_HALF_UP,
        ROUND_05UP,
    ]

    for mode in modes:
        print(
            f"{mode:<18} → "
            f"{value.quantize(quantum, rounding=mode)}"
        )


# ============================================================
# 09. QUANTIZE
# ============================================================

def quantize_demo() -> None:
    section("09 📏 quantize()")

    for value in [
        Decimal("10"),
        Decimal("10.1"),
        Decimal("10.125"),
        Decimal("10.129"),
    ]:
        result = value.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )
        print(f"{value:<10} → {result}")


# ============================================================
# 10. MONEY ROUNDING
# ============================================================

def money_rounding() -> None:
    section("10 💳 Money Rounding")

    amount = Decimal("123.4567")

    result = amount.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )

    show("raw", amount)
    show("currency amount", result)


# ============================================================
# 11. COMPARISON
# ============================================================

def comparison_demo() -> None:
    section("11 ⚖️ Comparison")

    a = Decimal("10.00")
    b = Decimal("10")

    print("a == b:", a == b)
    print("a < b:", a < b)
    print("a <= b:", a <= b)
    print("a.compare(b):", a.compare(b))


# ============================================================
# 12. SPECIAL VALUES
# ============================================================

def special_values() -> None:
    section("12 ♾️ NaN / Infinity / Signed Zero")

    values = [
        Decimal("NaN"),
        Decimal("Infinity"),
        Decimal("-Infinity"),
        Decimal("0"),
        Decimal("-0"),
    ]

    for value in values:
        print(
            f"{str(value):>10} | "
            f"finite={value.is_finite()} | "
            f"nan={value.is_nan()} | "
            f"inf={value.is_infinite()} | "
            f"signed={value.is_signed()} | "
            f"zero={value.is_zero()}"
        )

    nan = Decimal("NaN")
    attempt("NaN == NaN", lambda: nan == nan)
    attempt(
        "Infinity - Infinity",
        lambda: Decimal("Infinity") - Decimal("Infinity"),
    )


# ============================================================
# 13. DECIMAL HELPERS
# ============================================================

def decimal_helpers() -> None:
    section("13 🧰 Decimal Helpers")

    value = Decimal("-123.4500")

    show("value", value)
    show("copy_abs", value.copy_abs())
    show("copy_negate", value.copy_negate())
    show("normalize", value.normalize())
    show(
        "copy_sign(+99)",
        value.copy_sign(Decimal("99")),
    )
    show("next_plus", value.next_plus())
    show("next_minus", value.next_minus())


# ============================================================
# 14. MATH METHODS
# ============================================================

def math_methods() -> None:
    section("14 🧮 Decimal Math Methods")

    with localcontext() as ctx:
        ctx.prec = 20

        show(
            "sqrt(2)",
            Decimal("2").sqrt(),
        )
        show(
            "exp(1)",
            Decimal("1").exp(),
        )
        show(
            "ln(10)",
            Decimal("10").ln(),
        )
        show(
            "2 ** 10",
            Decimal("2") ** 10,
        )


# ============================================================
# 15. REMAINDER + FMA
# ============================================================

def remainder_and_fma() -> None:
    section("15 ⚡ remainder / fma")

    a = Decimal("10.5")
    b = Decimal("3")

    show("10.5 % 3", a % b)
    show(
        "remainder_near",
        a.remainder_near(b),
    )

    x = Decimal("1.2345")
    y = Decimal("6.789")
    z = Decimal("0.111")

    with localcontext() as ctx:
        ctx.prec = 10
        show("x*y+z", (x * y) + z)
        show("x.fma(y,z)", x.fma(y, z))


# ============================================================
# 16. DECIMAL TUPLE
# ============================================================

def tuple_demo() -> None:
    section("16 🧩 as_tuple()")

    value = Decimal("-123.4500")
    info = value.as_tuple()

    show("value", value)
    show("sign", info.sign)
    show("digits", info.digits)
    show("exponent", info.exponent)

    rebuilt = Decimal(
        (
            info.sign,
            info.digits,
            info.exponent,
        )
    )

    show("rebuilt", rebuilt)


# ============================================================
# 17. FLAGS
# ============================================================

def flags_demo() -> None:
    section("17 🚩 Context Flags")

    with localcontext() as ctx:
        ctx.clear_flags()

        result = Decimal(1) / Decimal(3)

        show("result", result)
        show("Inexact flag", ctx.flags[Inexact])
        show("Rounded flag", ctx.flags[Rounded])


# ============================================================
# 18. TRAPS
# ============================================================

def traps_demo() -> None:
    section("18 🧨 Context Traps")

    with localcontext() as ctx:
        ctx.traps[DivisionByZero] = True

        attempt(
            "1 / 0 with trap",
            lambda: Decimal(1) / Decimal(0),
        )

    with localcontext() as ctx:
        ctx.traps[DivisionByZero] = False

        show(
            "1 / 0 without trap",
            Decimal(1) / Decimal(0),
        )


# ============================================================
# 19. FLOAT OPERATION TRAP
# ============================================================

def float_trap_demo() -> None:
    section("19 🛡️ FloatOperation Trap")

    with localcontext() as ctx:
        ctx.traps[FloatOperation] = True

        attempt(
            "Decimal('1') == 1.0",
            lambda: Decimal("1") == 1.0,
        )


# ============================================================
# 20. INEXACT TRAP
# ============================================================

def inexact_trap_demo() -> None:
    section("20 🎯 Inexact Trap")

    with localcontext() as ctx:
        ctx.prec = 8
        ctx.traps[Inexact] = True

        attempt(
            "1 / 3",
            lambda: Decimal(1) / Decimal(3),
        )


# ============================================================
# 21. CUSTOM CONTEXT
# ============================================================

def custom_context() -> None:
    section("21 ⚙️ Custom Context")

    ctx = Context(
        prec=10,
        rounding=ROUND_HALF_UP,
    )

    with localcontext(ctx):
        show(
            "1 / 7",
            Decimal(1) / Decimal(7),
        )
        show(
            "2.345 → 2 decimals",
            Decimal("2.345").quantize(
                Decimal("0.01")
            ),
        )


# ============================================================
# 22. MONEY UTILITY
# ============================================================

def money(value: Decimal) -> Decimal:
    return value.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )


def money_utility_demo() -> None:
    section("22 💰 Money Utility")

    for value in [
        Decimal("10"),
        Decimal("10.1"),
        Decimal("10.125"),
        Decimal("999.999"),
    ]:
        print(f"{value:<10} → {money(value)}")


# ============================================================
# 23. TAX
# ============================================================

def tax_demo() -> None:
    section("23 🧾 Tax")

    subtotal = Decimal("1250.00")
    tax_rate = Decimal("18")

    tax = money(
        subtotal * tax_rate / Decimal("100")
    )

    total = money(subtotal + tax)

    show("subtotal", subtotal)
    show("tax", tax)
    show("total", total)


# ============================================================
# 24. DISCOUNT
# ============================================================

def discount_demo() -> None:
    section("24 🏷️ Discount")

    price = Decimal("999.99")
    rate = Decimal("15")

    discount = money(
        price * rate / Decimal("100")
    )

    final_price = money(
        price - discount
    )

    show("price", price)
    show("discount", discount)
    show("final price", final_price)


# ============================================================
# 25. SHOPPING CART
# ============================================================

def cart_demo() -> None:
    section("25 🛒 Shopping Cart")

    items = [
        ("Keyboard", Decimal("2499.99"), 2),
        ("Mouse", Decimal("999.50"), 1),
        ("Cable", Decimal("199.25"), 3),
    ]

    subtotal = sum(
        price * quantity
        for _, price, quantity in items
    )

    tax = money(
        subtotal * Decimal("18") / Decimal("100")
    )

    total = money(subtotal + tax)

    for name, price, quantity in items:
        print(
            f"{name:<10} "
            f"price={price:<10} "
            f"qty={quantity}"
        )

    show("subtotal", subtotal)
    show("tax", tax)
    show("total", total)


# ============================================================
# 26. COMPOUND INTEREST
# ============================================================

def interest_demo() -> None:
    section("26 📈 Compound Interest")

    principal = Decimal("100000")
    rate = Decimal("0.08")
    years = 3

    with localcontext() as ctx:
        ctx.prec = 30

        amount = (
            principal
            * (Decimal("1") + rate) ** years
        )

    amount = money(amount)
    interest = amount - principal

    show("principal", principal)
    show("rate", rate)
    show("years", years)
    show("amount", amount)
    show("interest", interest)


# ============================================================
# 27. INSTALLMENT / EMI-STYLE FORMULA
# ============================================================

def installment_demo() -> None:
    section("27 🏦 Installment Formula")

    principal = Decimal("500000")
    annual_rate = Decimal("0.10")
    months = 60

    monthly_rate = (
        annual_rate / Decimal("12")
    )

    with localcontext() as ctx:
        ctx.prec = 40

        factor = (
            Decimal("1") + monthly_rate
        ) ** months

        payment = (
            principal
            * monthly_rate
            * factor
            / (factor - Decimal("1"))
        )

    show("monthly payment", money(payment))


# ============================================================
# 28. VALIDATION
# ============================================================

def validate_money(value: Decimal) -> None:
    if not value.is_finite():
        raise ValueError("amount must be finite")

    if value < 0:
        raise ValueError("amount cannot be negative")


def validation_demo() -> None:
    section("28 🛡️ Money Validation")

    for value in [
        Decimal("100.00"),
        Decimal("-1"),
        Decimal("NaN"),
        Decimal("Infinity"),
    ]:
        attempt(
            f"validate {value}",
            lambda value=value: validate_money(value),
        )


# ============================================================
# 29. DATACLASS MONEY
# ============================================================

@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency: str

    def __post_init__(self) -> None:
        validate_money(self.amount)

    def rounded(self) -> "Money":
        return Money(
            money(self.amount),
            self.currency,
        )

    def add(self, other: "Money") -> "Money":
        if self.currency != other.currency:
            raise ValueError(
                "currency mismatch"
            )

        return Money(
            self.amount + other.amount,
            self.currency,
        )


def money_dataclass_demo() -> None:
    section("29 🧩 Money Value Object")

    a = Money(
        Decimal("100.25"),
        "INR",
    )

    b = Money(
        Decimal("20.10"),
        "INR",
    )

    show("a", a)
    show("b", b)
    show("a + b", a.add(b))
    show(
        "rounded",
        Money(
            Decimal("100.999"),
            "INR",
        ).rounded(),
    )


# ============================================================
# 30. SERIALIZATION
# ============================================================

def serialization_demo() -> None:
    section("30 📦 JSON Serialization")

    payload = {
        "price": Decimal("199.99"),
        "tax": Decimal("36.00"),
    }

    attempt(
        "json.dumps(Decimal)",
        lambda: json.dumps(payload),
    )

    safe_payload = {
        key: str(value)
        for key, value in payload.items()
    }

    show(
        "string-safe JSON",
        json.dumps(safe_payload),
    )


# ============================================================
# 31. CONVERSIONS
# ============================================================

def conversion_demo() -> None:
    section("31 🔄 Conversions")

    value = Decimal("123.45")

    show("Decimal", value)
    show("int", int(value))
    show("float", float(value))
    show("str", str(value))

    print(
        "\n⚠️ float conversion moves back into binary floating-point semantics."
    )


# ============================================================
# 32. NEGATIVE ZERO
# ============================================================

def signed_zero_demo() -> None:
    section("32 0️⃣ Signed Zero")

    positive = Decimal("0")
    negative = Decimal("-0")

    show("positive", positive)
    show("negative", negative)
    show("equal", positive == negative)
    show(
        "positive.copy_sign(negative)",
        positive.copy_sign(negative),
    )


# ============================================================
# 33. NORMALIZE + SCALE
# ============================================================

def scale_demo() -> None:
    section("33 📏 Scale / Exponent")

    for value in [
        Decimal("10"),
        Decimal("10.0"),
        Decimal("10.00"),
        Decimal("0.00100"),
    ]:
        info = value.as_tuple()

        show(
            f"{value} exponent",
            info.exponent,
        )
        show(
            f"{value} normalize",
            value.normalize(),
        )


# ============================================================
# 34. BASIC CONTEXT
# ============================================================

def basic_context_demo() -> None:
    section("34 🧪 BasicContext")

    ctx = BasicContext.copy()

    show("precision", ctx.prec)
    show("rounding", ctx.rounding)
    show(
        "DivisionByZero trap",
        ctx.traps[DivisionByZero],
    )
    show(
        "InvalidOperation trap",
        ctx.traps[InvalidOperation],
    )


# ============================================================
# 35. CONTEXT RESTORE
# ============================================================

def context_restore_demo() -> None:
    section("35 ♻️ Context Restore")

    previous = getcontext().copy()

    try:
        ctx = Context(
            prec=5,
            rounding=ROUND_HALF_UP,
        )

        setcontext(ctx)

        show(
            "temporary result",
            Decimal(1) / Decimal(7),
        )

    finally:
        setcontext(previous)

    show(
        "restored precision",
        getcontext().prec,
    )


# ============================================================
# 36. DECIMAL EXCEPTION HIERARCHY
# ============================================================

def exception_demo() -> None:
    section("36 🚨 Decimal Exception Types")

    classes = [
        DecimalException,
        DivisionByZero,
        InvalidOperation,
        Inexact,
        Rounded,
        Subnormal,
        Underflow,
        Overflow,
    ]

    for cls in classes:
        print(
            cls.__name__,
            "→",
            " → ".join(
                c.__name__
                for c in cls.__mro__[:4]
            ),
        )


# ============================================================
# 37. PRODUCTION PIPELINE
# ============================================================

def production_pipeline_demo() -> None:
    section("37 🏭 Production Money Pipeline")

    unit_price = Decimal("1499.995")
    quantity = 3
    discount_rate = Decimal("10")
    tax_rate = Decimal("18")

    subtotal = unit_price * quantity

    discount = (
        subtotal
        * discount_rate
        / Decimal("100")
    )

    taxable = subtotal - discount

    tax = (
        taxable
        * tax_rate
        / Decimal("100")
    )

    total = taxable + tax

    print("raw subtotal:", subtotal)
    print("raw discount:", discount)
    print("raw taxable:", taxable)
    print("raw tax:", tax)
    print("final total:", money(total))

    print(
        "\n🧠 Production systems should define an explicit "
        "rounding policy and where rounding happens."
    )


# ============================================================
# 38. DECIMAL VS INTEGER MINOR UNITS
# ============================================================

def decimal_vs_integer_demo() -> None:
    section("38 💰 Decimal vs Integer Minor Units")

    decimal_price = Decimal("19.99")
    decimal_total = decimal_price * 3

    cents = 1999
    integer_total_cents = cents * 3

    show("Decimal total", decimal_total)
    show("Integer cents total", integer_total_cents)

    print(
        """
Decimal:
    useful for decimal arithmetic, rates, accounting-style calculations.

Integer minor units:
    useful when the currency has a fixed smallest unit and domain rules
    fit integer arithmetic cleanly.
"""
    )


# ============================================================
# 39. PERFORMANCE NOTE
# ============================================================

def performance_note_demo() -> None:
    section("39 ⚡ Performance Note")

    print(
        """
Decimal prioritizes decimal arithmetic semantics and configurable
precision/rounding. It is commonly slower than binary float.

Choose Decimal when decimal correctness matters more than raw speed.
Measure real workloads rather than guessing.
"""
    )


# ============================================================
# 40. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("40 🎯 Output Prediction")

    print(
        """
Q1:
Decimal("0.1") + Decimal("0.2")
→ Decimal("0.3")

Q2:
Decimal("10.125").quantize(
    Decimal("0.01"),
    rounding=ROUND_HALF_UP
)
→ Decimal("10.13")

Q3:
Decimal("10") == Decimal("10.00")
→ True

Q4:
Decimal("NaN") == Decimal("NaN")
→ False

Q5:
Decimal(0.1) == Decimal("0.1")
→ False in the normal exact-value sense

Q6:
del x
→ removes the binding; it is not a universal "free this object now" command

Q7:
localcontext()
→ temporary context; previous context is restored afterward
"""
    )


# ============================================================
# 41. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("41 🚨 Common Mistakes")

    print(
        """
❌ Decimal(0.1) when exact human decimal 0.1 is intended
✅ Decimal("0.1")

❌ Mixing Decimal and float casually
✅ Keep arithmetic in one numeric domain

❌ Assuming Decimal has unlimited precision
✅ Context precision still applies

❌ Forgetting a business rounding policy
✅ Define and apply quantize() intentionally

❌ Treating quantize() as display-only formatting
✅ It changes exponent/rounding semantics

❌ Using NaN/Infinity without validation in money domains
✅ Check is_finite()

❌ Changing global context everywhere
✅ Prefer localcontext() for scoped behavior

❌ Assuming Decimal is automatically faster
✅ Benchmark

❌ Treating JSON as able to serialize Decimal automatically
✅ Convert explicitly or use a serializer designed for Decimal
"""
    )


# ============================================================
# 42. MASTER SUMMARY
# ============================================================

def mastery_summary() -> None:
    section("42 🏆 decimal Master Mental Model")

    print(
        """
Decimal
  │
  ├── 📝 Construction
  │      ├── Decimal("0.1")  ✅
  │      ├── Decimal(10)     ✅
  │      └── Decimal(0.1)    ⚠️ captures binary float
  │
  ├── ⚙️ Context
  │      ├── precision
  │      ├── rounding
  │      ├── traps
  │      └── flags
  │
  ├── 📏 Quantization
  │      └── quantize()
  │
  ├── 🧮 Math
  │      ├── + - * /
  │      ├── %
  │      ├── **
  │      ├── sqrt()
  │      ├── exp()
  │      ├── ln()
  │      └── fma()
  │
  ├── ♾️ Special Values
  │      ├── NaN
  │      ├── sNaN
  │      ├── Infinity
  │      └── signed zero
  │
  └── 🏭 Production
         ├── money
         ├── tax
         ├── discount
         ├── interest
         ├── validation
         └── serialization
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    basic_decimal()
    exact_string_input()
    float_pitfall()
    decimal_from_float()
    integer_input()
    context_precision()
    local_context()
    rounding_demo()
    quantize_demo()
    money_rounding()
    comparison_demo()
    special_values()
    decimal_helpers()
    math_methods()
    remainder_and_fma()
    tuple_demo()
    flags_demo()
    traps_demo()
    float_trap_demo()
    inexact_trap_demo()
    custom_context()
    money_utility_demo()
    tax_demo()
    discount_demo()
    cart_demo()
    interest_demo()
    installment_demo()
    validation_demo()
    money_dataclass_demo()
    serialization_demo()
    conversion_demo()
    signed_zero_demo()
    scale_demo()
    basic_context_demo()
    context_restore_demo()
    exception_demo()
    production_pipeline_demo()
    decimal_vs_integer_demo()
    performance_note_demo()
    prediction_demo()
    common_mistakes_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
