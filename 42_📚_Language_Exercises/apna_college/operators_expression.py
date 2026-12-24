#================================
# PYTHON OPERATORS & EXPRESSIONS 
#================================

print("=== 1. ARTHIMETIC OPERATORS ===")

a = 10
b = 3

print("Addition (10 + 3):", a + b) # 13
print("Substraction (10 - 3):", a - b) # 7
print("Multiplication (10 * 3):", a * b) # 30
print("Division (10 / 3):", a / b) # 3.333...
print("Floor Division (10 // 3):", a // b) # 3 (truncates decimal)
print("Modules / Reminders (10 % 3):", a % b) # 1
print("Power / Exponent (10 ** 3):", a ** b) # 1000


print("=== 2. RELATIONAL OPERATORS ===")

x = 15
y = 20

print("Is Equal (15 == 20):", x == y) # False
print("Not Equal (15 != 20):", x != y) # True
print("Greater Than (15 > 20):", x > y) # False
print("Less Than (15 < 20):", x < y) # True
print("Greater or Equal (15 >= 20):", x >= y) # False
print("Less or Equal (15 <= 20):", x <= y) # True

print("=== 3. LOGICAL OPERATORS ===")

p = True
q = False

print("AND (True and False):", p and q) # False (both must be true)
print("OR (True or False):", p or q) # True (at least one is true)
print("NOT (not True):", not p) # False (inverts Boolean)

print("=== 4. ASSIGNMENT OPERATORS ===")
num = 10
print("Initial value:", num) # 10

num += 5 # num = num + 5
print("After += 5:", num) # 15

num -= 3 # num = num - 3
print("After -= 3:", num) # 12

num *= 2 # num = num * 2
print("After *= 2:", num) # 24

num /= 4 # num = num / 4
print("After /= 4:", num) # 6.0


print("=== 5. EXPRESSION EXECUTION & PRECEDENCE ===")
# Operator Precedence Rule: () > ** > (*, /, //, %) > (+, -)

res1 = 2 + 3 * 4
print("2 + 3 * 4 =", res1) # 14 (multiplication happen first)

res2 = (2 + 3) * 4
print("(2 + 3) * 4 =", res2) # 20 (parentheses override precedence)

# Arithmetic expression combining Integer and Float results in Float
int_val = 10
float_val = 5.0
result = int_val * float_val

print("Integer * Float result: ", result, "| Type:", type(result)) # 50.0 (float)

print("=== 6. INTERACTIVE OPERATOR CHECKER USING WHILE LOOP ===")
# Evaluating user expressions dynamically inside a loop

while True:
    user_choice = input("Enter an arithmetic expression (e.g., 5 + 3) or type 'exit' to quit: ")

    if user_choice.lower() == "exit":
        print("Existing program. Goodbye!")
        break

    try:
        # eval() evaluates string expressions in Python
        output = eval(user_choice)
        print(f"Result of '{user_choice}': {output}\n")
    except Exception as e:
        print("Invalid expression! Please try again.\n")
 
# Expression Execuation
A, B = 2, 3
Txt = "@"

print(2 * Txt * 3)

C, D = "2", 3
Txt = "@"

print((C + Txt)* D)