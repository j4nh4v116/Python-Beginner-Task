# Writing into a file

file = open("student.txt", "w")

file.write("My name is Janhavi\n")
file.write("I am in my first year")

file.close()


# Reading from a file

file = open("student.txt", "r")

data = file.read()

print("File contents:")
print(data)

file.close()
