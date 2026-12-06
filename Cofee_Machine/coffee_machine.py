from menu import MENU,resources,profit


def resources_suffient(drink_ingredients):
    for item in drink_ingredients:
        if drink_ingredients[item]>resources[item]:
            print(f"Sorry there is not enough {item}")
            return False
        return True
def coins():
    print('please insert the coins')
    total =  float(input('How many quarters?: ')) *0.25
    total += float(input('How many dimes?: ')) * 0.10
    total += float(input('How many nickels?: ')) * 0.05
    total += float(input('How many pennies?: ')) * 0.01
    return total
def transaction_successful(price,payment):
    global profit
    if payment >= price:
        change = round(payment - price,2)
        profit += price
        print(f'Here is  ${change} in change')
        return True
    else:
        print("Sorry there is not enough Money.Money refunded")
        return False

def make_coffee(drink_name,order_ingredients):
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print('Here is your coffee.Enjoy!')
    return

is_on = True

while is_on:
    coffee_type = input("What would you like?(espresso/latte/cappuccino): ").lower()
    if coffee_type == 'off':
        is_on = False
    elif coffee_type == "report":
        print(f"Water: {resources['water']}")
        print(f"milk: {resources['milk']}")
        print(f"coffee: {resources['coffee']}")
        print(f"Money: ${profit}")
    elif coffee_type not in MENU.keys():
        print("Invalid input!")
        is_on = True
    else:
        ingredients = MENU[coffee_type]['ingredients']
        if resources_suffient(ingredients):
              paid = coins()
              if transaction_successful(MENU[coffee_type]['cost'],paid):
                  make_coffee(coffee_type,ingredients)





