# ============================================================
# 🐍 PYTHON MATH LIBRARY — COMPLETE ALL-IN-ONE
# ============================================================
#
# import math
#
# Sections:
# 1️⃣ Import
# 2️⃣ Constants
# 3️⃣ Basic Number Functions
# 4️⃣ Power & Root
# 5️⃣ Logarithms & Exponentials
# 6️⃣ Trigonometry
# 7️⃣ Angle Conversion
# 8️⃣ Rounding
# 9️⃣ Number Theory
# 🔟 Combinatorics
# 1️⃣1️⃣ Floating Point Helpers
# 1️⃣2️⃣ Special Functions
# 1️⃣3️⃣ GCD / LCM
# 1️⃣4️⃣ Factorial
# 1️⃣5️⃣ Distance / Hypotenuse
# 1️⃣6️⃣ Practical Examples
# 1️⃣7️⃣ Constants + Functions Cheat Sheet
#
# ============================================================


import math


# ============================================================
# 1️⃣ IMPORT
# ============================================================

print(math)


# ============================================================
# 2️⃣ MATHEMATICAL CONSTANTS
# ============================================================

# 🟢 Pi
print("π =", math.pi)

# 🟢 Euler's number
print("e =", math.e)

# 🟢 Tau = 2π
print("τ =", math.tau)

# 🟢 Infinity
print("∞ =", math.inf)

# 🟢 Not a Number
print("NaN =", math.nan)


# ============================================================
# 3️⃣ BASIC NUMBER FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# ✅ abs() is built-in, not from math
# ------------------------------------------------------------

number = -25

print("Absolute:", abs(number))


# ------------------------------------------------------------
# 🔢 math.fabs()
# Floating-point absolute value
# ------------------------------------------------------------

number = -25.75

print("fabs:", math.fabs(number))


# ------------------------------------------------------------
# 🔢 math.floor()
# Largest integer <= x
# ------------------------------------------------------------

print("floor:", math.floor(5.9))
print("floor:", math.floor(-5.9))


# ------------------------------------------------------------
# 🔢 math.ceil()
# Smallest integer >= x
# ------------------------------------------------------------

print("ceil:", math.ceil(5.1))
print("ceil:", math.ceil(-5.1))


# ------------------------------------------------------------
# 🔢 math.trunc()
# Removes fractional part toward zero
# ------------------------------------------------------------

print("trunc:", math.trunc(5.9))
print("trunc:", math.trunc(-5.9))


# ------------------------------------------------------------
# 🔢 math.factorial()
# n!
# ------------------------------------------------------------

print("5! =", math.factorial(5))
print("10! =", math.factorial(10))


# ------------------------------------------------------------
# 🔢 math.gamma()
# Gamma function
# Γ(n) = (n - 1)! for positive integers
# ------------------------------------------------------------

print("Gamma(5):", math.gamma(5))


# ------------------------------------------------------------
# 🔢 math.lgamma()
# Natural log of absolute value of gamma
# ------------------------------------------------------------

print("lgamma(5):", math.lgamma(5))


# ============================================================
# 4️⃣ POWER & ROOT FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# ⚡ math.pow(x, y)
# Returns floating-point x ** y
# ------------------------------------------------------------

print("2^3 =", math.pow(2, 3))
print("5^2 =", math.pow(5, 2))


# ------------------------------------------------------------
# ⚡ Built-in power operator **
# ------------------------------------------------------------

print("2 ** 3 =", 2 ** 3)
print("5 ** 2 =", 5 ** 2)


# ------------------------------------------------------------
# √ math.sqrt()
# ------------------------------------------------------------

print("√25 =", math.sqrt(25))
print("√81 =", math.sqrt(81))


# ------------------------------------------------------------
# 🧊 math.cbrt()
# Cube root
# ------------------------------------------------------------

print("∛27 =", math.cbrt(27))
print("∛64 =", math.cbrt(64))


# ------------------------------------------------------------
# 🧠 math.isqrt()
# Integer square root
# ------------------------------------------------------------

