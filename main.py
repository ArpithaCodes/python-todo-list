
import json

# Load tasks from JSON file
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Warning: Invalid JSON file. Starting with an empty list.")
        return []


# Save tasks into JSON file
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)


# Load existing tasks
tasks = load_tasks()


# Add Task
def add_task():
    task = input("Enter your task: ").strip()

    if not task:
        print("Task cannot be empty!")
        return

    tasks.append({
        "name": task,
        "completed": False
    })

    save_tasks()
    print("Task added successfully!")


# View All Tasks
def view_tasks():
    if not tasks:
        print("No tasks available!")

    else:
        print("\n========== YOUR TASKS ==========")

        for index, task in enumerate(tasks):
            if task["completed"]:
                status = "Completed"
            else:
                status = "Pending"

            print(index + 1, ".", task["name"], "-", status)


# Delete Task
def delete_task():
    if not tasks:
        print("No tasks available!")
        return

    view_tasks()

    try:
        choice = int(input("Enter task number to delete: "))

        if choice < 1 or choice > len(tasks):
            print("Invalid task number!")

        else:
            tasks.pop(choice - 1)
            save_tasks()
            print("Task deleted successfully!")

    except ValueError:
        print("Please enter a valid number!")


# Mark Task as Completed
def complete_task():
    if not tasks:
        print("No tasks available!")
        return

    view_tasks()

    try:
        choice = int(input("Enter task number to complete: "))

        if choice < 1 or choice > len(tasks):
            print("Invalid task number!")

        elif tasks[choice - 1]["completed"]:
            print("Task is already completed!")

        else:
            tasks[choice - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed!")

    except ValueError:
        print("Please enter a valid number!")


# View Pending Tasks
def view_pending_tasks():
    pending_tasks = []

    for task in tasks:
        if not task["completed"]:
            pending_tasks.append(task)

    if not pending_tasks:
        print("No pending tasks!")

    else:
        print("\n========== PENDING TASKS ==========")

        for index, task in enumerate(pending_tasks):
            print(index + 1, ".", task["name"])


# Main Menu
while True:

    print("\n================================")
    print("       TO-DO LIST APPLICATION")
    print("================================")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Completed")
    print("5. View Pending Tasks")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        delete_task()

    elif choice == "4":
        complete_task()

    elif choice == "5":
        view_pending_tasks()

    elif choice == "6":
        print("Thank you for using To-Do List Application!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")
