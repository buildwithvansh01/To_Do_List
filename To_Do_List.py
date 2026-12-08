print("   To-Do List App   ")
# All tasks are stored in this list.
tasks = []
def show_menu():
    print("\n--- MENU ---")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Mark a task as completed")
    print("4. Delete a task")
    print("5. Exit")

def add_task():
    title = input("Enter the task: ").strip()
    if title == "":
        print("Task cannot be empty!")
    else:
        tasks.append({"title": title, "done": False})
        print("Task added!")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks yet.")
        return
    print("\nYour tasks:")
    for i in range(len(tasks)):
        if tasks[i]["done"]:
            status = "[X]"
        else:
            status = "[ ]"
        print(f"{i + 1}. {status} {tasks[i]['title']}")

def complete_task():
    if len(tasks) == 0:
        print("No tasks to complete.")
        return
    view_tasks()
    try:
        number = int(input("Enter the task number to mark as completed: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    if len(tasks) == 0:
        print("No tasks to delete.")
        return
    view_tasks()
    try:
        number = int(input("Enter the task number to delete: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"Deleted: {removed['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# Main loop - runs until the user chooses Exit
while True:
    show_menu()
    choice = input("Choose an option (1-5): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Goodbye! Stay productive.")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 5.")