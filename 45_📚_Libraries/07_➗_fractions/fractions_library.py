"""
🐍 Python fractions Library — Complete One-File Master Lab

Run:
    python fractions_library.py

Covers:
- Fraction basics
- numerator / denominator
- exact rational arithmetic
- Fraction from integers
- Fraction from strings
- Fraction from floats
- Decimal -> Fraction
- arithmetic operators
- comparisons
- mixed numeric types
- floor / ceil / trunc
- gcd-style normalization
- limit_denominator()
- reciprocal
- sign handling
- zero / finite / integer checks
- as_integer_ratio()
- percentages / ratios / probabilities
- recipe scaling
- unit conversion
- rational rate calculations
- continued-fraction intuition
- output prediction
- common mistakes
- production-style examples
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
from typing import Iterable


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def show(label: str, value: object) -> None:
    print(f"{label:<38} → {value!r}")


def attempt(label: str, fn) -> None:
    try:
        show(label, fn())
    except Exception as exc:
        print(
            f"{label:<38} → "
            f"{type(exc).__name__}: {exc}"
        )


# ============================================================
# 01. BASIC FRACTION
# ============================================================

def basic_fraction_demo() -> None:
    section("01 🧩 Basic Fraction")

    value = Fraction(1, 2)

    show("value", value)
    show("type", type(value).__name__)
    show("numerator", value.numerator)
    show("denominator", value.denominator)


# ============================================================
# 02. AUTOMATIC REDUCTION
# ============================================================

def reduction_demo() -> None:
    section("02 ✂️ Automatic Reduction")

    values = [
        Fraction(2, 4),
        Fraction(10, 20),
        Fraction(12, 18),
        Fraction(-6, -8),
    ]

    for value in values:
        print(
            f"created → {value}"
        )

    print(
        "\n🧠 Fraction automatically stores values in normalized "
        "lowest-term form."
    )


# ============================================================
# 03. SIGN NORMALIZATION
# ============================================================

def sign_demo() -> None:
    section("03 ➕➖ Sign Normalization")

    values = [
        Fraction(1, -2),
        Fraction(-1, 2),
        Fraction(-1, -2),
    ]

    for value in values:
        print(
            f"Fraction normalized → {value}"
        )


# ============================================================
# 04. ZERO
# ============================================================

def zero_demo() -> None:
    section("04 0️⃣ Zero")

    zero = Fraction(0, 10)

    show("zero", zero)
    show("numerator", zero.numerator)
    show("denominator", zero.denominator)
    show("is zero", zero == 0)


# ============================================================
# 05. INTEGER FRACTION
# ============================================================

def integer_fraction_demo() -> None:
    section("05 🔢 Integer as Fraction")

    values = [
        Fraction(5),
        Fraction(-10),
        Fraction(0),
    ]

    for value in values:
        show(str(value), value)


# ============================================================
# 06. STRING CONSTRUCTION
# ============================================================

def string_construction_demo() -> None:
    section("06 📝 String Construction")

    values = [
        Fraction("1/2"),
        Fraction("3/4"),
        Fraction("-5/6"),
        Fraction("10"),
        Fraction("1.25"),
    ]

    for value in values:
        show("constructed", value)


# ============================================================
# 07. DECIMAL CONSTRUCTION
# ============================================================

def decimal_construction_demo() -> None:
    section("07 💳 Decimal → Fraction")

    values = [
        Decimal("0.5"),
        Decimal("1.25"),
        Decimal("10.125"),
    ]

    for value in values:
        fraction = Fraction(value)

        print(
            f"{value} → {fraction}"
        )


# ============================================================
# 08. FLOAT CONSTRUCTION
# ============================================================

def float_construction_demo() -> None:
    section("08 ⚠️ Float → Fraction")

    values = [
        0.5,
        0.25,
        0.1,
    ]

    for value in values:
        fraction = Fraction(value)

        print(
            f"{value!r} → {fraction}"
        )

    print(
        "\n🧠 Fraction(float) represents the exact binary floating-point "
        "value, not necessarily the human-intended decimal fraction."
    )


# ============================================================
# 09. FROM_FLOAT VIA as_integer_ratio
# ============================================================

def as_integer_ratio_demo() -> None:
    section("09 🔎 float.as_integer_ratio()")

    values = [
        0.5,
        0.25,
        0.1,
    ]

    for value in values:
        ratio = value.as_integer_ratio()

        print(
            f"{value!r} → {ratio}"
        )


# ============================================================
# 10. EXACT RATIONAL ADDITION
# ============================================================

def addition_demo() -> None:
    section("10 ➕ Exact Rational Addition")

    a = Fraction(1, 3)
    b = Fraction(1, 6)

    result = a + b

    show("a", a)
    show("b", b)
    show("a + b", result)


# ============================================================
# 11. SUBTRACTION
# ============================================================

def subtraction_demo() -> None:
    section("11 ➖ Subtraction")

    a = Fraction(5, 6)
    b = Fraction(1, 3)

    show("a - b", a - b)


# ============================================================
# 12. MULTIPLICATION
# ============================================================

def multiplication_demo() -> None:
    section("12 ✖️ Multiplication")

    a = Fraction(2, 3)
    b = Fraction(9, 4)

    show("a", a)
    show("b", b)
    show("a * b", a * b)


# ============================================================
# 13. DIVISION
# ============================================================

def division_demo() -> None:
    section("13 ➗ Division")

    a = Fraction(2, 3)
    b = Fraction(5, 7)

    show("a / b", a / b)


# ============================================================
# 14. POWER
# ============================================================

def power_demo() -> None:
    section("14 🔢 Power")

    value = Fraction(2, 3)

    show("value", value)
    show("value ** 2", value ** 2)
    show("value ** 3", value ** 3)
    show("value ** -1", value ** -1)


# ============================================================
# 15. COMPARISON
# ============================================================

def comparison_demo() -> None:
    section("15 ⚖️ Comparison")

    a = Fraction(1, 2)
    b = Fraction(2, 4)
    c = Fraction(3, 4)

    print("a == b:", a == b)
    print("a < c:", a < c)
    print("c > a:", c > a)
    print("a <= b:", a <= b)


# ============================================================
# 16. MIXED INTEGER ARITHMETIC
# ============================================================

def mixed_integer_demo() -> None:
    section("16 🔀 Fraction + Integer")

    value = Fraction(3, 4)

    show("value + 2", value + 2)
    show("value - 1", value - 1)
    show("value * 5", value * 5)
    show("value / 2", value / 2)


# ============================================================
# 17. MIXED FLOAT NOTE
# ============================================================

def mixed_float_demo() -> None:
    section("17 ⚠️ Fraction + Float")

    value = Fraction(1, 2)

    attempt(
        "Fraction + 0.1",
        lambda: value + 0.1,
    )

    print(
        "\n🧠 Mixing exact rational arithmetic with binary float can "
        "change the numeric domain/precision semantics."
    )


# ============================================================
# 18. ABSOLUTE VALUE
# ============================================================

def abs_demo() -> None:
    section("18 ➕ abs()")

    value = Fraction(-7, 3)

    show("value", value)
    show("abs(value)", abs(value))


# ============================================================
# 19. FLOOR / CEIL / TRUNC
# ============================================================

def rounding_demo() -> None:
    section("19 🔢 floor / ceil / trunc")

    values = [
        Fraction(7, 3),
        Fraction(-7, 3),
    ]

    for value in values:
        print(
            f"{value:>6} | "
            f"floor={math.floor(value):>3} | "
            f"ceil={math.ceil(value):>3} | "
            f"trunc={math.trunc(value):>3}"
        )


# ============================================================
# 20. FLOAT CONVERSION
# ============================================================

def float_conversion_demo() -> None:
    section("20 🔄 Fraction → Float")

    value = Fraction(1, 3)

    show("fraction", value)
    show("float", float(value))

    print(
        "\n⚠️ Converting to float loses the exact rational representation."
    )


# ============================================================
# 21. DECIMAL CONVERSION
# ============================================================

def decimal_conversion_demo() -> None:
    section("21 💳 Fraction → Decimal")

    value = Fraction(1, 8)

    decimal_value = Decimal(
        value.numerator
    ) / Decimal(
        value.denominator
    )

    show("fraction", value)
    show("decimal", decimal_value)


# ============================================================
# 22. NUMERATOR / DENOMINATOR
# ============================================================

def parts_demo() -> None:
    section("22 🧩 Numerator / Denominator")

    value = Fraction(84, 126)

    show("fraction", value)
    show("numerator", value.numerator)
    show("denominator", value.denominator)


# ============================================================
# 23. RECIPROCAL
# ============================================================

def reciprocal_demo() -> None:
    section("23 🔁 Reciprocal")

    value = Fraction(3, 7)

    reciprocal = Fraction(
        value.denominator,
        value.numerator,
    )

    show("value", value)
    show("reciprocal", reciprocal)
    show("value * reciprocal", value * reciprocal)


# ============================================================
# 24. LIMIT DENOMINATOR
# ============================================================

def limit_denominator_demo() -> None:
    section("24 🎯 limit_denominator()")

    value = Fraction(355, 113)

    approximations = [
        10,
        20,
        50,
        100,
        1000,
    ]

    show("exact value", value)

    for limit in approximations:
        approximation = value.limit_denominator(
            limit
        )

        print(
            f"max_denominator={limit:<4} "
            f"→ {approximation}"
        )


# ============================================================
# 25. PI APPROXIMATION
# ============================================================

def pi_demo() -> None:
    section("25 🥧 π Approximation")

    pi_fraction = Fraction(math.pi).limit_denominator(
        100
    )

    show("approximation", pi_fraction)
    show("float value", float(pi_fraction))
    show("math.pi", math.pi)


# ============================================================
# 26. E APPROXIMATION
# ============================================================

def e_demo() -> None:
    section("26 📈 e Approximation")

    e_fraction = Fraction(math.e).limit_denominator(
        100
    )

    show("approximation", e_fraction)
    show("float value", float(e_fraction))
    show("math.e", math.e)


# ============================================================
# 27. PERCENTAGE
# ============================================================

def percentage_demo() -> None:
    section("27 📊 Percentage as Fraction")

    percent = Fraction(15, 100)

    amount = Fraction(2000)

    discount = amount * percent

    show("15%", percent)
    show("amount", amount)
    show("discount", discount)
    show("discount float", float(discount))


# ============================================================
# 28. PROBABILITY
# ============================================================

def probability_demo() -> None:
    section("28 🎲 Probability")

    favorable = 3
    total = 8

    probability = Fraction(
        favorable,
        total,
    )

    show("favorable", favorable)
    show("total", total)
    show("probability", probability)
    show("probability %", float(probability * 100))


# ============================================================
# 29. RATIO
# ============================================================

def ratio_demo() -> None:
    section("29 ⚖️ Ratio")

    red = 12
    blue = 18

    ratio = Fraction(red, blue)

    show("raw ratio", f"{red}:{blue}")
    show("normalized ratio", ratio)


# ============================================================
# 30. RECIPE SCALING
# ============================================================

def recipe_demo() -> None:
    section("30 🍰 Recipe Scaling")

    # Original recipe serves 4:
    flour = Fraction(3, 2)     # 1.5 cups
    sugar = Fraction(3, 4)     # 0.75 cups
    milk = Fraction(1, 2)      # 0.5 cups

    original_servings = 4
    target_servings = 10

    scale = Fraction(
        target_servings,
        original_servings,
    )

    new_flour = flour * scale
    new_sugar = sugar * scale
    new_milk = milk * scale

    show("scale factor", scale)
    show("flour", new_flour)
    show("sugar", new_sugar)
    show("milk", new_milk)


# ============================================================
# 31. TIME CONVERSION
# ============================================================

def time_conversion_demo() -> None:
    section("31 ⏱️ Unit Conversion")

    # 90 minutes in hours.
    hours = Fraction(90, 60)

    # 5/6 hour into minutes.
    minutes = Fraction(5, 6) * 60

    show("90 minutes in hours", hours)
    show("5/6 hour in minutes", minutes)


# ============================================================
# 32. RATE CALCULATION
# ============================================================

def rate_demo() -> None:
    section("32 🚗 Rate Calculation")

    distance_km = Fraction(120)
    time_hours = Fraction(3, 2)

    speed = distance_km / time_hours

    show("distance", distance_km)
    show("time", time_hours)
    show("speed km/h", speed)


# ============================================================
# 33. WORK / PROPORTION
# ============================================================

def proportion_demo() -> None:
    section("33 🏗️ Proportion")

    # If 3 workers finish 1/2 of a task in one day,
    # the worker-day model can be represented exactly.
    completed = Fraction(1, 2)
    workers = 3

    work_per_worker_day = (
        completed / workers
    )

    show("completed work", completed)
    show("workers", workers)
    show(
        "work per worker-day",
        work_per_worker_day,
    )


# ============================================================
# 34. RECURRING FRACTION
# ============================================================

def recurring_fraction_demo() -> None:
    section("34 🔄 Recurring Decimal")

    one_third = Fraction(1, 3)

    show("1/3", one_third)
    show("float(1/3)", float(one_third))

    print(
        "Exact internal representation remains 1/3."
    )


# ============================================================
# 35. FINITE DECIMAL AS FRACTION
# ============================================================

def finite_decimal_demo() -> None:
    section("35 🔢 Finite Decimal → Exact Fraction")

    values = [
        "0.5",
        "1.25",
        "2.75",
        "10.125",
    ]

    for text in values:
        value = Fraction(text)
        print(
            f"{text:<8} → {value}"
        )


# ============================================================
# 36. REPEATED DECIMAL SUM
# ============================================================

def exact_sum_demo() -> None:
    section("36 ➕ Exact Repeated Sum")

    value = Fraction(1, 10)

    total = sum(
        (value for _ in range(10)),
        Fraction(0),
    )

    show("1/10 × 10", total)
    show("equals 1", total == 1)


# ============================================================
# 37. FLOAT SUM VS FRACTION SUM
# ============================================================

def float_sum_comparison_demo() -> None:
    section("37 ⚖️ Float Sum vs Fraction Sum")

    float_total = sum(
        0.1
        for _ in range(10)
    )

    fraction_total = sum(
        (
            Fraction(1, 10)
            for _ in range(10)
        ),
        Fraction(0),
    )

    show("float total", float_total)
    show("fraction total", fraction_total)

    print(
        "float == 1:",
        float_total == 1,
    )

    print(
        "fraction == 1:",
        fraction_total == 1,
    )


# ============================================================
# 38. EXACT DISCOUNT PIPELINE
# ============================================================

def discount_pipeline_demo() -> None:
    section("38 🛒 Exact Discount Pipeline")

    price = Fraction(9999, 100)
    discount_rate = Fraction(15, 100)
    tax_rate = Fraction(18, 100)

    discount = price * discount_rate
    taxable = price - discount
    tax = taxable * tax_rate
    final = taxable + tax

    show("price", price)
    show("discount", discount)
    show("taxable", taxable)
    show("tax", tax)
    show("final", final)

    print(
        "\nMoney display can be rounded/formatted at the final business boundary."
    )


# ============================================================
# 39. SIMPLE INTEREST
# ============================================================

def simple_interest_demo() -> None:
    section("39 💰 Simple Interest")

    principal = Fraction(100000)
    annual_rate = Fraction(8, 100)
    years = Fraction(3)

    interest = (
        principal
        * annual_rate
        * years
    )

    amount = principal + interest

    show("principal", principal)
    show("interest", interest)
    show("amount", amount)


# ============================================================
# 40. FRACTION COMPARISON WITH DECIMAL
# ============================================================

def fraction_decimal_comparison_demo() -> None:
    section("40 ⚖️ Fraction vs Decimal")

    fraction = Fraction(1, 10)
    decimal = Decimal("0.1")

    show("fraction", fraction)
    show("decimal", decimal)
    show(
        "float(fraction)",
        float(fraction),
    )

    print(
        "Fraction numerator:", fraction.numerator
    )
    print(
        "Fraction denominator:",
        fraction.denominator,
    )


# ============================================================
# 41. HUGE INTEGERS
# ============================================================

def huge_integer_demo() -> None:
    section("41 🧠 Exact Huge Integer Ratio")

    numerator = 10**30 + 123
    denominator = 7

    value = Fraction(
        numerator,
        denominator,
    )

    show("numerator digits", len(str(value.numerator)))
    show("denominator", value.denominator)
    show("fraction", value)


# ============================================================
# 42. NEGATIVE POWER
# ============================================================

def negative_power_demo() -> None:
    section("42 🔁 Negative Power")

    value = Fraction(3, 5)

    show("value", value)
    show("value ** -1", value ** -1)
    show("value ** -2", value ** -2)


# ============================================================
# 43. ZERO DIVISION
# ============================================================

def zero_division_demo() -> None:
    section("43 🚨 Zero Division")

    attempt(
        "Fraction(1, 0)",
        lambda: Fraction(1, 0),
    )

    attempt(
        "Fraction(1,2) / 0",
        lambda: Fraction(1, 2) / 0,
    )


# ============================================================
# 44. ZERO DENOMINATOR STRING
# ============================================================

def invalid_string_demo() -> None:
    section("44 🚨 Invalid Fraction Strings")

    attempt(
        "Fraction('1/0')",
        lambda: Fraction("1/0"),
    )

    attempt(
        "Fraction('not-a-fraction')",
        lambda: Fraction("not-a-fraction"),
    )


# ============================================================
# 45. HASHABILITY
# ============================================================

def hashability_demo() -> None:
    section("45 🔑 Hashability")

    a = Fraction(1, 2)
    b = Fraction(2, 4)

    values = {
        a,
        b,
    }

    show("set", values)
    show("set size", len(values))
    show("hash(a)", hash(a))
    show("hash(b)", hash(b))


# ============================================================
# 46. DICTIONARY KEYS
# ============================================================

def dictionary_key_demo() -> None:
    section("46 🗂️ Fraction as Dictionary Key")

    data = {
        Fraction(1, 2): "half",
        Fraction(3, 4): "three quarters",
    }

    for key, value in data.items():
        print(
            f"{key} → {value}"
        )


# ============================================================
# 47. SORTING
# ============================================================

def sorting_demo() -> None:
    section("47 🔢 Sorting Fractions")

    values = [
        Fraction(3, 4),
        Fraction(1, 2),
        Fraction(5, 6),
        Fraction(1, 3),
    ]

    sorted_values = sorted(values)

    show("original", values)
    show("sorted", sorted_values)


# ============================================================
# 48. SUM HELPER
# ============================================================

def sum_fractions(
    values: Iterable[Fraction],
) -> Fraction:
    return sum(
        values,
        Fraction(0),
    )


def sum_helper_demo() -> None:
    section("48 🧰 Fraction Sum Helper")

    values = [
        Fraction(1, 2),
        Fraction(1, 3),
        Fraction(1, 6),
    ]

    result = sum_fractions(values)

    show("values", values)
    show("sum", result)


# ============================================================
# 49. PRODUCT OF FRACTIONS
# ============================================================

def product_demo() -> None:
    section("49 ✖️ Product of Fractions")

    values = [
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(3, 4),
    ]

    result = Fraction(1)

    for value in values:
        result *= value

    show("values", values)
    show("product", result)


# ============================================================
# 50. LCM/GCD RELATION
# ============================================================

def gcd_demo() -> None:
    section("50 🔬 gcd() + Fraction Normalization")

    numerator = 84
    denominator = 126

    divisor = math.gcd(
        numerator,
        denominator,
    )

    value = Fraction(
        numerator,
        denominator,
    )

    show("gcd(84,126)", divisor)
    show("Fraction(84,126)", value)


# ============================================================
# 51. MANUAL NORMALIZATION
# ============================================================

def manual_normalization_demo() -> None:
    section("51 🧠 Manual Normalization")

    numerator = 150
    denominator = 210

    divisor = math.gcd(
        numerator,
        denominator,
    )

    normalized = (
        numerator // divisor,
        denominator // divisor,
    )

    show("gcd", divisor)
    show("normalized pair", normalized)
    show(
        "Fraction result",
        Fraction(numerator, denominator),
    )


# ============================================================
# 52. CONTINUED-FRACTION INTUITION
# ============================================================

def continued_fraction_demo() -> None:
    section("52 🌀 Rational Approximation Intuition")

    value = 0.3333333333333333

    for limit in [3, 10, 100, 1000]:
        approximation = Fraction(
            value
        ).limit_denominator(limit)

        print(
            f"max={limit:<4} "
            f"→ {approximation}"
        )

    print(
        "\n🧠 limit_denominator() is useful when you want a simple "
        "rational approximation to a real value."
    )


# ============================================================
# 53. FRAME RATE / TIME FRACTION
# ============================================================

def frame_rate_demo() -> None:
    section("53 🎬 Frame Rate")

    fps = Fraction(24, 1)
    frame_duration = Fraction(
        1,
        24,
    )

    show("FPS", fps)
    show("seconds per frame", frame_duration)
    show(
        "frames in 5 seconds",
        fps * 5,
    )


# ============================================================
# 54. AUDIO / SAMPLE RATE
# ============================================================

def sample_rate_demo() -> None:
    section("54 🔊 Sample Rate")

    sample_rate = 48000
    duration = Fraction(3, 2)

    samples = (
        sample_rate
        * duration
    )

    show("sample rate", sample_rate)
    show("duration", duration)
    show("sample count", samples)


# ============================================================
# 55. NETWORK BANDWIDTH RATIO
# ============================================================

def bandwidth_demo() -> None:
    section("55 🌐 Bandwidth Ratio")

    downloaded_gb = Fraction(750, 100)
    total_gb = Fraction(1000, 100)

    progress = (
        downloaded_gb
        / total_gb
    )

    show("downloaded", downloaded_gb)
    show("total", total_gb)
    show("progress", progress)
    show("progress %", float(progress * 100))


# ============================================================
# 56. PRODUCTION RATIO MODEL
# ============================================================

@dataclass
class Ratio:
    left: int
    right: int

    def as_fraction(self) -> Fraction:
        return Fraction(
            self.left,
            self.right,
        )

    def normalized(self) -> "Ratio":
        value = self.as_fraction()

        return Ratio(
            value.numerator,
            value.denominator,
        )


# ============================================================
# 57. DATACLASS DEMO
# ============================================================

def dataclass_ratio_demo() -> None:
    section("57 🧩 Fraction + Dataclass")

    ratio = Ratio(84, 126)

    show("raw", ratio)
    show("fraction", ratio.as_fraction())
    show("normalized", ratio.normalized())


# ============================================================
# 58. EXACT PROBABILITY PIPELINE
# ============================================================

def probability_pipeline_demo() -> None:
    section("58 🎲 Probability Pipeline")

    total_outcomes = 36
    desired = Fraction(6, 36)

    show("raw", desired)
    show("normalized", Fraction(6, 36))
    show("percentage", desired * 100)
    show("decimal", float(desired))


# ============================================================
# 59. FINANCIAL ALLOCATION
# ============================================================

def allocation_demo() -> None:
    section("59 💼 Exact Allocation")

    budget = Fraction(100000)

    engineering = Fraction(1, 2)
    marketing = Fraction(3, 10)
    operations = Fraction(1, 5)

    allocated = (
        engineering
        + marketing
        + operations
    )

    print(
        "allocated fraction:",
        allocated,
    )

    print(
        "remaining:",
        1 - allocated,
    )

    show(
        "engineering budget",
        budget * engineering,
    )
    show(
        "marketing budget",
        budget * marketing,
    )
    show(
        "operations budget",
        budget * operations,
    )


# ============================================================
# 60. FRACTION SERIALIZATION
# ============================================================

def serialization_demo() -> None:
    section("60 📦 Serialization")

    value = Fraction(7, 12)

    payload = {
        "numerator": value.numerator,
        "denominator": value.denominator,
    }

    show("fraction", value)
    show("payload", payload)

    restored = Fraction(
        payload["numerator"],
        payload["denominator"],
    )

    show("restored", restored)


# ============================================================
# 61. JSON-FRIENDLY STRING
# ============================================================

def json_style_demo() -> None:
    section("61 📝 JSON-Friendly Representation")

    value = Fraction(7, 12)

    payload = {
        "ratio": str(value),
    }

    show("payload", payload)

    restored = Fraction(
        payload["ratio"]
    )

    show("restored", restored)


# ============================================================
# 62. IMMUTABILITY NOTE
# ============================================================

def immutability_demo() -> None:
    section("62 🔒 Fraction Immutability")

    value = Fraction(1, 2)

    print(
        """
