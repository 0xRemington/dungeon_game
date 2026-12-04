import os
import pickle
import random

MAX_HEALTH = 100
TOTAL_ROOMS = 10
POTION_HEAL = 25
MONSTER_GOLD = 10
SAVE_FILE = "dungeon_save.dat"


def get_menu_choice(valid_choices):
    while True:
        choice = input("Enter your choice: ").strip()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please try again.")


def display_start_menu():
    print()
    print("===== DUNGEON EXPLORER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")


def create_new_game():
    while True:
        player_name = input("Enter your name: ").strip()
        if player_name != "":
            break
        print("Name cannot be empty. Please try again.")

    health = MAX_HEALTH
    gold = 0
    rooms_explored = 0
    inventory = []

    print(f"Welcome to Dungeon Explorer, {player_name}!")
    print(f"You must survive {TOTAL_ROOMS} rooms to escape!")

    return player_name, health, gold, rooms_explored, inventory


def display_main_menu(player_name, health, gold, rooms_explored):
    print()
    print("===== MAIN MENU =====")
    print(f"Player: {player_name}")
    print(f"Health: {health}")
    print(f"Gold: {gold}")
    print(f"Rooms Explored: {rooms_explored} / {TOTAL_ROOMS}")
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")


def view_inventory(inventory):
    print("\n===== INVENTORY =====")
    if len(inventory) == 0:
        print("Your inventory is empty.")
        print("Total Items: 0")
    else:
        for index, item in enumerate(inventory, start=1):
            print(f"{index}. {item}")
        print(f"Total Items: {len(inventory)}")


def use_healing_potion(health, inventory):
    if "Healing Potion" not in inventory:
        print("You do not have any Healing Potions!")
        return health

    if health >= MAX_HEALTH:
        print(f"Your health is already full ({MAX_HEALTH}). Potion not used.")
        return health

    inventory.remove("Healing Potion")
    previous_health = health
    health = min(MAX_HEALTH, health + POTION_HEAL)
    restored = health - previous_health
    remaining = inventory.count("Healing Potion")

    print("You used a Healing Potion!")
    print(f"Health restored: {restored}")
    print(f"Current Health: {health}")
    print(f"Healing Potions Remaining: {remaining}")
    return health


def handle_treasure(gold):
    found_gold = random.randint(10, 30)
    gold += found_gold
    print("You discovered a treasure chest!")
    print(f"You found {found_gold} gold!")
    print(f"Total Gold: {gold}")
    return gold


def handle_healing_potion(inventory):
    inventory.append("Healing Potion")
    print("You discovered a Healing Potion!")
    print("The potion has been added to your inventory.")


def handle_empty_room():
    print("You enter a dark, empty room.")
    print("There is nothing here.")


def explore_room(health, gold, inventory):
    print("\nYou enter the next room...")
    roll = random.randint(1, 10)

    if roll <= 4:
        print("A monster blocks your path!")
    elif roll <= 7:
        gold = handle_treasure(gold)
    elif roll <= 9:
        handle_healing_potion(inventory)
    else:
        handle_empty_room()

    return health, gold


def play_game(player_name, health, gold, rooms_explored, inventory):
    while True:
        display_main_menu(player_name, health, gold, rooms_explored)
        choice = get_menu_choice(["1", "2", "3", "4", "5"])

        if choice == "1":
            health, gold = explore_room(health, gold, inventory)
            rooms_explored += 1
        elif choice == "2":
            view_inventory(inventory)
        elif choice == "3":
            health = use_healing_potion(health, inventory)
        elif choice == "4":
            print("Saving game...")
        elif choice == "5":
            print("Returning to the starting menu...")
            return


def main():
    while True:
        display_start_menu()
        choice = get_menu_choice(["1", "2", "3"])

        if choice == "1":
            player_name, health, gold, rooms_explored, inventory = create_new_game()
            play_game(player_name, health, gold, rooms_explored, inventory)
        elif choice == "2":
            print("Load Game")
        elif choice == "3":
            print("Thanks for playing Dungeon Explorer! Goodbye.")
            break


if __name__ == "__main__":
    main()
