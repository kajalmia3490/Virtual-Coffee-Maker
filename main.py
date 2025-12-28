import coffee_maker

# type of coffee: black, milk, cappuccino, espresso
print("Welcome To Coffee Maker")
print("........................")
type_of_coffees = ["Black Coffee", "Milk Coffee", "Cappuccino", "Espresso"]

# user choice
print(f"Menu: {type_of_coffees}, \nEnter the first letter of Menu.")
user_choice = input("Which one you need? (b/m/c/e): ").lower()

# coffee function
coffee_maker.coffee(user_choice)