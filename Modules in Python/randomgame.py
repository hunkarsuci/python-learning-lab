"""An interactive number guessing game."""

from random import randint


def main():
    answer = randint(1, 10)
    while True:
        try:
            guess = int(input("Guess a number between 1 and 10: "))
        except ValueError:
            print("Please enter a number.")
            continue

        if not 1 <= guess <= 10:
            print("Enter a number between 1 and 10.")
        elif guess == answer:
            print("You guessed it!")
            break
        elif guess < answer:
            print("Try a higher number.")
        else:
            print("Try a lower number.")


if __name__ == "__main__":
    main()
