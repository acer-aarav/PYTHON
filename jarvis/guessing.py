import random


def number():
    number = random.randint(1, 100)
    attempts = 7

    print("Welcome to number guessing")
    print("You have to select a number between 1 and 100")

    while attempts > 0:
        print(f"You have {attempts} attempts.")
        guess = int(input("Enter your guess: "))

        if guess == number:
            print("You win! You guessed correctly.")
            break
        elif guess > number:
            print("Guess too high, try a smaller number.")
        else:
            print("Guess too low, try a larger number.")

        attempts -= 1

        print(f"attempt remains{attempts}")
    else:
        print("\n game over")
        print(f"correct number{number}.")
number()