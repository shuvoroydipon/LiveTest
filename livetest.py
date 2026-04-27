import json
import os

FILE_NAME = "tasks.json"
tasks = []


# Load tasks from file
def load_tasks():
    global tasks
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                tasks = json.load(file)
        except:
            tasks = []
    else:
        tasks = []


# Save tasks to file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Add task
def add_task():
    title = input("Enter task title: ")
    description = input("Enter description: ")
    
    while True:
        priority = input("Enter priority (High/Medium/Low): ").capitalize()
        if priority in ["High", "Medium", "Low"]:
            break
        else:
            print("Invalid priority! Try again.")
    
    task = {
        "title": title,
        "description": description,
        "priority": priority
    }
    
    tasks.append(task)
    save_tasks()
    print("Task added & saved successfully!\n")


# View tasks
def view_tasks():
    if not tasks:
        print("No tasks available.\n")
        return
    
    print("\n--- Task List ---")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task['title']} - {task['description']} [{task['priority']} Priority]")
    print()


# Delete task
def delete_task():
    view_tasks()
    
    if not tasks:
        return
    
    try:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            save_tasks()
            print("Task deleted successfully!\n")
        else:
            print("Invalid task number!\n")
    except ValueError:
        print("Please enter a valid number!\n")


# Update priority
def update_priority():
    view_tasks()
    
    if not tasks:
        return
    
    try:
        num = int(input("Enter task number to update priority: "))
        if 1 <= num <= len(tasks):
            
            while True:
                new_priority = input("Enter new priority (High/Medium/Low): ").capitalize()
                if new_priority in ["High", "Medium", "Low"]:
                    break
                else:
                    print("Invalid priority! Try again.")
            
            tasks[num - 1]["priority"] = new_priority
            save_tasks()
            print("Task priority updated successfully!\n")
        else:
            print("Invalid task number!\n")
    except ValueError:
        print("Please enter a valid number!\n")


# Main program
load_tasks()  # load data at start

while True:
    print("===== Task Tracker =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Update Task Priority")
    print("5. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        update_priority()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Try again.\n")