import random

from settings import DIFFICULTIES


def choose_difficulty():
    print("\nChoose difficulty:")
    print("easy")
    print("medium")
    print("hard")

    while True:
        choice = input("Difficulty: ").lower()

        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]

        print("Invalid difficulty.")

def generate_number(low=1, high=100):
    return random.randint(low, high)

def check_guess(guess, secret_number):
    if guess < secret_number:
        return "too low"
    elif guess > secret_number:
        return "too high"
    else:
        return "correct"
    
def is_valid_guess(value):
    try:
        int(value)
        return True
    except ValueError:
        return False
    
