number = int(input("Enter a number: "))
n = int(input("Enter number of terms: "))
if n <= 0:
    print("Number of terms must be positive")
else:
    for i in range(1, n + 1):
        print(number, "x", i, "=", number * i)
