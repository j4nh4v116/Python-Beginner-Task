try:
    with open("student.txt", "r") as file:
        data = file.read()

        if data == "":
            print("File is empty")

        else:
            print("Student Details:")
            print(data)

except FileNotFoundError:
    print("File does not exist")
