# (Optional) Armstrong number check
# Calculation = (1^3 + 5^3 + 3^3) = 153
num = int(input("Enter a number: "))
sum = 0
temp = num
num_digit = len(str(num))  # Number of digits in the number

while temp > 0:
    digit = temp % 10
    sum += digit ** num_digit
    temp = temp // 10

if sum == num:
    print(num, "is an Armstrong number")
else:
    print(num, "is NOT an Armstrong number")