a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("a is greater:", a > b)
print("a is smaller:", a < b)
print("a is equal to b:", a == b)

print("Both positive:", a > 0 and b > 0)
print("At least one positive:", a > 0 or b > 0)
print("a is not positive:", not (a > 0))
