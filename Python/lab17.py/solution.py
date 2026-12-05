# Lab 17 - Student Records Handling

def calculate_results(marks):

    total = sum(marks)
    average = total / len(marks)

    return total, average


def display_student(roll, student):

    total, average = calculate_results(student["Marks"])

    print(
        f"Roll No: {roll} | "
        f"Name: {student['Name']} | "
        f"Marks: {student['Marks']} | "
        f"Total: {total} | "
        f"Average: {average:.2f}%"
    )


def add_student(records, roll, name, marks):

    if roll in records:

        print("[ERROR] Roll Number already exists.")

    else:

        records[roll] = {
            "Name": name,
            "Marks": marks
        }

        print(
            f"[SUCCESS] Student '{name}' "
            f"(Roll No: {roll}) added successfully."
        )

students = {

    "101": {
        "Name": "Aman",
        "Marks": [85, 90, 78]
    },

    "102": {
        "Name": "Riya",
        "Marks": [92, 88, 95]
    },

    "103": {
        "Name": "Karan",
        "Marks": [74, 80, 82]
    }
}

while True:

    print("\n================================")
    print("    STUDENT RECORDS MANAGEMENT SYSTEM")
    print("================================")

    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    try:

        choice = int(input("\nEnter choice (1-4): "))

        if choice == 1:

            print("\n--- All Student Records ---")

            for roll, student in students.items():

                display_student(roll, student)

            print("Total Students:", len(students))

        elif choice == 2:

            print("\n--- Add New Student ---")

            roll = input("Enter Roll Number: ")

            if roll in students:

                print("[ERROR] Roll Number already exists.")

            else:

                name = input("Enter Student Name: ")

                marks = []

                print("Enter marks for 3 subjects:")

                for i in range(3):

                    mark = int(input(f"Subject {i+1}: "))

                    marks.append(mark)

                add_student(students, roll, name, marks)

        elif choice == 3:

            roll = input("Enter Roll Number to search: ")

            student = students.get(roll)

            if student is not None:

                print("\n[RECORD FOUND]")

                display_student(roll, student)

            else:

                print(
                    f"[ERROR] No student found with "
                    f"Roll Number '{roll}'."
                )

        elif choice == 4:

            print(
                "\nThank you for using the Student Records System. Goodbye!"
            )

            break

        else:

            print("[ERROR] Invalid choice! Please enter between 1 and 4.")

    except ValueError:

        print("[ERROR] Please enter a valid number.")