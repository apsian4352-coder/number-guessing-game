"""Number Guessing Game - A beginner-friendly CLI game in Python 3."""

import random

# Game configuration constants
MIN_NUMBER = 1
MAX_NUMBER = 100
EASY_ATTEMPTS = 10
MEDIUM_ATTEMPTS = 7
HARD_ATTEMPTS = 5
SEPARATOR = "=" * 36


def display_welcome():
    """Display the game banner, welcome message, and instructions."""
    print(SEPARATOR)
    print("       NUMBER GUESSING GAME")
    print(SEPARATOR)
    print("\nWelcome, Player!")
    print("\nHow to play:")
    print(f"- I will pick a secret number between {MIN_NUMBER} and {MAX_NUMBER}.")
    print("- Choose a difficulty level to set your number of attempts.")
    print("- After each guess, I will tell you if it is too high or too low.")
    print("- Invalid inputs (letters, empty input, out-of-range numbers) do not")
    print("  count as attempts.\n")


def select_difficulty():
    """Ask the player to choose a difficulty level or exit the game.

    Returns:
        A tuple of (difficulty_name, max_attempts), or (None, None) to exit.
    """
    while True:
        print("Select Difficulty:")
        print(f"1. Easy   ({EASY_ATTEMPTS} attempts)")
        print(f"2. Medium ({MEDIUM_ATTEMPTS} attempts)")
        print(f"3. Hard   ({HARD_ATTEMPTS} attempts)")
        print("4. Exit Game")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            return "Easy", EASY_ATTEMPTS
        elif choice == "2":
            return "Medium", MEDIUM_ATTEMPTS
        elif choice == "3":
            return "Hard", HARD_ATTEMPTS
        elif choice == "4":
            return None, None
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.\n")


def get_valid_guess():
    """Prompt the player until a valid integer between MIN_NUMBER and MAX_NUMBER is entered."""
    while True:
        raw_input = input("Your guess: ").strip()

        if raw_input == "":
            print(f"Input cannot be empty. Please enter a number between {MIN_NUMBER} and {MAX_NUMBER}.\n")
            continue

        try:
            guess = int(raw_input)
        except ValueError:
            print(f"Invalid input. Please enter a whole number between {MIN_NUMBER} and {MAX_NUMBER}.\n")
            continue

        if guess < MIN_NUMBER or guess > MAX_NUMBER:
            print(f"Out of range! Please enter a number between {MIN_NUMBER} and {MAX_NUMBER}.\n")
            continue

        return guess


def play_round(difficulty_name, max_attempts):
    """Run one complete round of the Number Guessing Game."""
    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts_used = 0

    print(f"\n{SEPARATOR}")
    print(f"Difficulty: {difficulty_name} ({max_attempts} attempts)")
    print(f"Guess a number between {MIN_NUMBER} and {MAX_NUMBER}:")
    print(f"{SEPARATOR}\n")

    while attempts_used < max_attempts:
        guess = get_valid_guess()
        attempts_used += 1
        attempts_remaining = max_attempts - attempts_used

        if guess == secret_number:
            attempt_word = "attempt" if attempts_used == 1 else "attempts"
            print("\nCongratulations! You guessed the number!")
            print(f"The secret number was {secret_number}.")
            print(f"You won in {attempts_used} {attempt_word}.\n")
            return

        if guess > secret_number:
            print("\nToo high! Try a smaller number.")
        else:
            print("\nToo low! Try a larger number.")

        if attempts_remaining > 0:
            print(f"Attempts remaining: {attempts_remaining}\n")

    # If the loop finishes without returning, the player used all attempts.
    print("\nGame over! You have run out of attempts.")
    print(f"The secret number was {secret_number}. Better luck next time!\n")


def ask_play_again():
    """Ask whether the player wants to play another round."""
    while True:
        answer = input("Would you like to play again? (y/n): ").strip().lower()

        if answer in ("y", "yes"):
            print()
            return True
        elif answer in ("n", "no"):
            return False
        else:
            print("Invalid input. Please enter 'y' for yes or 'n' for no.\n")


def main():
    """Run the main game loop."""
    display_welcome()

    while True:
        difficulty_name, max_attempts = select_difficulty()

        if difficulty_name is None:
            print("\nThanks for playing! Goodbye.")
            break

        play_round(difficulty_name, max_attempts)

        if not ask_play_again():
            print("\nThanks for playing! Goodbye.")
            break


if __name__ == "__main__":
    main()

