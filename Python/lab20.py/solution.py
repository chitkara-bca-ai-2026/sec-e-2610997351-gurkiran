import os

filename = "daily_log.txt"


def append_entry(filename, entry):
    with open(filename, "a") as file:
        file.write(entry + "\n")

    print(f"[SUCCESS] New entry logged to '{filename}'.")


def display_log(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            entries = file.readlines()

        print("\n========== DAILY LOG BOOK ==========")

        count = 1
        for entry in entries:
            print(f"[{count:02}] {entry.strip()}")
            count += 1

        print(f"\nTotal Logged Entries: {len(entries)}")

    else:
        print("No log file found.")

if not os.path.exists(filename):
    with open(filename, "w") as file:
        file.write("09:00 AM - System server startup verified.\n")
        file.write("10:30 AM - Morning attendance synchronized.\n")
        file.write("02:15 PM - Network security patch applied.\n")


while True:
    print("\n========== OFFICE DAILY LOG BOOK ==========")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        entry = input("Enter log entry: ")
        append_entry(filename, entry)

    elif choice == "2":
        display_log(filename)

    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please select 1-3.")