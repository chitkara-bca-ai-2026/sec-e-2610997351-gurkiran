import csv
import os

filename = "students_data.csv"
if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["RollNo", "Name", "Subject", "Marks"])
        writer.writerow([101, "Aman", "Python", 85])
        writer.writerow([102, "Riya", "Python", 92])
        writer.writerow([103, "Karan", "Python", 45])
        writer.writerow([104, "Neha", "Python", 78])
        writer.writerow([105, "Rohit", "Python", 38])
        writer.writerow([106, "Pooja", "Python", 62])

def read_all_students(filename):
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        print("\n========== ALL ENROLLED STUDENTS ==========")
        print("Roll No    Name        Subject      Marks")

        count = 0

        for row in reader:
            print(row["RollNo"], "      ", row["Name"], "      ",
                  row["Subject"], "      ", row["Marks"])
            count += 1

        print("-------------------------------------------")
        print("Total Records:", count)

def filter_students_above_threshold(filename, threshold=50):
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        print("\n========== STUDENTS WITH MARKS > 50 ==========")
        print("Roll No    Name        Subject      Marks")

        count = 0

        for row in reader:
            if int(row["Marks"]) > threshold:
                print(row["RollNo"], "      ", row["Name"], "      ",
                      row["Subject"], "      ", row["Marks"])
                count += 1

        print("---------------------------------------------")
        print("Qualified Students Count:", count)

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        read_all_students(filename)

    elif choice == "2":
        filter_students_above_threshold(filename)

    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2 or 3.")