print("isqrt(25):", math.isqrt(25))
print("isqrt(20):", math.isqrt(20))
print("isqrt(100):", math.isqrt(100))


# ============================================================
# 5️⃣ LOGARITHMS & EXPONENTIALS
# ============================================================

# ------------------------------------------------------------
# 📈 math.exp(x)
# e^x
# ------------------------------------------------------------

print("e^2 =", math.exp(2))
print("e^5 =", math.exp(5))


# ------------------------------------------------------------
# 📈 math.exp2(x)
# 2^x
# ------------------------------------------------------------

print("2^3 =", math.exp2(3))
print("2^10 =", math.exp2(10))


# ------------------------------------------------------------
# 📉 math.log(x)
# Natural logarithm
# ------------------------------------------------------------

print("ln(10):", math.log(10))


# ------------------------------------------------------------
# 📉 math.log(x, base)
# Log with custom base
# ------------------------------------------------------------

print("log₂(8):", math.log(8, 2))
print("log₁₀(1000):", math.log(1000, 10))


# ------------------------------------------------------------
# 📉 math.log1p(x)
# log(1 + x), accurate for small x
# ------------------------------------------------------------

print("log1p(0.001):", math.log1p(0.001))


# ------------------------------------------------------------
# 📉 math.log2(x)
# ------------------------------------------------------------

print("log2(8):", math.log2(8))
print("log2(1024):", math.log2(1024))


# ------------------------------------------------------------
# 📉 math.log10(x)
# ------------------------------------------------------------

print("log10(100):", math.log10(100))
print("log10(1000):", math.log10(1000))


# ============================================================
# 6️⃣ TRIGONOMETRY — INPUT IN RADIANS
# ============================================================

# ------------------------------------------------------------
# 📐 sin()
# ------------------------------------------------------------

angle = math.pi / 2

print("sin(π/2):", math.sin(angle))


# ------------------------------------------------------------
# 📐 cos()
# ------------------------------------------------------------

angle = 0

print("cos(0):", math.cos(angle))


# ------------------------------------------------------------
# 📐 tan()
# ------------------------------------------------------------

angle = math.pi / 4

print("tan(π/4):", math.tan(angle))


# ------------------------------------------------------------
# 📐 asin()
# ------------------------------------------------------------

print("asin(1):", math.asin(1))


# ------------------------------------------------------------
# 📐 acos()
# ------------------------------------------------------------

print("acos(1):", math.acos(1))


# ------------------------------------------------------------
# 📐 atan()
# ------------------------------------------------------------

print("atan(1):", math.atan(1))


# ------------------------------------------------------------
# 📐 atan2(y, x)
# Angle from x-axis to point (x, y)
# ------------------------------------------------------------

y = 1
x = 1

print("atan2:", math.atan2(y, x))


# ============================================================
# 7️⃣ HYPERBOLIC TRIGONOMETRY
# ============================================================

# ------------------------------------------------------------
# sinh()
# ------------------------------------------------------------

print("sinh(1):", math.sinh(1))


# ------------------------------------------------------------
# cosh()
# ------------------------------------------------------------

print("cosh(1):", math.cosh(1))


# ------------------------------------------------------------
# tanh()
# ------------------------------------------------------------

print("tanh(1):", math.tanh(1))


# ------------------------------------------------------------
# asinh()
# ------------------------------------------------------------

print("asinh(1):", math.asinh(1))


# ------------------------------------------------------------
# acosh()
# ------------------------------------------------------------

print("acosh(2):", math.acosh(2))


# ------------------------------------------------------------
# atanh()
# ------------------------------------------------------------

print("atanh(0.5):", math.atanh(0.5))


# ============================================================
# 8️⃣ ANGLE CONVERSION
# ============================================================

# ------------------------------------------------------------
# 🔄 degrees()
# Radians → Degrees
# ------------------------------------------------------------

radians = math.pi

print("π radians =", math.degrees(radians), "degrees")


# ------------------------------------------------------------
# 🔄 radians()
# Degrees → Radians
# ------------------------------------------------------------

degrees = 180

print("180 degrees =", math.radians(degrees), "radians")


