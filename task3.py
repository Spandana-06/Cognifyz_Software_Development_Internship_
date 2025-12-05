# Task 3: Simple Task Manager (CRUD Application)

# class to store task details
class Task:
    def __init__(self, title, description, priority="Medium", status="Pending"):
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status

    def __str__(self):
        return f"{self.title} | {self.description} | Priority: {self.priority} | Status: {self.status}"


# list to store all task objects
tasks = []


# create a new task
def create_task():
    print("\n--- Add New Task ---")
    title = input("Enter task title: ")
    description = input("Enter task description: ")

    priority = input("Priority (Low / Medium / High): ").capitalize()
    if priority not in ["Low", "Medium", "High"]:
        priority = "Medium"

    new_task = Task(title, description, priority)
    tasks.append(new_task)
    print("Task added successfully!\n")


# read all tasks
def view_tasks():
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.\n")
        return

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print()


# update a task
def update_task():
    print("\n--- Update Task ---")
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to update: "))
        if 1 <= number <= len(tasks):
            task = tasks[number - 1]

            print("Leave blank if you don’t want to change a field.")

            new_title = input(f"New title (current: {task.title}): ")
            new_description = input(f"New description (current: {task.description}): ")

            new_priority = input(f"New priority (Low/Medium/High) (current: {task.priority}): ").capitalize()
            new_status = input(f"New status (Pending/Completed) (current: {task.status}): ").capitalize()

            if new_title:
                task.title = new_title
            if new_description:
                task.description = new_description
            if new_priority in ["Low", "Medium", "High"]:
                task.priority = new_priority
            if new_status in ["Pending", "Completed"]:
                task.status = new_status

            print("Task updated successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a number.\n")


# delete a task
def delete_task():
    print("\n--- Delete Task ---")
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to delete: "))
        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            print("Task deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a number.\n")


# main menu loop
def main():
    while True:
        print("====== Task Manager ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        print("==========================")

        choice = input("Choose an option: ")

        if choice == "1":
            create_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Exiting...") 
            break
        else:
            print("Invalid option. Try again.\n")


# run the program
main()
