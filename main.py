from art import logo
import random


#The number guessing project
#Have the user ask for the difficulty level
#Choose a random number from 1 to 100
#Check for the correct number
TURNS_EASY = 10
TURNS_HARD = 10


def check_answer(guess, answer, number_of_guesses):
    if guess < answer:
        print("Too low")
        return number_of_guesses - 1
    elif guess > answer:
        print("Too high")
        return number_of_guesses - 1
    else:
        print(f"{guess} is correct")

def set_difficulty():
    difficulty = input("Choose a difficulty (easy, hard): ")
    if difficulty == "easy":
        return TURNS_EASY
    else:
        return TURNS_HARD


def play_game():
    print(logo)
    print("Welcome to Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    difficulty = set_difficulty()

    chosen_number = random.randint(1, 100)

    guess = 0
    while guess != chosen_number:
        print(f"You have {difficulty} turns left.")
        guess = int(input("Guess a number between 1 and 100: "))
        difficulty = check_answer(guess, chosen_number, difficulty)
        if difficulty == 0:
            print("You have no guesses left.")
            return
        elif guess!= chosen_number:
            print("Try Again")

play_game()