Fraction values behave as immutable rational numbers.

Operations create new Fraction values:

    a = Fraction(1, 2)
    b = a + Fraction(1, 3)

`a` remains unchanged.
"""
    )

    a = value
    b = a + Fraction(1, 3)

    show("a", a)
    show("b", b)


# ============================================================
# 63. EXACT HALF
# ============================================================

def half_demo() -> None:
    section("63 🎯 Exact Half")

    half = Fraction(1, 2)

    print(
        "half == 0.5:",
        half == 0.5,
    )

    show("half", half)


# ============================================================
# 64. COMMON DENOMINATOR IDEA
# ============================================================

def common_denominator_demo() -> None:
    section("64 🧠 Common Denominator")

    a = Fraction(1, 3)
    b = Fraction(1, 4)

    result = a + b

    show("a", a)
    show("b", b)
    show("a+b", result)


# ============================================================
# 65. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("65 🎯 Output Prediction")

    print(
        """
Q1:
Fraction(2, 4)
→ Fraction(1, 2)

Q2:
Fraction(1, 3) + Fraction(1, 6)
→ Fraction(1, 2)

Q3:
Fraction("1.25")
→ Fraction(5, 4)

Q4:
Fraction(1, 10) * 10
→ 1

Q5:
Fraction(7, 3).numerator
→ 7

