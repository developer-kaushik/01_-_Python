# ============================================================
# 🐍 PYTHON — CONDITIONAL STATEMENTS
# ============================================================

# Conditional Statements:
# 1️⃣ if
# 2️⃣ if-else
# 3️⃣ if-elif-else
# 4️⃣ Nested if
# 5️⃣ Multiple conditions
# 6️⃣ Comparison operators
# 7️⃣ Logical operators
# 8️⃣ Membership operators
# 9️⃣ Identity operators
# 🔟 Ternary / Conditional Expression
# 1️⃣1️⃣ Truthy / Falsy
# 1️⃣2️⃣ Match-Case
# ============================================================


# ============================================================
# 1️⃣ IF STATEMENT
# ============================================================

age = 20

if age >= 18:
    print("You are an adult.")


# ============================================================
# 2️⃣ IF - ELSE
# ============================================================

age = 16

if age >= 18:
    print("You can vote.")
else:
    print("You cannot vote yet.")


# ============================================================
# 3️⃣ IF - ELIF - ELSE
# ============================================================

marks = 85

if marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Grade: F")


# ============================================================
# 4️⃣ NESTED IF
# ============================================================

age = 25
has_id = True

if age >= 18:
    print("Age requirement satisfied.")

    if has_id:
        print("You can enter.")
    else:
        print("ID required.")
else:
    print("You are underage.")


# ============================================================
# 5️⃣ MULTIPLE CONDITIONS — AND
# ============================================================

age = 22
has_ticket = True

if age >= 18 and has_ticket:
    print("You can enter the event.")
else:
    print("Entry denied.")


# ============================================================
# 6️⃣ MULTIPLE CONDITIONS — OR
# ============================================================

is_admin = False
is_moderator = True

if is_admin or is_moderator:
    print("You have permission.")
else:
    print("Access denied.")


# ============================================================
# 7️⃣ NOT OPERATOR
# ============================================================

is_logged_in = False

if not is_logged_in:
    print("Please login first.")


# ============================================================
# 8️⃣ COMPARISON OPERATORS
# ============================================================

a = 10
b = 20

if a == b:
    print("a is equal to b")

if a != b:
    print("a is not equal to b")

if a < b:
    print("a is less than b")

if a <= b:
    print("a is less than or equal to b")

if a > b:
    print("a is greater than b")

if a >= b:
    print("a is greater than or equal to b")


# ============================================================
# 9️⃣ CHECK POSITIVE / NEGATIVE / ZERO
# ============================================================

number = -10

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# ============================================================
# 🔟 EVEN / ODD
# ============================================================

number = 17

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# ============================================================
# 1️⃣1️⃣ VOTING SYSTEM
# ============================================================

age = 21

if age >= 18:
    print("Eligible for voting.")
else:
    print("Not eligible for voting.")


# ============================================================
# 1️⃣2️⃣ LOGIN SYSTEM
# ============================================================

username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login successful.")
else:
    print("Invalid username or password.")


# ============================================================
# 1️⃣3️⃣ PASSWORD STRENGTH
# ============================================================

password = "python123"

if len(password) >= 12:
    print("Strong password.")
elif len(password) >= 8:
    print("Medium password.")
else:
    print("Weak password.")


# ============================================================
# 1️⃣4️⃣ TEMPERATURE CHECK
# ============================================================

temperature = 35

if temperature >= 40:
    print("🔥 Extremely hot")
elif temperature >= 30:
    print("☀️ Hot")
elif temperature >= 20:
    print("🌤️ Normal")
elif temperature >= 10:
    print("🥶 Cold")
else:
    print("❄️ Very cold")


# ============================================================
# 1️⃣5️⃣ AGE CATEGORY
# ============================================================

age = 15

if age < 5:
    print("Baby")
elif age < 13:
    print("Child")
elif age < 18:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior Citizen")


# ============================================================
# 1️⃣6️⃣ MEMBERSHIP OPERATOR — IN
# ============================================================

language = "python"

if language in ["python", "javascript", "java"]:
    print("Language is supported.")
else:
    print("Language is not supported.")


# ============================================================
# 1️⃣7️⃣ MEMBERSHIP OPERATOR — NOT IN
# ============================================================

username = "admin"
blocked_users = ["hacker", "spammer", "bot"]

if username not in blocked_users:
    print("User is allowed.")
else:
    print("User is blocked.")


# ============================================================
# 1️⃣8️⃣ STRING CONDITION
# ============================================================

name = "Bro"

if name:
    print("Name exists.")
else:
    print("Name is empty.")


# ============================================================
# 1️⃣9️⃣ TRUTHY / FALSY
# ============================================================

value = []

if value:
    print("Value is Truthy.")
else:
    print("Value is Falsy.")


# ============================================================
# 2️⃣0️⃣ NONE CHECK
# ============================================================

user = None

if user is None:
    print("No user found.")
else:
    print("User exists.")


# ============================================================
# 2️⃣1️⃣ IDENTITY OPERATOR — IS
# ============================================================

a = None

if a is None:
    print("a is None.")


# ============================================================
# 2️⃣2️⃣ IDENTITY OPERATOR — IS NOT
# ============================================================

user = "Bro"

if user is not None:
    print("User has a value.")


# ============================================================
# 2️⃣3️⃣ NESTED CONDITIONS — SHOPPING
# ============================================================

