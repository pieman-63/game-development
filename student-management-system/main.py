import getpass
import os

from storage import load_records
from student_records import (
    add_record,
    delete_record,
    update_record,
    view_records,
)
from reports import (
    display_above_average,
    find_topper,
    generate_report,
    rank_students,
)


def authenticate():
    """Allow access only when the configured admin password is correct."""
    expected_password = os.getenv("STUDENT_ADMIN_PASSWORD")

    if not expected_password:
        print("Admin password is not configured.")
        print("Set the STUDENT_ADMIN_PASSWORD environment variable first.")
        return False

    for attempt in range(3):
        entered_password = getpass.getpass("Enter admin password: ")

        if entered_password == expected_password:
            print("\nLogin successful!")
            return True

        remaining = 2 - attempt
        if remaining:
            print(f"Incorrect password. {remaining} attempt(s) remaining.")

    print("Maximum login attempts reached.")
    return False


def main_menu(storage):
    while True:
        print("\n" + "=" * 45)
        print("       STUDENT MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1. Add Student Record")
        print("2. View All Student Records")
        print("3. Update Student Record")
        print("4. Delete Student Record")
        print("5. Generate Student Reports")
        print("6. Find Class Topper")
        print("7. Display Above-Average Students")
        print("8. Display Student Rankings")
        print("9. Exit")
        print("=" * 45)

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            add_record(storage)
        elif choice == "2":
            view_records(storage)
        elif choice == "3":
            update_record(storage)
        elif choice == "4":
            delete_record(storage)
        elif choice == "5":
            generate_report(storage)
        elif choice == "6":
            find_topper(storage)
        elif choice == "7":
            display_above_average(storage)
        elif choice == "8":
            rank_students(storage)
        elif choice == "9":
            print("Exiting Student Management System.")
            break
        else:
            print("Invalid choice. Enter a number between 1 and 9.")


def main():
    print("=" * 40)
    print("          ADMIN LOGIN")
    print("=" * 40)

    if not authenticate():
        return

    storage = load_records()
    main_menu(storage)


if __name__ == "__main__":
    main()
