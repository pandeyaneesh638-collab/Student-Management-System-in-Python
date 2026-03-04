# ============================================
#        ULTRA PRO AI ASSISTANT
#      No External Library Required
# ============================================

import os
import random
import datetime
import webbrowser
import platform
import sys

# ============================================
# Global Data Storage
# ============================================

notes = []
todo_list = []
command_history = []

# ============================================
# Utility Functions
# ============================================

def header():
    print("=" * 60)
    print("        🤖 ULTRA PRO AI ASSISTANT 🤖")
    print("=" * 60)

def save_history(command):
    command_history.append(command)

def show_history():
    print("\n--- Command History ---")
    for i, cmd in enumerate(command_history):
        print(f"{i+1}. {cmd}")

# ============================================
# Time and Date
# ============================================

def tell_time():
    now = datetime.datetime.now()
    print("Current Time:", now.strftime("%H:%M:%S"))

def tell_date():
    today = datetime.date.today()
    print("Today's Date:", today)

# ============================================
# Calculator
# ============================================

def calculator():
    print("\n--- Calculator Mode ---")
    print("Type 'exit' to return")

    while True:
        expr = input("Enter calculation: ")
        if expr.lower() == "exit":
            break
        try:
            result = eval(expr)
            print("Result:", result)
        except:
            print("Invalid Expression!")

# ============================================
# Password Generator
# ============================================

def generate_password():
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*"
    length = int(input("Enter password length: "))
    password = ""
    for i in range(length):
        password += random.choice(chars)
    print("Generated Password:", password)

# ============================================
# Notes System
# ============================================

def add_note():
    note = input("Write your note: ")
    notes.append(note)
    print("Note saved successfully!")

def show_notes():
    print("\n--- Your Notes ---")
    for i, note in enumerate(notes):
        print(f"{i+1}. {note}")

# ============================================
# To-Do System
# ============================================

def add_task():
    task = input("Enter task: ")
    todo_list.append(task)
    print("Task added!")

def show_tasks():
    print("\n--- To-Do List ---")
    for i, task in enumerate(todo_list):
        print(f"{i+1}. {task}")

# ============================================
# File Handling
# ============================================

def create_file():
    filename = input("Enter file name: ")
    content = input("Enter file content: ")

    with open(filename, "w") as f:
        f.write(content)

    print("File created successfully!")

def read_file():
    filename = input("Enter file name to read: ")
    try:
        with open(filename, "r") as f:
            print("\nFile Content:\n")
            print(f.read())
    except:
        print("File not found!")

# ============================================
# Open Applications
# ============================================

def open_notepad():
    if platform.system() == "Windows":
        os.system("notepad")
    else:
        print("Notepad supported only on Windows")

def open_browser():
    webbrowser.open("https://www.google.com")

def open_youtube():
    webbrowser.open("https://www.youtube.com")

# ============================================
# Mini Chatbot
# ============================================

def chatbot():
    print("\n--- Chat Mode (type 'exit' to leave) ---")

    while True:
        msg = input("You: ").lower()

        if msg == "exit":
            break

        elif "hello" in msg:
            print("AI: Hello! How can I help you?")

        elif "your name" in msg:
            print("AI: I am Ultra Pro AI Assistant.")

        elif "how are you" in msg:
            print("AI: I am functioning perfectly!")

        elif "bye" in msg:
            print("AI: Goodbye!")
            break

        else:
            print("AI: Sorry, I don't understand that.")

# ============================================
# Joke Generator
# ============================================

def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why was the computer cold? It forgot to close Windows!",
        "Why do Python programmers wear glasses? Because they can't C!"
    ]
    print(random.choice(jokes))

# ============================================
# System Information
# ============================================

def system_info():
    print("\n--- System Information ---")
    print("System:", platform.system())
    print("Node Name:", platform.node())
    print("Release:", platform.release())
    print("Version:", platform.version())
    print("Machine:", platform.machine())
    print("Processor:", platform.processor())

# ============================================
# Search on Google
# ============================================

def google_search():
    query = input("Enter search query: ")
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)

# ============================================
# Exit Protection
# ============================================

def confirm_exit():
    choice = input("Are you sure you want to exit? (yes/no): ")
    if choice.lower() == "yes":
        print("Goodbye Aneesh 👋")
        sys.exit()
    else:
        print("Exit cancelled.")

# ============================================
# Main Menu
# ============================================

def main():
    while True:
        header()
        print("""
1. Time
2. Date
3. Calculator
4. Generate Password
5. Add Note
6. Show Notes
7. Add Task
8. Show Tasks
9. Create File
10. Read File
11. Open Notepad
12. Open Browser
13. Open YouTube
14. Chat Mode
15. Tell Joke
16. System Info
17. Google Search
18. Command History
19. Exit
        """)

        choice = input("Enter your choice: ")
        save_history(choice)

        if choice == "1":
            tell_time()
        elif choice == "2":
            tell_date()
        elif choice == "3":
            calculator()
        elif choice == "4":
            generate_password()
        elif choice == "5":
            add_note()
        elif choice == "6":
            show_notes()
        elif choice == "7":
            add_task()
        elif choice == "8":
            show_tasks()
        elif choice == "9":
            create_file()
        elif choice == "10":
            read_file()
        elif choice == "11":
            open_notepad()
        elif choice == "12":
            open_browser()
        elif choice == "13":
            open_youtube()
        elif choice == "14":
            chatbot()
        elif choice == "15":
            tell_joke()
        elif choice == "16":
            system_info()
        elif choice == "17":
            google_search()
        elif choice == "18":
            show_history()
        elif choice == "19":
            confirm_exit()
        else:
            print("Invalid choice!")

        input("\nPress Enter to continue...")

# ============================================
# Run Program
# ============================================

if __name__ == "__main__":
    main()