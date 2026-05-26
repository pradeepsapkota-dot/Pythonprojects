tasks = []
tasks.append({"title" :"Studying Python", "completed": True})
tasks.append({"title" : "Exercise", "completed": True})
def add_task():
    new_task= input("Enter task: ")
    complete_new = False
    task_dict = {"title": new_task , "completed": complete_new}
    tasks.append(task_dict)
    print(f"Added task: {new_task}")
    input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
def view_task():
    if not tasks:
        print("No tasks found")
        input("Press Enter to continue...") # <-- Pause the program until the user presses Ente
    for i,task in enumerate (tasks,start = 1):
        status = "✅" if task ["completed"] else "❌"
        print(f"{i}. {task['title']} [{status}]")
    input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
def complete_task():
    if not tasks:
        print("No task to complete")
        input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
        return
    
        
    view_task()
    try:
        task_comp =int(input("Enter a task number to mark the task completed: "))
        if 1 <= task_comp <= len(tasks):
            tasks[task_comp - 1]["completed"] = True
            print(f"Task '{tasks[task_comp -1]['title']}' marked as complete ✅")
            input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
        else:
            print("Invalid task number.")
            input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
    except ValueError:
        print("Enter a valid number.")
        input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
def delete_task():
    if not tasks:
        print("There is no task to delete")
        input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
        return
    view_task()
    try:
        deleted_tasks = int(input("Enter a task number to delete the task: "))
        if 1 <= deleted_tasks <= len(tasks):
            deleted_title = tasks[deleted_tasks -1]['title']
            tasks.pop(deleted_tasks - 1)
            print(f"'{deleted_title}' was deleted ✅")
            input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
        else:
            print("Invalid task number.")
            input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
    except ValueError:
        print("Enter a valid number.")
        input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
def show_menu():
    print("\nTask Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
while True:
    show_menu()
    choice = input("Enter your choice: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_task()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting Task Manager. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
        input("Press Enter to continue...") # <-- Pause the program until the user presses Enter
