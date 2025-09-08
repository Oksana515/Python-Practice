# Here is a guessing game. We have here:
# ✔️ difficulty levels
# ✔️ replay option
# ✔️ personalized player name
# ✔️ hints with tell_distance
# ✔️ highscore saved to a file

def tell_distance(num1, num2):
    distance = abs(num1 - num2)
    if distance <= 2:
        print('Very close!')
    elif distance >= 5:
        print('Far off!')

import random

replay = 'y'
min_attempts = 7
player_name = input('Hello! What is your name? ')

while replay == 'y':
    while True:
        difficulty_level = input("Choose a difficulty level (1, 2 or 3): ")
        if difficulty_level.isdigit() and 1 <= int(difficulty_level) <= 3:
            break
        else:
            print("Please enter a valid difficulty level.")

    settings = {
        1: {"range": 10, "attempts": 7},
        2: {"range": 20, "attempts": 5},
        3: {"range": 50, "attempts": 4},
    }
    level = int(difficulty_level)
    max_number = settings[level]["range"]
    max_attempts = settings[level]["attempts"]

    secret_number = random.randint(1, max_number)
    print(f"I'm thinking of a number between 1 and {max_number}.")

    attempts = 0

    while True:
        guess = input(f'Take a guess (you have {max_attempts - attempts} attempts remained): ')

        # Validate input
        if not guess.isdigit():
            print("Please enter a valid number.")
            continue

        guess = int(guess)

        if not (1 <= guess <= max_number):
            print(f"Please enter a number between 1 and {max_number}.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low!")
            tell_distance(secret_number, guess)
        elif guess > secret_number:
            print("Too high!")
            tell_distance(guess, secret_number)
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            if attempts < min_attempts:
                min_attempts = attempts
                with open("score.txt", "w") as file:
                    file.write(str(min_attempts))
            with open("score.txt", "r") as file:
                print('Highscore: ', file.read())
            break

        if attempts == max_attempts:
            print(f'Your attempts expired. The secret number is {secret_number}')
            break

    while True:
        replay = input(f'It was nice to play with you, {player_name}! Do you want to play again? (y/n): ').lower()
        if replay in ["y", "n"]:
            break
        else:
            print("Please enter 'y' or 'n'.")




