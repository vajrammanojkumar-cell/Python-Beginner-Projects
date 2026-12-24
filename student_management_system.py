
import json
import os

FILE = "students.json"


# Load student data
def load_students():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


# Save student data
def save_students(students):
    with open(FILE, "w") as f:
        json.dump(students, f, indent=4)


# Add Student
def add_student(students):
    roll = input("Enter roll number: ").strip()

    if not roll:
        print("Roll number cannot be empty!")
        return

    for student in students:
        if student["roll"] == roll:
            print("Roll number already exists!")
            return

    name = input("Enter student name: ").strip()
    branch = input("Enter branch: ").strip()
    year = input("Enter year: ").strip()

    if not name or not branch or not year:
        print("All fields are required!")
        return

    students.append({
        "name": name,
        "roll": roll,
        "branch": branch,
        "year": year
    })

    save_students(students)
    print("Student added successfully!")


# View Students
def view_students(students):
    if not students:
        print("No students found!")
        return

    print("\n--- STUDENT DETAILS ---")

    for student in students:
        print("\nName:", student["name"])
        print("Roll:", student["roll"])
        print("Branch:", student.get("branch", "Not available"))
        print("Year:", student.get("year", "Not available"))


# Search Student
def search_student(students):
    roll = input("Enter roll number to search: ").strip()

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll:", student["roll"])
            print("Branch:", student.get("branch", "Not available"))
            print("Year:", student.get("year", "Not available"))
            return

    print("Student not found!")


# Delete Student
def delete_student(students):
    roll = input("Enter roll number to delete: ").strip()

    updated = [
        student for student in students
        if student["roll"] != roll
    ]

    if len(updated) < len(students):
        students[:] = updated
        save_students(students)
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Update Student
def update_student(students):
    roll = input("Enter roll number to update: ").strip()

    for student in students:
        if student["roll"] == roll:

            print("\nCurrent Details:", student)

            name = input("Enter new name: ").strip()
            branch = input("Enter new branch: ").strip()
            year = input("Enter new year: ").strip()

            if not name or not branch or not year:
                print("All fields are required!")
                return

            student["name"] = name
            student["branch"] = branch
            student["year"] = year

            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found!")


# Main Program
students = load_students()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        add_student(students)

    elif choice == "2":
        view_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        delete_student(students)

    elif choice == "5":
        update_student(students)

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
