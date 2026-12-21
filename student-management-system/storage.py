import csv
from pathlib import Path

# The CSV file is stored beside this Python module, regardless of
# the directory from which the program is launched.
DATA_FILE = Path(__file__).resolve().parent / "storage.csv"


def load_records():
    """Load student records from CSV into {name: [marks]}."""
    records = {}

    if not DATA_FILE.exists():
        return records

    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)

        for row_number, row in enumerate(reader, start=1):
            if len(row) < 2:
                continue

            name = row[0].strip()

            try:
                marks = [float(value) for value in row[1:]]
            except ValueError:
                print(f"Skipping invalid CSV row {row_number}.")
                continue

            if name and marks and all(0 <= mark <= 100 for mark in marks):
                records[name] = marks
            else:
                print(f"Skipping invalid CSV row {row_number}.")

    return records


def save_records(records):
    """Replace the CSV contents with the current records."""
    temporary_file = DATA_FILE.with_suffix(".tmp")

    with temporary_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for name, marks in records.items():
            writer.writerow([name] + marks)

    # Replace the old file only after the new file has been written.
    temporary_file.replace(DATA_FILE)
