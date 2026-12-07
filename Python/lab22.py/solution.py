
def search_keyword(filename, keyword):

    count = 0

    print(f"\n--- Search Results for '{keyword}' ---")

    with open(filename, "r") as f:

        for line_number, line in enumerate(f, start=1):

            if keyword.lower() in line.lower():

                matches = line.lower().count(keyword.lower())

                count += matches

                print(f"Line {line_number} ({matches} match): {line.strip()}")

    print(f"\n[FOUND] Total occurrences of '{keyword}': {count}")


def display_document(filename):

    print(f"\n--- Full Report Document ({filename}) ---")

    with open(filename, "r") as f:

        for line_number, line in enumerate(f, start=1):

            print(f"{line_number} | {line.strip()}")

while True:

    print("\n==============================")
    print("     KEYWORD SEARCH UTILITY")
    print("==============================")

    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        keyword = input("Enter keyword to search: ")

        search_keyword("report.txt", keyword)

    elif choice == "2":

        display_document("report.txt")

    elif choice == "3":

        print("Thank you for using Keyword Search Utility. Goodbye!")
        break

    else:

        print("Invalid choice! Please enter 1, 2, or 3.")