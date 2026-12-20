import random

from input_validation import is_in_range, parse_integer, prompt_non_empty
from scores import save_score


def game():
    total_attempts = 0
    name = prompt_non_empty("Enter participant name: ")

    for _ in range(3):
        attempts = play_round()
        total_attempts += attempts

    average = total_attempts / 3

    print("Your average score is:", average)
    print("Total attempts taken:", total_attempts)

    save_score(name, total_attempts, average)


def play_round():
    attempts = 0
    sec = random.randint(1, 100)

    print("""Number guessing game
===========================================
Guess a number between 1 and 100, both numbers included.""")

    guess = None

    while guess != sec:
        raw_guess = input("Enter your guess: ")
        # Every submitted guess counts, including malformed and out-of-range input.
        attempts += 1
        guess = parse_integer(raw_guess)

        if guess is None:
            print("Please enter a whole number.")
            continue

        if not is_in_range(guess, 1, 100):
            print("Your guess must be between 1 and 100.")
            continue

        if guess < sec - 30:
            print("Your guess is much too low.")

        elif guess > sec + 30:
            print("Your guess is much too high.")

        elif guess < sec:
            print("Not quite. Your guess is low.")

        elif guess > sec:
            print("Not quite. Your guess is high.")

    print("You got it right.")
    print("No. of attempts:", attempts)
    print("*" * 50)

    return attempts
