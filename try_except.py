try:
    marks = float(input("Enter your marks: "))
    print("Your marks are:", marks)

except ValueError:
    print("Invalid input! Please enter a number.")