age = 25
money = 5000

if age >= 18:

    if money >= 1000:
        print("You can purchase the product.")
    else:
        print("Not enough money.")

else:
    print("You are underage.")


# ============================================================
# 2️⃣4️⃣ DISCOUNT SYSTEM
# ============================================================

purchase = 7500

if purchase >= 10000:
    discount = 20
elif purchase >= 5000:
    discount = 10
elif purchase >= 2000:
    discount = 5
else:
    discount = 0

print("Discount:", discount, "%")


# ============================================================
# 2️⃣5️⃣ CALCULATE FINAL PRICE
# ============================================================

price = 10000

if price >= 5000:
    discount = 10
else:
    discount = 5

final_price = price - (price * discount / 100)

print("Original price:", price)
print("Discount:", discount, "%")
print("Final price:", final_price)


# ============================================================
# 2️⃣6️⃣ RESULT SYSTEM
# ============================================================

marks = 72

if marks >= 40:
    print("Pass")

    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Division")
    else:
        print("Second Division")

else:
    print("Fail")


# ============================================================
# 2️⃣7️⃣ LEAP YEAR
# ============================================================

year = 2024

if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")


# ============================================================
# 2️⃣8️⃣ MAXIMUM OF TWO NUMBERS
# ============================================================

a = 50
b = 30

if a > b:
    print("a is greater.")
elif b > a:
    print("b is greater.")
else:
    print("Both are equal.")


# ============================================================
# 2️⃣9️⃣ MAXIMUM OF THREE NUMBERS
# ============================================================

a = 10
b = 25
c = 15

if a >= b and a >= c:
    print("a is greatest.")
elif b >= a and b >= c:
    print("b is greatest.")
else:
    print("c is greatest.")


# ============================================================
# 3️⃣0️⃣ LOGIN + ROLE SYSTEM
# ============================================================

username = "admin"
password = "1234"
role = "admin"

if username == "admin" and password == "1234":

    print("Login successful.")

    if role == "admin":
        print("👑 Admin Dashboard")
    elif role == "moderator":
        print("🛡️ Moderator Dashboard")
    else:
        print("👤 User Dashboard")

else:
    print("❌ Login failed.")


# ============================================================
# 3️⃣1️⃣ TERNARY / CONDITIONAL EXPRESSION
# ============================================================

age = 20

message = "Adult" if age >= 18 else "Minor"

print(message)


# ============================================================
# 3️⃣2️⃣ TERNARY WITH NUMBER
# ============================================================

number = 10

result = "Even" if number % 2 == 0 else "Odd"

print(result)


# ============================================================
# 3️⃣3️⃣ TERNARY WITH MULTIPLE VALUES
# ============================================================

marks = 85

grade = (
    "A+"
    if marks >= 90
    else "A"
    if marks >= 80
    else "B"
    if marks >= 70
    else "C"
)

print("Grade:", grade)


# ============================================================
# 3️⃣4️⃣ WALRUS OPERATOR WITH CONDITION
# ============================================================

if (length := len("Python")) > 5:
    print("Length:", length)
    print("Long word")


# ============================================================
# 3️⃣5️⃣ MATCH - CASE
# ============================================================

day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")


# ============================================================
# 3️⃣6️⃣ MATCH - CASE WITH MULTIPLE VALUES
# ============================================================

day = "Saturday"

match day:
    case "Saturday" | "Sunday":
        print("Weekend 🏖️")
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday 💻")
    case _:
        print("Invalid day")


# ============================================================
# 3️⃣7️⃣ MATCH - CASE CALCULATOR
# ============================================================

operator = "+"
a = 10
b = 5

match operator:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*":
        print(a * b)
    case "/":
        if b != 0:
            print(a / b)
        else:
            print("Cannot divide by zero.")
    case _:
        print("Invalid operator")


# ============================================================
# 3️⃣8️⃣ REAL-WORLD WEATHER CONDITION
# ============================================================

temperature = 28
raining = False

if temperature > 30 and not raining:
    print("☀️ Good time for outdoor activities.")

elif temperature > 30 and raining:
    print("🌧️ Hot but raining.")

elif temperature <= 30 and raining:
    print("☔ Carry an umbrella.")

else:
    print("🌤️ Weather is comfortable.")


# ============================================================
# 3️⃣9️⃣ ATM SYSTEM
# ============================================================

balance = 10000
withdraw = 3000

if withdraw > 0:

    if withdraw <= balance:

        if withdraw % 100 == 0:
            balance -= withdraw
            print("Withdrawal successful.")
            print("Remaining balance:", balance)
        else:
            print("Amount must be a multiple of 100.")

    else:
        print("Insufficient balance.")

else:
    print("Invalid withdrawal amount.")


# ============================================================
# 4️⃣0️⃣ FINAL REAL-WORLD EXAMPLE
# ============================================================

age = 22
country = "India"
has_license = True
has_car = True

if age >= 18:

    if country == "India":

        if has_license:

            if has_car:
                print("🚗 You can drive your car.")
            else:
                print("📋 You have a license but no car.")

        else:
            print("❌ You need a driving license.")

    else:
        print("🌍 Country is not supported.")

else:
    print("❌ You are under 18.")


# ============================================================
# 🎯 END
# ============================================================