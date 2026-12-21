def calculate_percentages(records):
    return {
        name: sum(marks) / len(marks)
        for name, marks in records.items()
        if marks
    }


def assign_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"


def generate_report(records):
    print("\nSTUDENT REPORT")
    print("-" * 55)

    percentages = calculate_percentages(records)
    if not percentages:
        print("No student records found.")
        return

    ordered_names = sorted(
        percentages,
        key=lambda name: percentages[name],
        reverse=True,
    )

    for name in ordered_names:
        marks = records[name]
        total = sum(marks)
        percentage = percentages[name]

        print(f"\nName: {name}")
        print(f"Marks (descending): {sorted(marks, reverse=True)}")
        print(f"Total: {total:g}/{len(marks) * 100}")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {assign_grade(percentage)}")


def find_topper(records):
    percentages = calculate_percentages(records)
    if not percentages:
        print("No student records found.")
        return

    topper = max(percentages, key=percentages.get)
    print(f"\nClass Topper: {topper} with {percentages[topper]:.2f}%")


def display_above_average(records):
    percentages = calculate_percentages(records)
    if not percentages:
        print("No student records found.")
        return

    class_average = sum(percentages.values()) / len(percentages)
    print(f"\nClass Average: {class_average:.2f}%")
    print("Students scoring above class average:")

    found_student = False
    for name, percentage in percentages.items():
        if percentage > class_average:
            print(f"- {name}: {percentage:.2f}%")
            found_student = True

    if not found_student:
        print("No students scored above the class average.")


def rank_students(records):
    percentages = calculate_percentages(records)
    if not percentages:
        print("No student records found.")
        return

    ranked = sorted(
        percentages.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    print("\nSTUDENT RANKINGS")
    print("-" * 45)

    current_rank = 1
    previous_percentage = None

    for index, (name, percentage) in enumerate(ranked):
        if previous_percentage is not None and percentage < previous_percentage:
            current_rank = index + 1

        print(f"{current_rank}. {name}: {percentage:.2f}%")
        previous_percentage = percentage
