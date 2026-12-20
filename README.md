# Number Guessing Game

A beginner-friendly command-line Number Guessing Game written in Python 3. The computer randomly picks a secret number between `1` and `100`, and your goal is to guess it before you run out of attempts.

## Features

- Random secret number generation between `1` and `100`
- Three selectable difficulty levels
- Clear `"Too high!"` and `"Too low!"` feedback after each guess
- Attempt counter showing attempts remaining during play and total attempts used upon winning
- Secret number revealed when all attempts are used
- Input validation that rejects letters, empty/whitespace input, decimal values, and out-of-range numbers without costing an attempt
- Replay option after every round
- Clean exit options from the difficulty menu and after each round
- No external libraries required (uses Python's built-in `random` module)

## Difficulty Levels

| Option | Difficulty | Attempts Allowed |
| --- | --- | --- |
| `1` | Easy | 10 |
| `2` | Medium | 7 |
| `3` | Hard | 5 |
| `4` | Exit Game | — |

## Python Concepts Used

- Variables and data types (`int`, `str`, `bool`, `tuple`)
- Input and output (`input()`, `print()`)
- Type conversion (`int()`)
- Conditional statements (`if`, `elif`, `else`)
- `while` loops
- Functions and return values
- Standard library module (`random.randint`)
- Exception handling (`try` / `except ValueError`)
- String formatting (f-strings)

## Installation

1. Make sure **Python 3** is installed:
   ```bash
   python3 --version
   ```
2. Clone or download this repository and navigate into the project folder:
   ```bash
   cd number-guessing-game
   ```

No extra packages need to be installed.

## How to Run

Start the game from your terminal:

```bash
python3 main.py
```

## Sample Output

```text
====================================
       NUMBER GUESSING GAME
====================================

Welcome, Player!

How to play:
- I will pick a secret number between 1 and 100.
- Choose a difficulty level to set your number of attempts.
- After each guess, I will tell you if it is too high or too low.
- Invalid inputs (letters, empty input, out-of-range numbers) do not
  count as attempts.

Select Difficulty:
1. Easy   (10 attempts)
2. Medium (7 attempts)
3. Hard   (5 attempts)
4. Exit Game

Enter your choice: 1

====================================
Difficulty: Easy (10 attempts)
Guess a number between 1 and 100:
====================================

Your guess: 50

Too high! Try a smaller number.
Attempts remaining: 9

Your guess: 25

Too low! Try a larger number.
Attempts remaining: 8

Your guess: 37

Congratulations! You guessed the number!
The secret number was 37.
You won in 3 attempts.

Would you like to play again? (y/n): n

Thanks for playing! Goodbye.
```

## Future Improvements

- Track high scores (fewest attempts per difficulty) during a session or in a file
- Add a warm/cold hint mode based on how close the guess is
- Let the player choose a custom number range (for example, `1` to `500`)
- Add a guess history list so players can see their previous guesses
- Build a simple GUI version using Tkinter