# ============================================================
# 9️⃣ DISTANCE & GEOMETRY
# ============================================================

# ------------------------------------------------------------
# 📏 math.hypot()
# sqrt(x² + y²)
# ------------------------------------------------------------

print("Hypotenuse:", math.hypot(3, 4))


# Multiple dimensions also supported
print("3D distance:", math.hypot(2, 3, 6))


# ------------------------------------------------------------
# 📍 2D DISTANCE
# ------------------------------------------------------------

x1, y1 = 0, 0
x2, y2 = 3, 4

distance = math.hypot(
    x2 - x1,
    y2 - y1
)

print("Distance:", distance)


# ============================================================
# 🔟 NUMBER THEORY
# ============================================================

# ------------------------------------------------------------
# 🔢 math.gcd()
# Greatest Common Divisor
# ------------------------------------------------------------

print("GCD:", math.gcd(48, 18))
print("GCD:", math.gcd(12, 18, 24))


# ------------------------------------------------------------
# 🔢 math.lcm()
# Least Common Multiple
# ------------------------------------------------------------

print("LCM:", math.lcm(4, 6))
print("LCM:", math.lcm(2, 3, 4))


# ------------------------------------------------------------
# 🔢 math.isqrt()
# Integer square root
# ------------------------------------------------------------

print("Integer sqrt:", math.isqrt(50))


# ------------------------------------------------------------
# 🔢 math.comb()
# n choose k
# C(n, k)
# ------------------------------------------------------------

print("10C3 =", math.comb(10, 3))
print("5C2 =", math.comb(5, 2))


# ------------------------------------------------------------
# 🔢 math.perm()
# n permute k
# P(n, k)
# ------------------------------------------------------------

print("5P2 =", math.perm(5, 2))
print("5P3 =", math.perm(5, 3))


# ============================================================
# 1️⃣1️⃣ FLOATING-POINT FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# 🎯 math.isclose()
# Checks whether two floating-point values are approximately equal
# ------------------------------------------------------------

a = 0.1 + 0.2
b = 0.3

print("isclose:", math.isclose(a, b))


# Custom tolerance
print(
    "isclose custom:",
    math.isclose(
        100.0,
        100.1,
        rel_tol=0.01
    )
)


# ------------------------------------------------------------
# 🎯 math.ulp()
# Unit in the Last Place
# ------------------------------------------------------------

print("ULP:", math.ulp(1.0))
print("ULP:", math.ulp(100.0))


# ------------------------------------------------------------
# 🎯 math.nextafter()
# Next floating-point value toward target
# ------------------------------------------------------------

print(
    "nextafter:",
    math.nextafter(1.0, 2.0)
)


# ------------------------------------------------------------
# 🎯 math.nextafter() toward zero
# ------------------------------------------------------------

print(
    "nextafter zero:",
    math.nextafter(1.0, 0.0)
)


# ------------------------------------------------------------
# 🎯 math.fsum()
# More accurate floating-point summation
# ------------------------------------------------------------

numbers = [
    0.1,
    0.1,
    0.1,
    0.1,
    0.1
]

print("fsum:", math.fsum(numbers))


# ------------------------------------------------------------
# 🎯 math.prod()
# Product of iterable
# ------------------------------------------------------------

numbers = [1, 2, 3, 4, 5]

print("prod:", math.prod(numbers))


# ============================================================
# 1️⃣2️⃣ FLOATING-POINT DECOMPOSITION
# ============================================================

# ------------------------------------------------------------
# 🔬 math.frexp()
# Returns mantissa and exponent
# x = m × 2^e
# ------------------------------------------------------------

x = 8.0

mantissa, exponent = math.frexp(x)

print("Mantissa:", mantissa)
print("Exponent:", exponent)


# ------------------------------------------------------------
# 🔬 math.ldexp()
# Reverse of frexp()
# m × 2^e
# ------------------------------------------------------------

print(
    "ldexp:",
    math.ldexp(mantissa, exponent)
)


# ============================================================
# 1️⃣3️⃣ FLOATING-POINT SIGN / MODULO
# ============================================================

