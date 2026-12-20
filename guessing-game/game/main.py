from game import game
from input_validation import is_in_range, parse_integer
from leaderboard import board, player_history


def menu():
    while True:
        print("""What would you like to do?
1. Play the game.
2. Access leaderboard.
3. Access player history.""")

        choice = parse_integer(input("Enter your choice: "))

        if choice is None:
            print("Please enter a whole number.")
            continue

        if not is_in_range(choice, 1, 3):
            print("Invalid choice. Enter 1, 2, or 3.")
            continue

        if choice == 1:
            game()
            board()

        elif choice == 2:
            board()

        elif choice == 3:
            player_history()

        break


menu()
