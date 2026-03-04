"""
=====================================
        CYBER WAR - PRO EDITION
        Professional Console Game
        No External Library Needed
=====================================
"""

import random
import time
import os

# ================== GAME SETTINGS ==================
player_health = 100
enemy_health = 100
score = 0
level = 1
inventory = {"Medkit": 2, "Shield": 1}
game_running = True


# ================== FUNCTIONS ==================
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def slow_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def show_status():
    print("\n-------------------------------")
    print(f"Level: {level}")
    print(f"Your Health: {player_health}")
    print(f"Enemy Health: {enemy_health}")
    print(f"Score: {score}")
    print(f"Inventory: {inventory}")
    print("-------------------------------\n")


def player_attack():
    global enemy_health, score
    damage = random.randint(10, 25)
    enemy_health -= damage
    slow_print(f"You attacked and caused {damage} damage!")
    if enemy_health <= 0:
        slow_print("Enemy Defeated!")
        score += 50


def enemy_attack():
    global player_health
    damage = random.randint(5, 20)
    player_health -= damage
    slow_print(f"Enemy attacked and caused {damage} damage!")


def use_item():
    global player_health
    print("\n1. Medkit (+30 Health)")
    print("2. Shield (Block next attack)")
    choice = input("Choose item: ")

    if choice == "1" and inventory["Medkit"] > 0:
        player_health += 30
        inventory["Medkit"] -= 1
        slow_print("You used Medkit! +30 Health")
    elif choice == "2" and inventory["Shield"] > 0:
        inventory["Shield"] -= 1
        slow_print("Shield activated! Next enemy attack blocked.")
    else:
        slow_print("Invalid or no item left!")


def next_level():
    global level, enemy_health
    level += 1
    enemy_health = 100 + (level * 20)
    slow_print(f"\n🔥 Welcome to Level {level} 🔥")


def save_high_score():
    with open("highscore.txt", "a") as f:
        f.write(f"Score: {score} | Level: {level}\n")


# ================== INTRO ==================
clear()
slow_print("WELCOME TO CYBER WAR - PRO EDITION", 0.05)
slow_print("You must survive against cyber enemies...\n")

# ================== MAIN GAME LOOP ==================
while game_running:

    show_status()

    print("1. Attack")
    print("2. Use Item")
    print("3. Exit Game")

    choice = input("Choose your action: ")

    if choice == "1":
        player_attack()
        time.sleep(1)

        if enemy_health > 0:
            enemy_attack()

    elif choice == "2":
        use_item()

    elif choice == "3":
        slow_print("Exiting Game...")
        break

    else:
        slow_print("Invalid choice!")

    if player_health <= 0:
        slow_print("\n💀 GAME OVER 💀")
        save_high_score()
        game_running = False

    if enemy_health <= 0:
        next_level()

    time.sleep(1)

slow_print(f"\nFinal Score: {score}")
slow_print("Thanks for playing!")