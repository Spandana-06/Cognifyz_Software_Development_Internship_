# Task 6: Student Marks Analyzer

FILE = "students.txt"


# load student marks from file
def load_data():
    students = {}
    try:
        with open(FILE, "r") as f:
            for line in f:
                name, marks = line.strip().split("|")
                students[name] = int(marks)
    except FileNotFoundError:
        pass
    return students


# save data back to file
def save_data(students):
    with open(FILE, "w") as f:
        for name, marks in students.items():
            f.write(f"{name}|{marks}\n")


# add a new record
def add_student(students):
    print("\n--- Add Student ---")
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks
    save_data(students)
    print("Student added.\n")


# view all records
def view_students(students):
    print("\n--- Student Records ---")
    if not students:
        print("No data found.\n")
        return

    for name, marks in students.items():
        print(f"{name}: {marks}")
    print()


# analyze marks
def analyze(students):
    if not students:
        print("No data to analyze.\n")
        return

    marks_list = list(students.values())
    highest = max(marks_list)
    lowest = min(marks_list)
    avg = sum(marks_list) / len(marks_list)

    print("\n--- Marks Analysis ---")
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)
    print("Average Marks:", round(avg, 2))
    print()


# delete a student
def delete_student(students):
    print("\n--- Delete Student ---")
    name = input("Enter student name: ")

    if name in students:
        del students[name]
        save_data(students)
        print("Record deleted.\n")
    else:
        print("Student not found.\n")


# main menu
def main():
    students = load_data()

    while True:
        print("====== Student Marks Analyzer ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Analyze Marks")
        print("4. Delete Student")
        print("5. Exit")
        print("====================================")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            analyze(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice.\n")


main()
