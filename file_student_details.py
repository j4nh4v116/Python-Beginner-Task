name = input("Enter student name: ")
marks = float(input("Enter student marks: "))

# Save information

with open("student.txt", "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Marks: " + str(marks))

# Read information

with open("student.txt", "r") as file:
    data = file.read()

print("\nSaved Student Details:")
print(data)
