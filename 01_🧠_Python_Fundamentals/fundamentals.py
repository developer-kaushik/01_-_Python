# 🐍 Python Fundamentals — Practice Code
# =========================================
# Run:
#     python fundamentals.py
#
# Concepts:
# 🐍 Python basics
# 📝 Comments
# 🏷️ Names / Variables
# 📦 Objects
# 🧬 Dynamic Typing
# 🔗 References
# 🧮 Expressions
# ✍️ Statements
# 📐 Indentation
# 📥 Input
# 📤 Output
# 🔀 Conditions
# 🔄 Type Conversion


def main():
    # 📝 Comment
    print("🐍 Python Fundamentals")
    print("=" * 30)

    # 🏷️ Names + 📦 Objects
    name = "Kaushik"
    age = 25

    print(f"👤 Name: {name}")
    print(f"🎂 Age: {age}")

    # 🧬 Dynamic Typing
    value = 100
    print(f"🧬 value = {value} | type = {type(value).__name__}")

    value = "Hello Python"
    print(f"🧬 value = {value} | type = {type(value).__name__}")

    # 🔗 References
    x = [1, 2, 3]
    y = x

    print(f"🔗 x: {x}")
    print(f"🔗 y: {y}")
    print(f"🧠 Same object? {x is y}")

    # 🧮 Expressions
    a = 10
    b = 20

    addition = a + b
    comparison = b > a

    print(f"🧮 {a} + {b} = {addition}")
    print(f"🔀 {b} > {a} = {comparison}")

    # 📥 Input
    user_name = input("\n👋 Enter your name: ")

    # 🔄 Type Conversion
    user_age = int(input("🎂 Enter your age: "))

    # 🔀 Condition + 📐 Indentation
    if user_age >= 18:
        status = "Adult"
    else:
        status = "Minor"

    # 📤 Output
    print("\n" + "=" * 30)
    print(f"🎉 Hello, {user_name}!")
    print(f"📅 Your age: {user_age}")
    print(f"🏷️ Status: {status}")
    print("=" * 30)


if __name__ == "__main__":
    main()
