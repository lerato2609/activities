import json
import os

FILE = "tasks.json"

# Load tasks from file if it exists
if os.path.exists(FILE):
    with open(FILE, "r") as f:
        tasks = json.load(f)
else:
    tasks = []

def save_tasks():
    with open(FILE, "w") as f:
        json.dump(tasks, f)

def show_tasks():
    if not tasks:
        print("No tasks yet!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            status = "[x]" if task["done"] else "[ ]"
            print(f"{i}. {status} {task['text']}")
    print()

def add_task():
    text = input("Enter new task: ").strip()
    if text:
        tasks.append({"text": text, "done": False})
        save_tasks()
        print("Task added!\n")

def toggle_task():
    show_tasks()
    try:
        n = int(input("Enter task number to toggle done: "))
        if 1 <= n <= len(tasks):
            tasks[n-1]["done"] = not tasks[n-1]["done"]
            save_tasks()
            print("Task updated!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a number.\n")

def delete_task():
    show_tasks()
    try:
        n = int(input("Enter task number to delete: "))
        if 1 <= n <= len(tasks):
            removed = tasks.pop(n-1)
            save_tasks()
            print(f"Removed task: {removed['text']}\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a number.\n")

def menu():
    while True:
        print("1. Show tasks")
        print("2. Add task")
        print("3. Toggle done/undone")
        print("4. Delete task")
        print("5. Quit")
        choice = input("Choose an option: ").strip()
        print()
        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            toggle_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice!\n")

menu()