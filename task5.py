# Task 5: CRUD Application with File Handling (Text File)

# file where tasks will be saved
FILE_NAME = "tasks.txt"


# class to hold task information
class Task:
    def __init__(self, title, description, priority="Medium", status="Pending"):
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status

    # converting task to string format for saving
    def to_line(self):
        return f"{self.title}|{self.description}|{self.priority}|{self.status}"

    @staticmethod
    def from_line(line):
        parts = line.strip().split("|")
        if len(parts) == 4:
            return Task(parts[0], parts[1], parts[2], parts[3])
        return None

    def __str__(self):
        return f"{self.title} | {self.description} | Priority: {self.priority} | Status: {self.status}"


# list to store tasks
tasks = []


# load tasks from file
def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                task = Task.from_line(line)
                if task:
                    tasks.append(task)
    except FileNotFoundError:
        pass  # if file doesn't exist, ignore


# save tasks to file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task.to_line() + "\n")


# create a new task
def add_task():
    print("\n--- Add New Task ---")
    title = input("Task title: ")
    desc = input("Task description: ")

    priority = input("Priority (Low/Medium/High): ").capitalize()
    if priority not in ["Low", "Medium", "High"]:
        priority = "Medium"

    task = Task(title, desc, priority)
    tasks.append(task)
    save_tasks()
    print("Task added successfully.\n")


# display all tasks
def view_tasks():
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.\n")
        return

    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")
    print()


# update a task
def update_task():
    view_tasks()
    if not tasks:
        return

    try:
        num = int(input("Enter task number to update: "))
        if 1 <= num <= len(tasks):
            task = tasks[num - 1]

            print("Leave field blank to keep current value.")

            new_title = input(f"New title (current: {task.title}): ")
            new_desc = input(f"New description (current: {task.description}): ")

            new_priority = input(f"New priority (Low/Medium/High) (current: {task.priority}): ").capitalize()
            new_status = input(f"New status (Pending/Completed) (current: {task.status}): ").capitalize()

            if new_title:
                task.title = new_title
            if new_desc:
                task.description = new_desc
            if new_priority in ["Low", "Medium", "High"]:
                task.priority = new_priority
            if new_status in ["Pending", "Completed"]:
                task.status = new_status

            save_tasks()
            print("Task updated successfully.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a number.\n")


# delete a task
def delete_task():
    view_tasks()
    if not tasks:
        return

    try:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            save_tasks()
            print("Task deleted.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a number.\n")


# menu loop
def main():
    load_tasks()

    while True:
        print("===== Task Manager with File Saving =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        print("=========================================")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Thank you. Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.\n")


main()
