import random
import os
from day11_art import logo
def cls():
    os.system('cls' if os.name=='nt' else 'clear')
def deal_card():
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    card = random.choice(cards)
    return card

def compare(u_score,c_score):
    if u_score == c_score:
        return "It's a Draw"
    elif u_score == 0:
        return "You Won,You have Blackjack"
    elif c_score==0:
        return "Lose,opponent has Blackjack"
    elif u_score >21:
        return "You went over.You Lose"
    elif c_score > 21:
        return "Opponent went over.You Won"
    elif u_score > c_score:
        return "You Won"
    else:
        return "You Lose"

def play_game():
    print(logo)
    user_cards = []
    computer_cards = []
    computer_score = -1
    user_score = -1
    def calculate_score(cards):
        if sum(cards)==21 and len(cards)==2:
            return 0
        if 11 in cards and sum(cards)>21:
            cards.remove(11)
            cards.append(1)
        return sum(cards)
    for _ in range(2):
        #import pdb;pdb.set_trace()
        user_cards.append(deal_card())
        computer_cards.append(deal_card())
    is_game_over = False
    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Your cards : {user_cards},current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score==0 or user_score>21:
            is_game_over = True
        else:
            user_should_deal = input("Type 'y' to get another card,type 'n' to pass")
            if user_should_deal=="y":
                user_cards.append(deal_card())

            else:
                is_game_over = True
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)
    print(f"Your final hand:{user_cards},final score : {user_score}")
    print(f"Computer final hand:{computer_cards},final score : {computer_score}")
    print(compare(user_score,computer_score))

while input("Do you wanna play a game of Blackjack? Type 'y' or 'n': ") == 'y':
    #print("\n"*20)
    cls()
    play_game()
    