# ------------------------------------------------------------
# ➗ math.fmod()
# Floating-point remainder
# ------------------------------------------------------------

print("fmod:", math.fmod(7, 3))
print("fmod negative:", math.fmod(-7, 3))


# ------------------------------------------------------------
# ➗ math.remainder()
# IEEE-style remainder
# ------------------------------------------------------------

print("remainder:", math.remainder(7, 3))


# ============================================================
# 1️⃣4️⃣ COPYSIGN
# ============================================================

# ------------------------------------------------------------
# ➕➖ math.copysign(x, y)
# Magnitude of x + sign of y
# ------------------------------------------------------------

print(math.copysign(10, -1))
print(math.copysign(-10, 1))


# ============================================================
# 1️⃣5️⃣ FLOATING-POINT MULTIPLICATION
# ============================================================

# ------------------------------------------------------------
# 🔬 math.fma()
# Fused multiply-add:
# (x * y) + z
# ------------------------------------------------------------

print("FMA:", math.fma(2, 3, 4))


# ============================================================
# 1️⃣6️⃣ SPECIAL FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# 🧮 math.erf()
# Error function
# ------------------------------------------------------------

print("erf(1):", math.erf(1))


# ------------------------------------------------------------
# 🧮 math.erfc()
# Complementary error function
# ------------------------------------------------------------

print("erfc(1):", math.erfc(1))


# ------------------------------------------------------------
# 🧮 math.gamma()
# ------------------------------------------------------------

print("gamma(6):", math.gamma(6))


# ------------------------------------------------------------
# 🧮 math.lgamma()
# ------------------------------------------------------------

print("lgamma(6):", math.lgamma(6))


# ============================================================
# 1️⃣7️⃣ SPECIAL AGGREGATION FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# ➕ math.fsum()
# Accurate sum
# ------------------------------------------------------------

values = [
    0.1,
    0.2,
    0.3
]

print("fsum:", math.fsum(values))


# ------------------------------------------------------------
# ✖️ math.prod()
# Accurate product
# ------------------------------------------------------------

values = [
    2,
    3,
    4
]

print("prod:", math.prod(values))


# prod with start value
print(
    "prod with start:",
    math.prod([2, 3, 4], start=10)
)


# ============================================================
# 1️⃣8️⃣ REAL-WORLD CIRCLE
# ============================================================

radius = 5

area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print("Circle area:", area)
print("Circumference:", circumference)


# ============================================================
# 1️⃣9️⃣ REAL-WORLD SPHERE
# ============================================================

radius = 5

volume = (4 / 3) * math.pi * radius ** 3
surface_area = 4 * math.pi * radius ** 2

print("Sphere volume:", volume)
print("Sphere surface area:", surface_area)


# ============================================================
# 2️⃣0️⃣ REAL-WORLD RIGHT TRIANGLE
# ============================================================

base = 3
height = 4

hypotenuse = math.hypot(base, height)

print("Hypotenuse:", hypotenuse)


# ============================================================
# 2️⃣1️⃣ REAL-WORLD COMPOUND INTEREST
# ============================================================

principal = 10000
rate = 0.08
time = 5
n = 12

amount = principal * (
    1 + rate / n
) ** (n * time)

print("Compound amount:", amount)


# ============================================================
# 2️⃣2️⃣ CONTINUOUS COMPOUNDING
# ============================================================

principal = 10000
rate = 0.08
time = 5

amount = principal * math.exp(rate * time)

print("Continuous amount:", amount)


# ============================================================
# 2️⃣3️⃣ LOG SCALE EXAMPLE
# ============================================================

value = 1000

print("Natural log:", math.log(value))
print("Log base 2:", math.log2(value))
print("Log base 10:", math.log10(value))


# ============================================================
# 2️⃣4️⃣ ANGLE + TRIG REAL EXAMPLE
# ============================================================

angle_degrees = 30

angle_radians = math.radians(angle_degrees)

print("sin 30°:", math.sin(angle_radians))
print("cos 30°:", math.cos(angle_radians))
print("tan 30°:", math.tan(angle_radians))


