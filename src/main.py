from game import (
    generate_number,
    check_guess,
    is_valid_guess,
    choose_difficulty,
)

from score import load_highscore, save_highscore

def play_game():
    settings = choose_difficulty()

    low = settings["low"]
    high = settings["high"]
    max_attempts = settings["attempts"]

    secret_number = generate_number(low, high)    
    attempts = 0
    highscore = load_highscore()

    if highscore:
        print(f"Current high score: {highscore}")


    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between {low} and {high}}.")
    print(f"You have {max_attempts} attempts.")

    while attempts < max_attempts:
        user_input = input("Enter your guess: ")

        if not is_valid_guess(user_input):
            print("Please enter a valid number.")
            continue

        guess = int(user_input)
        attempts += 1

        result = check_guess(guess, secret_number)

        if result == "too low":
            print("Too low.")
        elif result == "too high":
            print("Too high.")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            if highscore is None or attempts < highscore:
                save_highscore(attempts)
                print("New high score!")
            break

    print(f"\nGame over!  The number was {secret_number}.")

def play_again():
    while True:
        choice = input("\nPlay again? (y/n): ").lower()

        if choice in ["y", "n"]:
            return choice == "y"

        print("Invalid input.")



if __name__ == "__main__":
    while True:
        play_game()

        if not play_again():
            print("Thanks for playing!")
            break