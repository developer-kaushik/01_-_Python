def calculate(a, b, operation):
    if operation == "+":
        return a + b

    elif operation == "-":
        return a - b

    elif operation == "*":
        return a * b

    elif operation == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b

    elif operation == "//":
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a // b

    elif operation == "%":
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a % b

    elif operation == "**":
        return a**b

    else:
        raise ValueError(
            "Invalid operation. Please use one of the following: +, -, *, /, //, %, **."
        )


def main():
    print("Welcome to the Calculator App!")
    print("================================")

    while True:
        try:
            a = float(input("Enter the first number: "))

            operation = input("Enter the operation (+, -, *, /, //, %, **): ").strip()

            b = float(input("Enter the second number: "))

            result = calculate(a, b, operation)

            print(f"✅ Result: {result}")

        except ZeroDivisionError as e:
            print(f"❌ Cannot divide by zero: {e}")

        except ValueError as e:
            print(f"❌ Invalid number or operation!: {e}")

        choice = (
            input("Do you want to perform another calculation? (y/n): ").strip().lower()
        )

        if choice != "y":
            print("Thank you for using the Calculator App! Goodbye!")
            break


if __name__ == "__main__":
    main()
