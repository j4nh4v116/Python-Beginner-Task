name = input("Enter student name: ")
roll = int(input("Enter roll number: "))
marks = float(input("Enter marks: "))

student = {
    "name": name,
    "roll": roll,
    "marks": marks
}

print("\nStudent Details")
print("Name:", student["name"])
print("Roll Number:", student["roll"])
print("Marks:", student["marks"])