Q6:
Fraction(7, 3).denominator
→ 3

Q7:
Fraction(1, 2) == Fraction(2, 4)
→ True

Q8:
Fraction(1, 3) converted to float
→ approximate binary floating-point value

Q9:
Fraction(355, 113).limit_denominator(100)
→ a simpler rational approximation

Q10:
Fraction(1, 2) * Fraction(2)
→ Fraction(1)
"""
    )


# ============================================================
# 66. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("66 🚨 Common Mistakes")

    print(
        """
❌ Thinking Fraction(float) recovers the human decimal intent.
✅ Use Fraction("0.1") or Fraction(numerator, denominator).

❌ Converting Fraction to float and expecting exact rational behavior.
✅ Keep the value as Fraction while exact rational arithmetic matters.

❌ Assuming Fraction is the same as Decimal.
✅ Fraction represents exact rational numbers.
✅ Decimal represents decimal floating-point arithmetic with a context.

❌ Forgetting denominator zero is invalid.
✅ Fraction(1, 0) raises ZeroDivisionError.

❌ Expecting every real number to have a finite Fraction representation.
✅ Fraction represents rational numbers only.

❌ Using Fraction for every financial calculation automatically.
✅ Choose Fraction, Decimal, or integer minor units based on domain needs.
"""
    )


# ============================================================
# 67. FRACTION VS DECIMAL VS FLOAT
# ============================================================

def type_comparison_demo() -> None:
    section("67 ⚖️ Fraction vs Decimal vs Float")

    values = {
        "Fraction": Fraction(1, 3),
        "Decimal": Decimal("0.333333333333333333"),
        "float": 1 / 3,
    }

    for name, value in values.items():
        print(
            f"{name:<10} → {value}"
        )

    print(
        """
