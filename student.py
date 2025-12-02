import json

# File to store student data
FILE_NAME = "student_grades.json"

# Load data from file if it exists
try:
    with open(FILE_NAME, "r") as file:
        students = json.load(file)
except FileNotFoundError:
    students = {}

def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file)
    print("Data saved successfully.")

def add_student(name):
    if name not in students:
        students[name] = []
        print(f"Student {name} added.")
        save_data()
    else:
        print(f"{name} is already in the tracker.")

def add_score(name, score):
    if name in students:
        students