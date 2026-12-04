import random
from day12_art import logo
EASY_LEVEL = 10
HARD_LEVEL = 5

def compare(guess_number,number,turns):
    if guess_number == number:
        print(f"You Got it.The number is {number}")
        return
    elif guess_number > number:
        print( "Too high")
        return turns-1
    else:
        print( "Too low")
        return turns-1

def set_difficulty():
    level = input("Choose a difficulty.Type 'easy' or 'hard': ")
    if level == "easy":
        turns = EASY_LEVEL
        return turns

    else:
        turns = HARD_LEVEL
        return turns
def game():
    print("Welcomie to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100 \n")
    print(logo)
    number = random.randint(1,100)
    turns = set_difficulty()
    while turns != 0:
        print(f"You have {turns} attempts to guess the number")
        guess = int(input("Guess the number: "))
        turns = compare(guess,number,turns)
        if turns==0:
            print(f"Game over.The number is {number}")
            break
        else:
            print("Guess again")

game()

