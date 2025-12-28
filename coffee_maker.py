import time
import choice_coffee
import ask_more_user
from datetime import datetime

def coffee(user_input):
    while True:
        milk_qty = int(input("Enter the milk quantity (20-50)ml: "))
        while milk_qty < 20 or milk_qty > 50:
            print("Invalid Quantity!")
            milk_qty = int(input("Enter the milk quantity (20-50)ml: "))
                
        water_qty = int(input("Enter the water quantity (20-50)ml: "))
        while water_qty < 20 or water_qty > 50:
            print("Invalid Quantity!")
            water_qty = int(input("Enter the water quantity (20-50)ml: "))

        coffee_qty = int(input("Enter the coffee packet (1-2): "))
        while coffee_qty < 1 or coffee_qty > 50:
            print("Invalid Quantity!")
            coffee_qty = int(input("Enter the coffee packet (1-2): "))
        
        sugar_qty = int(input("Enter the sugar quantity (0 - 15)gm: "))
        while sugar_qty < 0 or sugar_qty > 15:
            print("Invalid Quantity!")
            sugar_qty = int(input("Enter the sugar quantity (0 - 15)gm: "))

        time.sleep(1)
        print("Water Heating...")
        time.sleep(2)
        print("Mixing...")
        time.sleep(3) 
        print(f"Your {choice_coffee.choice_coffee(user_input)} is ready ☕\nDate: {datetime.today()} \nThank you!")
        
        # ask more to customer            
        ask_more = input("Do you need more coffee? y/n: ").lower()
        ask_more_user.ask_mores(ask_more, milk_qty, water_qty, coffee_qty, sugar_qty)
        if ask_more == "y":
            ask_more_user.ask_mores(ask_more, milk_qty, water_qty, coffee_qty, sugar_qty)
        else:
            break


    
