from config import PI_DIGITS, DIFFICULTIES
from input_validation import parse_integer, is_in_range


def choose_difficulty():
    print("\nChoose difficulty:\n")

    for key, difficulty in DIFFICULTIES.items():
        print(
            f"  {key}. {difficulty['name']} "
            f"({difficulty['min_length']}-"
            f"{difficulty['max_length']} digits)"
        )

    print()

    while True:
        choice = input("Choice: ").strip()

        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]

        print("Please choose a valid difficulty.")


def get_guess():
    """Get a valid position guess."""

    while True:
        raw_guess = input("\nYour position guess: ")
        guess = parse_integer(raw_guess, allow_grouped_commas=True)

        if guess is None:
            print("Please enter a whole number (commas must group thousands correctly).")
            continue

        if is_in_range(guess, 1, PI_DIGITS):
            return guess

        print(f"Enter a number between 1 and {PI_DIGITS:,}.")
