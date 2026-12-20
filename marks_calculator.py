marks = []

for i in range(5):
    mark = float(input("Enter marks: "))
    marks.append(mark)

total = sum(marks)
average = total / 5
highest = max(marks)
lowest = min(marks)

print("Marks:", marks)
print("Total:", total)
print("Average:", average)
print("Highest marks:", highest)
print("Lowest marks:", lowest)