Fraction:
    exact rational number

Decimal:
    configurable decimal arithmetic

float:
    binary floating-point approximation
"""
    )


# ============================================================
# 68. MASTER SUMMARY
# ============================================================

def mastery_summary() -> None:
    section("68 🏆 fractions Master Mental Model")

    print(
        """
Fraction
   │
   ├── numerator
   ├── denominator
   │
   ├── Exact Rational Arithmetic
   │      ├── +
   │      ├── -
   │      ├── *
   │      ├── /
   │      └── **
   │
   ├── Construction
   │      ├── Fraction(n, d)
   │      ├── Fraction("a/b")
   │      ├── Fraction("decimal")
   │      ├── Fraction(Decimal(...))
   │      └── Fraction(float) ⚠️
   │
   ├── Utilities
   │      ├── limit_denominator()
   │      ├── numerator
   │      ├── denominator
   │      └── as_integer_ratio() on float
   │
   └── Production
          ├── ratios
          ├── probabilities
          ├── proportions
          ├── exact recipes
          ├── unit conversion
          └── rational calculations

Golden rule:
Fraction = exact rational arithmetic.
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    basic_fraction_demo()
    reduction_demo()
    sign_demo()
    zero_demo()
    integer_fraction_demo()
    string_construction_demo()
    decimal_construction_demo()
    float_construction_demo()
    as_integer_ratio_demo()
    addition_demo()
    subtraction_demo()
    multiplication_demo()
    division_demo()
    power_demo()
    comparison_demo()
    mixed_integer_demo()
    mixed_float_demo()
    abs_demo()
    rounding_demo()
    float_conversion_demo()
    decimal_conversion_demo()
    parts_demo()
    reciprocal_demo()
    limit_denominator_demo()
    pi_demo()
    e_demo()
    percentage_demo()
    probability_demo()
    ratio_demo()
    recipe_demo()
    time_conversion_demo()
    rate_demo()
    proportion_demo()
    recurring_fraction_demo()
    finite_decimal_demo()
    exact_sum_demo()
    float_sum_comparison_demo()
    discount_pipeline_demo()
    simple_interest_demo()
    fraction_decimal_comparison_demo()
    huge_integer_demo()
    negative_power_demo()
    zero_division_demo()
    invalid_string_demo()
    hashability_demo()
    dictionary_key_demo()
    sorting_demo()
    sum_helper_demo()
    product_demo()
    gcd_demo()
    manual_normalization_demo()
    continued_fraction_demo()
    frame_rate_demo()
    sample_rate_demo()
    bandwidth_demo()
    dataclass_ratio_demo()
    probability_pipeline_demo()
    allocation_demo()
    serialization_demo()
    json_style_demo()
    immutability_demo()
    half_demo()
    common_denominator_demo()
    prediction_demo()
    common_mistakes_demo()
    type_comparison_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
