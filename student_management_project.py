
DATA_FILE = "students.txt"


# 1. Load student records from the file

def load_students():
    students = []

    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                details = line.strip().split("|")

                if len(details) == 3:
                    student = {
                        "name": details[0],
                        "roll": details[1],
                        "marks": float(details[2])
                    }

                    students.append(student)

    except FileNotFoundError:
        pass

    return students


# 2. Add a new student

def add_student():
    students = load_students()

    name = input("Enter student name: ").strip()
    roll = input("Enter roll number: ").strip()

    if name == "" or roll == "":
        print("Name and roll number cannot be empty.")
        return

    if "|" in name or "|" in roll:
        print("Please do not use | in the details.")
        return

    for student in students:
        if student["roll"] == roll:
            print("Roll number already exists.")
            return

    try:
        marks = float(input("Enter student marks: "))

        if marks < 0:
            print("Marks cannot be negative.")
            return

    except ValueError:
        print("Invalid marks. Please enter a number.")
        return

    with open(DATA_FILE, "a") as file:
        file.write(name + "|" + roll + "|" + str(marks) + "\n")

    print("Student added successfully!")


# 3. View all students

def view_students():
    students = load_students()

    if len(students) == 0:
        print("No student records found.")
        return

    print("\n===== ALL STUDENTS =====")

    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll"])
        print("Marks:", student["marks"])
        print("------------------------")


# 4. Search student by roll number

def search_student():
    students = load_students()

    roll = input("Enter roll number to search: ").strip()

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


# 5. Calculate average marks

def calculate_average():
    students = load_students()

    if len(students) == 0:
        print("No student records available.")
        return

    total = 0

    for student in students:
        total = total + student["marks"]

    average = total / len(students)

    print("Average marks:", average)


# 6. Main menu

def main():

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search by Roll Number")
        print("4. Calculate Average Marks")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            calculate_average()

        elif choice == "5":
            print("Exiting Student Management System.")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")


# Start the program

main()
