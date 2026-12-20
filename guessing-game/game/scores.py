import csv
import math


def save_score(name, total_attempts, average):
    with open("scores.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name.strip(), total_attempts, average])


def read_scores():
    scores = []

    try:
        with open("scores.csv", "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                # Ignore malformed rows without preventing valid scores from loading.
                if len(row) != 3:
                    continue

                participant = row[0].strip()
                if not participant:
                    continue

                try:
                    total = int(row[1])
                    average_score = float(row[2])
                except ValueError:
                    continue

                if total < 1 or not math.isfinite(average_score) or average_score < 0:
                    continue

                scores.append((participant, total, average_score))

    except FileNotFoundError:
        pass
    except csv.Error:
        # Return the valid rows read before a malformed CSV record.
        pass

    return scores
