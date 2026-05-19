# Find sum of first N numbers

num = int(input("Enter a number: "))

total = 0

for i in range(1, num + 1):
    total += i
print(f"Sum of first {num} number = ", total)