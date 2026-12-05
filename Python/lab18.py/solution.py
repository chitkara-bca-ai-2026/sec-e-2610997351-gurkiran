def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


while True:
    print("\n========== MATHEMATICS LEARNING TOOL ==========")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        n = int(input("Enter a non-negative integer: "))

        if n >= 0:
            print(f"[RESULT] Factorial of {n} ({n}!) = {factorial(n)}")
        else:
            print("[ERROR] Please enter a non-negative number.")

    elif choice == "2":
        terms = int(input("Enter number of terms to generate: "))

        if terms > 0:
            series = []

            for i in range(terms):
                series.append(fibonacci(i))

            print(f"[RESULT] Fibonacci series ({terms} terms): {series}")
        else:
            print("[ERROR] Please enter a positive number.")

    elif choice == "3":
        print("Thank you for using the Mathematics Learning Tool. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please select 1, 2 or 3.")