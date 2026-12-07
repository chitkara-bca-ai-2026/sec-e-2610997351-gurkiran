import os

filename = "student_marks.txt"


def store_student(filename, name, marks):
    with open(filename, "a") as file:
        file.write(f"{name},{marks}\n")

    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")


def display_and_calculate_average(filename):

    if not os.path.exists(filename):
        print("File does not exist.")
        return

    with open(filename, "r") as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("No student records found.")
        return

    total_marks = 0
    count = 0

    print("\n========== STUDENT MARKS LEDGER ==========")
    print("No.   Student Name       Marks Obtained")

    for line in lines:
        name, marks = line.strip().split(",")
        marks = int(marks)

        count += 1
        total_marks += marks

        print(count, "   ", name, "             ", marks)

    average = total_marks / count

    print("------------------------------------------")
    print("Total Students:", count)
    print("Total Marks:", total_marks)
    print("Class Average: {:.2f}".format(average))
    print("------------------------------------------")



if not os.path.exists(filename):
    with open(filename, "w") as file:
        file.write("Aman,85\n")
        file.write("Riya,92\n")
        file.write("Karan,78\n")


while True:

    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        display_and_calculate_average(filename)

    elif choice == "2":

        name = input("Enter Student Name: ")

        marks = int(input("Enter Marks (0-100): "))

        if marks >= 0 and marks <= 100:
            store_student(filename, name, marks)
        else:
            print("Invalid marks! Enter marks between 0 and 100.")

    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")