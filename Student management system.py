# ==========================================
# STUDENT MANAGEMENT SYSTEM
# Developed for Practice Purpose
# ==========================================

import json
import os

# File name for storing data
FILE_NAME = "students_data.json"

# Load data from file
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    else:
        return {}

# Save data to file
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Calculate percentage
def calculate_percentage(marks):
    total = sum(marks)
    return total / len(marks)

# Assign grade
def assign_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"

# Add student
def add_student(data):
    roll = input("Enter Roll Number: ")
    if roll in data:
        print("Student already exists!")
        return
    
    name = input("Enter Name: ")
    
    marks = []
    for i in range(5):
        m = float(input(f"Enter marks of subject {i+1}: "))
        marks.append(m)
    
    percentage = calculate_percentage(marks)
    grade = assign_grade(percentage)
    
    data[roll] = {
        "name": name,
        "marks": marks,
        "percentage": percentage,
        "grade": grade
    }
    
    save_data(data)
    print("Student added successfully!")

# Display all students
def display_students(data):
    if not data:
        print("No student records found.")
        return
    
    for roll, info in data.items():
        print("\n----------------------------")
        print("Roll No:", roll)
        print("Name:", info["name"])
        print("Marks:", info["marks"])
        print("Percentage:", round(info["percentage"], 2))
        print("Grade:", info["grade"])

# Search student
def search_student(data):
    roll = input("Enter Roll Number to search: ")
    if roll in data:
        info = data[roll]
        print("\nStudent Found!")
        print("Name:", info["name"])
        print("Marks:", info["marks"])
        print("Percentage:", round(info["percentage"], 2))
        print("Grade:", info["grade"])
    else:
        print("Student not found!")

# Delete student
def delete_student(data):
    roll = input("Enter Roll Number to delete: ")
    if roll in data:
        del data[roll]
        save_data(data)
        print("Student deleted successfully!")
    else:
        print("Student not found!")

# Show topper
def show_topper(data):
    if not data:
        print("No student records found.")
        return
    
    topper = max(data.items(), key=lambda x: x[1]["percentage"])
    roll, info = topper
    
    print("\n🏆 Topper Details 🏆")
    print("Roll No:", roll)
    print("Name:", info["name"])
    print("Percentage:", round(info["percentage"], 2))
    print("Grade:", info["grade"])

# Main menu
def main():
    data = load_data()
    
    while True:
        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Show Topper")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == "1":
            add_student(data)
        elif choice == "2":
            display_students(data)
        elif choice == "3":
            search_student(data)
        elif choice == "4":
            delete_student(data)
        elif choice == "5":
            show_topper(data)
        elif choice == "6":
            print("Thank You for using the system!")
            break
        else:
            print("Invalid choice! Please try again.")

# Run program
if __name__ == "__main__":
    main()