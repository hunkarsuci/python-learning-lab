"""Practice separating game logic from interactive input."""

import random


def run_guess(guess, answer):
    if not 1 <= guess <= 10:
        print("Enter a number between 1 and 10.")
        return False
    if guess == answer:
        print("You guessed it!")
        return True
    return False


if __name__ == "__main__":
    answer = random.randint(1, 10)
    while True:
        try:
            guess = int(input("Guess a number between 1 and 10: "))
            if run_guess(guess, answer):
                break
        except ValueError:
            print("Please enter a number.")
