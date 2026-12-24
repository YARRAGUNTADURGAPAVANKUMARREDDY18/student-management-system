students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    student = {
        "name": name,
        "roll": roll
    }

    students.append(student)
    print("Student added successfully!")


def view_students():
    if not students:
        print("No students found.")
    else:
        for student in students:
            print(student)


def search_student():
    roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll"] == roll:
            print("Student found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            return

    print("Student not found.")


while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")
    print("4. Search Student")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Thank you!")
        break
    elif choice == "4":
        search_student()
    else:
        print("Invalid choice!")