import random
from data_list import data
from art import logo,vs

def get_item(data_list):
  return random.choice(data_list)
  
def get_newitem(n):
   new_item = get_item(data)
   if new_item == n:
       return get_item(data)
   else:
       return new_item

def print_item(a):
    return f"{a['name']},{a['description']},from {a['country']}"

def display(a,b,score=None,clear=False):
    if clear:
        print("\n"*10)
    print(logo)
    print(f"Compare A : {print_item(a)}")
    print(vs)
    print(f"Against B : {print_item(b)}")


def compare(num1,num2):
    if num1['follower_count']>num2['follower_count']:
        return "A"
    else:
        return "B"

def game():
    score = 0
    game_over = False
    a = get_item(data)
    b = get_newitem(a)
    display(a,b)
    while not game_over:
        comp = compare(a,b)
        ask = input("Who has more followers? Type 'A' or 'B': ").upper()
        if ask == comp:
            print("Correct Guess!")
            score += 1
            a=b
            b=get_newitem(a)
            display(a,b,score,True)
        else:
            print(f"Sorry,that's wrong. Final score: {score}")
            game_over = True



game()


