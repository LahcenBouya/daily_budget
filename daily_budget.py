import os


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def calculate_price(number_of_items, each_item_price):
    return number_of_items * each_item_price

while True:

    spending_budget = float(input("Enter your spending budget: "))
    item_to_buy = input("Enter the item you want to buy: ").lower()
    number_of_items = int(input(f"how many {item_to_buy}s do you want to buy?: "))
    each_item_price = float(input(f"Enter the price per {item_to_buy}: "))

    calculate_total = calculate_price(number_of_items, each_item_price)

    if calculate_total > spending_budget:
        print("warning: your purchase exceeds your daily budget!")
    else:
        print("Purchase successful! Enjoy your new item.")

    user_choice = input("do you want to continue?(y/n): ").lower()
    
    if user_choice == "y":
        clear_screen()
    else:
        break





    