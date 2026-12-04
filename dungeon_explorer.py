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


def play_game(player_name, health, gold, rooms_explored, inventory):
    while True:
        display_main_menu(player_name, health, gold, rooms_explored)
        choice = get_menu_choice(["1", "2", "3", "4", "5"])

        if choice == "1":
            print("Exploring next room... (added in Step 5)")
        elif choice == "2":
            print("Viewing inventory... (added in Step 4)")
        elif choice == "3":
            print("Using healing potion... (added in Step 4)")
        elif choice == "4":
            print("Saving game... (added in Step 8)")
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
            print("Load Game will be added in Step 8.")
        elif choice == "3":
            print("Thanks for playing Dungeon Explorer! Goodbye.")
            break


if __name__ == "__main__":
    main()
