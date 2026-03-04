import time
import random
import sys
import os

# ==============================
# Utility Functions
# ==============================

def typing_effect(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def loading_animation():
    typing_effect("Loading Love Story", 0.05)
    for i in range(5):
        print(".")
        time.sleep(0.5)
    clear_screen()

# ==============================
# Game Class
# ==============================

class LoveGame:
    def __init__(self):
        self.boy_name = ""
        self.girl_name = ""
        self.love_score = 0

    def intro(self):
        loading_animation()
        typing_effect("💖 Welcome to the Professional Love Proposal Game 💖", 0.05)
        time.sleep(1)

    def get_names(self):
        self.boy_name = input("Enter Boy Name: ")
        self.girl_name = input("Enter Girl Name: ")
        typing_effect(f"\n{self.boy_name} likes {self.girl_name} secretly... ❤️")
        time.sleep(1)

    def first_meeting(self):
        typing_effect("\nOne day, they met in the college library...")
        typing_effect(f"{self.boy_name} wants to start conversation.")
        print("\n1. Say Hello politely")
        print("2. Ignore her")
        choice = input("Choose (1/2): ")

        if choice == "1":
            typing_effect(f"{self.girl_name}: Hi {self.boy_name}! 😊")
            self.love_score += 10
        else:
            typing_effect(f"{self.girl_name} feels ignored 😢")
            self.love_score -= 5

    def second_scene(self):
        typing_effect("\nNext day, it's raining outside ☔")
        print("1. Offer umbrella")
        print("2. Walk away")
        choice = input("Choose (1/2): ")

        if choice == "1":
            typing_effect(f"{self.girl_name}: That's so sweet of you! 💕")
            self.love_score += 20
        else:
            typing_effect(f"{self.girl_name} got upset 😔")
            self.love_score -= 10

    def proposal_scene(self):
        typing_effect("\nFinal Day... Time to Propose! 💍")
        print("1. Propose confidently")
        print("2. Send message instead")
        choice = input("Choose (1/2): ")

        if choice == "1":
            self.love_score += 30
        else:
            self.love_score += 10

        self.final_result()

    def final_result(self):
        typing_effect("\nCalculating Love Result...")
        time.sleep(2)

        if self.love_score >= 40:
            typing_effect(f"🎉 {self.girl_name} said YES! Congratulations {self.boy_name}! 💖")
        elif self.love_score >= 20:
            typing_effect(f"{self.girl_name} needs more time 🙂")
        else:
            typing_effect(f"Sorry {self.boy_name}, better luck next time 💔")

        typing_effect(f"\nFinal Love Score: {self.love_score}")

    def replay(self):
        choice = input("\nDo you want to play again? (yes/no): ")
        if choice.lower() == "yes":
            self.love_score = 0
            clear_screen()
            self.start_game()
        else:
            typing_effect("Thank you for playing ❤️")

    def start_game(self):
        self.intro()
        self.get_names()
        self.first_meeting()
        self.second_scene()
        self.proposal_scene()
        self.replay()


# ==============================
# Main Program
# ==============================

if __name__ == "__main__":
    game = LoveGame()
    game.start_game()