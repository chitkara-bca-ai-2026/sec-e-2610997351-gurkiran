# Lab 16 - Utility Calculator

# Function to format numbers
def format_number(n):
    if n == int(n):
        return int(n)
    else:
        return n


# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return None
    return a / b


# Modulus
def modulus(a, b):
    if b == 0:
        return None
    return a % b


# Power
def power(base, exp=2):
    return base ** exp


# Calculation history
history = []


while True:

    print("\n========================================")
    print("       ENTERPRISE MODULAR UTILITY CALCULATOR")
    print("========================================")

    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("8. Exit")

    try:

        choice = int(input("\nEnter your choice (1-8): "))

        # Addition
        if choice == 1:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            result = add(a, b)

            result = format_number(result)

            record = f"{format_number(a)} + {format_number(b)} = {result}"

            history.append(record)

            print("[RESULT]", record)

        # Subtraction
        elif choice == 2:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            result = subtract(a, b)

            result = format_number(result)

            record = f"{format_number(a)} - {format_number(b)} = {result}"

            history.append(record)

            print("[RESULT]", record)

        # Multiplication
        elif choice == 3:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            result = multiply(a, b)

            result = format_number(result)

            record = f"{format_number(a)} * {format_number(b)} = {result}"

            history.append(record)

            print("[RESULT]", record)

        # Division
        elif choice == 4:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            result = divide(a, b)

            if result is None:

                print("[ERROR] Division by zero is not allowed.")

            else:

                result = format_number(result)

                record = f"{format_number(a)} / {format_number(b)} = {result}"

                history.append(record)

                print("[RESULT]", record)

        # Modulus
        elif choice == 5:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            result = modulus(a, b)

            if result is None:

                print("[ERROR] Modulus by zero is not allowed.")

            else:

                result = format_number(result)

                record = f"{format_number(a)} % {format_number(b)} = {result}"

                history.append(record)

                print("[RESULT]", record)

        # Power
        elif choice == 6:

            base = float(input("Enter base number: "))

            exp = input("Enter exponent (Press Enter for default 2): ")

            if exp == "":
                result = power(base)
                exp = 2

            else:
                exp = float(exp)
                result = power(base, exp)

            result = format_number(result)

            record = f"{format_number(base)} ** {format_number(exp)} = {result}"

            history.append(record)

            print("[RESULT]", record)

        # View History
        elif choice == 7:

            print("\n--- CALCULATION HISTORY ---")

            if len(history) == 0:

                print("No calculations performed yet.")

            else:

                for i, item in enumerate(history, start=1):

                    print(f"{i}. {item}")

        # Exit
        elif choice == 8:

            print("\nThank you for using Utility Calculator.")
            print("Goodbye!")

            break

        else:

            print("[ERROR] Invalid choice! Please enter between 1 and 8.")

    except ValueError:

        print("[ERROR] Please enter a valid numeric value.")