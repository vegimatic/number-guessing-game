from game import generate_number, check_guess, is_valid_guess


def play_game():
    secret_number = generate_number(1, 100)
    attempts = 0

    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    while True:
        user_input = input("Enter your guess: ")

        if not is_valid_guess(user_input):
            print("Please enter a valid number.")
            continue

        guess = int(user_input)
        attempts += 1

        result = check_guess(guess, secret_number)

        if result == "too low":
            print("Too low. Try again.")
        elif result == "too high":
            print("Too high. Try again.")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break


if __name__ == "__main__":
    play_game()