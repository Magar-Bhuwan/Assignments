# Reverse a number

num = input("Enter a number: ")

#Method1: using the slicing method
reverse_num = num[::-1]                         
print("Reverse number: ", reverse_num)

#Method2: using the while loop
num1 = int(input("Enter a number: "))

reverse = 0

while num1 > 0:
    digi = num1 % 10
    reverse = reverse * 10 + digi
    num1 = num1 // 10

print("Reversed number: ", reverse)