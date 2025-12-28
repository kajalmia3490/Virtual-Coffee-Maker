import manufactured
from datetime import datetime

def ask_mores(ask, milk_qty, water_qty, coffee_qty, sugar_qty):
    if ask == "y":
        # manufacture update
        manufactured.consumed_coffee_components["coffee"] += coffee_qty
        manufactured.consumed_coffee_components["milk"] += milk_qty
        manufactured.consumed_coffee_components["sugar"] += sugar_qty
        manufactured.consumed_coffee_components["water"] += water_qty
    elif ask == "n":
        # manufacture update
        manufactured.consumed_coffee_components["coffee"] += coffee_qty
        manufactured.consumed_coffee_components["milk"] += milk_qty
        manufactured.consumed_coffee_components["sugar"] += sugar_qty
        manufactured.consumed_coffee_components["water"] += water_qty

        # manufacture message
        print(".................................")
        print(f"Left manufactured:\
                \nCoffee Packet: {manufactured.coffee_components['coffee']-manufactured.consumed_coffee_components['coffee']}\nMilk: {manufactured.coffee_components['milk']-manufactured.consumed_coffee_components['milk']}ml\nSugar: {manufactured.coffee_components['sugar']-manufactured.consumed_coffee_components['sugar']}ml\nWater: {manufactured.coffee_components['water']-manufactured.consumed_coffee_components['water']}ml")
        print(f"Date: {datetime.today()}\n.................................")
        print("Thanks for connecting with us!") 
    else:
        print("Thanks for connecting with us!")  