# ============================================================
# 2️⃣5️⃣ FIND ANGLE FROM SIDES
# ============================================================

opposite = 3
adjacent = 4

angle = math.atan2(
    opposite,
    adjacent
)

print(
    "Angle:",
    math.degrees(angle),
    "degrees"
)


# ============================================================
# 2️⃣6️⃣ GREATEST COMMON DIVISOR
# ============================================================

a = 84
b = 36

result = math.gcd(a, b)

print("GCD:", result)


# ============================================================
# 2️⃣7️⃣ LEAST COMMON MULTIPLE
# ============================================================

a = 12
b = 18

result = math.lcm(a, b)

print("LCM:", result)


# ============================================================
# 2️⃣8️⃣ FACTORIAL EXAMPLE
# ============================================================

n = 6

result = math.factorial(n)

print("Factorial:", result)


# ============================================================
# 2️⃣9️⃣ COMBINATION EXAMPLE
# ============================================================

people = 10
select = 3

result = math.comb(
    people,
    select
)

print("Combinations:", result)


# ============================================================
# 3️⃣0️⃣ PERMUTATION EXAMPLE
# ============================================================

people = 10
positions = 3

result = math.perm(
    people,
    positions
)

print("Permutations:", result)


# ============================================================
# 3️⃣1️⃣ PRIME-CHECK HELPER USING math.isqrt()
# ============================================================

def is_prime(n):

    if n < 2:
        return False

    for i in range(2, math.isqrt(n) + 1):

        if n % i == 0:
            return False

    return True


print("17 prime:", is_prime(17))
print("20 prime:", is_prime(20))
print("97 prime:", is_prime(97))


# ============================================================
# 3️⃣2️⃣ PERFECT SQUARE CHECK
# ============================================================

number = 144

root = math.isqrt(number)

if root * root == number:
    print("Perfect square")
else:
    print("Not a perfect square")


# ============================================================
# 3️⃣3️⃣ ROUNDING WITH floor / ceil
# ============================================================

price = 149.99

print("Floor price:", math.floor(price))
print("Ceil price:", math.ceil(price))


# ============================================================
# 3️⃣4️⃣ BILL CALCULATION
# ============================================================

bill = 999.99
people = 3

per_person = bill / people

print("Exact:", per_person)
print("Floor:", math.floor(per_person))
print("Ceil:", math.ceil(per_person))


# ============================================================
# 3️⃣5️⃣ SAFE FLOAT COMPARISON
# ============================================================

x = 1.000000001
y = 1.000000002

if math.isclose(x, y):
    print("Approximately equal")
else:
    print("Different")


# ============================================================
# 3️⃣6️⃣ CHECK SPECIAL FLOAT VALUES
# ============================================================

x = math.inf
y = math.nan

print("isfinite:", math.isfinite(x))
print("isinf:", math.isinf(x))
print("isnan:", math.isnan(y))


# ------------------------------------------------------------
# ✅ FINITE
# ------------------------------------------------------------

print(math.isfinite(100.5))


# ------------------------------------------------------------
# ♾️ INFINITY
# ------------------------------------------------------------

print(math.isinf(math.inf))
print(math.isinf(100))


# ------------------------------------------------------------
# ❓ NaN
# ------------------------------------------------------------

print(math.isnan(math.nan))
print(math.isnan(10))


# ============================================================
# 3️⃣7️⃣ REAL-WORLD TEMPERATURE CONVERSION
# ============================================================

celsius = 30

fahrenheit = (
    celsius * 9 / 5
) + 32

print("Fahrenheit:", fahrenheit)


# ============================================================
# 3️⃣8️⃣ DISTANCE BETWEEN 3D POINTS
# ============================================================

x1, y1, z1 = 1, 2, 3
x2, y2, z2 = 4, 6, 8

distance = math.sqrt(
    (x2 - x1) ** 2 +
    (y2 - y1) ** 2 +
    (z2 - z1) ** 2
)

print("3D distance:", distance)


# ============================================================
# 3️⃣9️⃣ LOGISTIC-STYLE CALCULATION
# ============================================================

