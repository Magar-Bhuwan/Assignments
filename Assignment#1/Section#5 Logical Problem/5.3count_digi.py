# Count digits in a number

#Method1: using the len function
num = input("Enter numbers: ")
print("Number of digits = ", len(num))

#using the if-else with while loop
num1 = int(input("Enter the numbers: "))
count = 0

if num1 == 0:
    count = 1                       # 0 has 1 digit
else:
    while num1 != 0:
        num1 = num1 // 10           #remove last digit number
        count += 1
print("Number of digits = ", count)
