from storage import save_records


def get_marks():
    while True:
        try:
            subject_count = int(input("Enter number of subjects: "))
            if subject_count <= 0:
                print("Number of subjects must be positive.")
                continue
            break
        except ValueError:
            print("Enter a valid whole number.")

    marks = []
    for index in range(1, subject_count + 1):
        while True:
            try:
                mark = float(input(f"Subject {index}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter a valid numeric mark.")

    return marks


def find_student_name(records, requested_name):
    """Find a name without treating letter case as significant."""
    for stored_name in records:
        if stored_name.casefold() == requested_name.strip().casefold():
            return stored_name
    return None


def add_record(records):
    print("\nADD STUDENT RECORD")
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    if find_student_name(records, name):
        print("A student with that name already exists.")
        return

    records[name] = get_marks()
    save_records(records)
    print(f"Record added for {name}.")


def view_records(records):
    print("\nALL STUDENT RECORDS")
    print("-" * 45)

    if not records:
        print("No records available.")
        return

    for name, marks in records.items():
        total = sum(marks)
        percentage = total / len(marks)
        print(f"\nName: {name}")
        print(f"Marks: {marks}")
        print(f"Total: {total:g}/{len(marks) * 100}")
        print(f"Percentage: {percentage:.2f}%")


def update_record(records):
    print("\nUPDATE STUDENT RECORD")
    if not records:
        print("No records available to update.")
        return

    requested_name = input("Enter the student's name: ").strip()
    name = find_student_name(records, requested_name)

    if name is None:
        print("Student not found.")
        return

    print(f"Current marks for {name}: {records[name]}")
    print("Enter the replacement marks:")
    records[name] = get_marks()
    save_records(records)
    print(f"Record updated for {name}. CSV storage has been saved.")


def delete_record(records):
    print("\nDELETE STUDENT RECORD")
    if not records:
        print("No records available to delete.")
        return

    requested_name = input("Enter the student's name: ").strip()
    name = find_student_name(records, requested_name)

    if name is None:
        print("Student not found.")
        return

    confirmation = input(f"Delete {name}'s record? (yes/no): ").strip().casefold()
    if confirmation == "yes":
        del records[name]
        save_records(records)
        print(f"Record deleted for {name}.")
    else:
        print("Deletion cancelled.")
