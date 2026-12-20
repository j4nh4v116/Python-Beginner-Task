text = input("Enter a word or sentence: ")

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] = frequency[char] + 1
    else:
        frequency[char] = 1

print("Character frequencies:")

for char in frequency:
    print(char, ":", frequency[char])
