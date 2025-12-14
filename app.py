import json
import os

DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def add_task(task):
    data = load_data()
    data.append(task)
    save_data(data)
    print("✅ Task added")

def list_tasks():
    data = load_data()
    if not data:
        print("No tasks found")
        return
    for i, task in enumerate(data, 1):
        print(f"{i}. {task}")

def main():
    print("Simple CLI App")
    print("1. Add Task")
    print("2. List Tasks")

    choice = input("Choose option: ")

    if choice == "1":
        task = input("Enter task: ")
        add_task(task)
    elif choice == "2":
        list_tasks()
    else:
        print("Invalid option")

if __name__ == "__main__":
    main()
