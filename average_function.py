def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return average


marks = []

n = int(input("Enter number of subjects: "))

for i in range(1, n + 1):
    mark = float(input("Enter marks for Subject " + str(i) + ": "))
    marks.append(mark)

result = calculate_average(marks)

print("Marks:", marks)
print("Average marks:", result)
