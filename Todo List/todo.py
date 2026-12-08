import json
import os

tasksFile = "Todo List/tasks.json"

# Load tasks from JSON file

def loadTasks():
    if not os.path.exists(tasksFile):
        return []
    with open(tasksFile, "r", encoding="utf-8") as file:
        return json.load(file)

# Save current list of tasks to JSON file

def saveTasks(tasks):
    with open (tasksFile, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)

# Display all tasks with their status and number

def viewTasks(tasks):
    if not tasks:
        print("\nYour todo list is empty!")
        return

    print("\n--- Your Todo List ---")
    for index, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"{index}. [{status}] {task['title']}")

# Prompt user for new task and save it

def addTask(tasks):
    title = input("Enter the Task: ").strip()
    if not title:
        print("Task cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    saveTasks(tasks)
    print(f"Added: '{title}'")

# Mark a specific task as completed

def markDone(tasks):
    viewTasks(tasks)
    if not tasks:
        return
    try:
        taskNum = int(input("\nEnter the task number to mark as done: "))
        if 1 <= taskNum <= len(tasks):
            tasks[taskNum - 1]["done"] = True
            saveTasks(tasks)
            print(f"Marked '{tasks[taskNum - 1]['title']}' as done!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# Delete a specific task from the list

def deleteTask(tasks):
    viewTasks(tasks)
    if not tasks:
        return
    try:
        taskNum = int(input("\nEnter the task number to delete: "))
        if 1 <= taskNum <= len(tasks):
            removed = tasks.pop(taskNum - 1)
            saveTasks(tasks)
            print(f"Deleted: '{removed['title']}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    tasks = loadTasks()

    while True:
        print("\n=== Todo Menu")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Mark task as done")
        print("4. Delete a task")
        print("5. Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            viewTasks(tasks)
        elif choice == "2":
            addTask(tasks)
        elif choice == "3":
            markDone(tasks)
        elif choice == "4":
            deleteTask(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")
if __name__ == "__main__":
    main()