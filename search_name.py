students = []

n = int(input("How many students? "))

for i in range(n):
    name = input("Enter student name: ")
    students.append(name)

search_name = input("Enter the name to search: ")

if search_name in students:
    print("Name found")
else:
    print("Name not found")