x = 2

sigmoid = 1 / (
    1 + math.exp(-x)
)

print("Sigmoid:", sigmoid)


# ============================================================
# 4️⃣0️⃣ EXPONENTIAL DECAY
# ============================================================

initial = 100
rate = 0.2
time = 5

remaining = initial * math.exp(
    -rate * time
)

print("Remaining:", remaining)


# ============================================================
# 4️⃣1️⃣ USING TAU
# ============================================================

radius = 10

circumference = math.tau * radius

print("Circumference using tau:", circumference)


# ============================================================
# 4️⃣2️⃣ FULL FUNCTION DEMO
# ============================================================

x = 25.75

print("\n========== MATH DEMO ==========")

print("fabs:", math.fabs(x))
print("floor:", math.floor(x))
print("ceil:", math.ceil(x))
print("trunc:", math.trunc(x))
print("sqrt:", math.sqrt(x))
print("cbrt:", math.cbrt(x))
print("log:", math.log(x))
print("log2:", math.log2(x))
print("log10:", math.log10(x))


# ============================================================
# 🧠 MATH LIBRARY CHEAT SHEET
# ============================================================

"""
🐍 PYTHON MATH LIBRARY
======================

📌 CONSTANTS
------------
math.pi
math.e
math.tau
math.inf
math.nan


📌 BASIC
--------
math.fabs(x)
math.floor(x)
math.ceil(x)
math.trunc(x)


📌 POWER / ROOT
---------------
math.pow(x, y)
math.sqrt(x)
math.cbrt(x)
math.isqrt(n)


📌 LOG / EXP
------------
math.exp(x)
math.exp2(x)
math.expm1(x)
math.log(x)
math.log(x, base)
math.log1p(x)
math.log2(x)
math.log10(x)


📌 TRIGONOMETRY
---------------
math.sin(x)
math.cos(x)
math.tan(x)

math.asin(x)
math.acos(x)
math.atan(x)
math.atan2(y, x)


📌 HYPERBOLIC
-------------
math.sinh(x)
math.cosh(x)
math.tanh(x)

math.asinh(x)
math.acosh(x)
math.atanh(x)


📌 ANGLES
---------
math.degrees(x)
math.radians(x)


📌 GEOMETRY
-----------
math.hypot(x, y)
math.hypot(x, y, z, ...)


📌 NUMBER THEORY
----------------
math.gcd(...)
math.lcm(...)
math.isqrt(n)


📌 COMBINATORICS
---------------
math.comb(n, k)
math.perm(n, k)


📌 FACTORIAL / GAMMA
--------------------
math.factorial(n)
math.gamma(x)
math.lgamma(x)


📌 FLOATING POINT
-----------------
math.isclose(a, b)
math.fsum(iterable)
math.prod(iterable)

math.fmod(x, y)
math.remainder(x, y)

math.frexp(x)
math.ldexp(x, i)

math.nextafter(x, y)
math.ulp(x)

math.copysign(x, y)
math.fma(x, y, z)


📌 SPECIAL
----------
math.erf(x)
math.erfc(x)


📌 FLOAT CHECKS
--------------
math.isfinite(x)
math.isinf(x)
math.isnan(x)


⚠️ IMPORTANT
-------------
1. Most trig functions use RADIANS.
2. math.sqrt() returns a float.
3. math.isqrt() returns an integer.
4. math.pow() returns a float.
5. Built-in ** is often preferred for powers.
6. abs() is built-in; math.fabs() is math's float version.
7. math.isclose() is useful for floating-point comparison.
8. math.fsum() is designed for accurate floating-point summation.
9. math.comb() = combinations.
10. math.perm() = permutations.
11. math.gcd() = greatest common divisor.
12. math.lcm() = least common multiple.


🚀 CORE FLOW

Number
  ↓
🔢 Basic
  ↓
⚡ Power / Root
  ↓
📈 Log / Exp
  ↓
📐 Trigonometry
  ↓
🔢 Number Theory
  ↓
🎯 Floating Point
  ↓
🧮 Special Functions
"""