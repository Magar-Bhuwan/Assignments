# Build a simple calculator using if-else

a = int(input("Enter a first number: "))
b = int(input("Enter a second number: "))
operator = input("Choose operator (+,-,*,/): ")

if operator == '+':
    print("Addition = ", a + b)
elif operator == '-':
    print("Subtraction = ", a - b)
elif operator == '*':
    print("Multiplication = ", a * b)
elif operator == '/':
    if a == 0:
        print("Zero cannot be divided. ")
    else:
        print("Division = ", a / b)
else:
    print("Invallid operator ! Choose correct operator (+,-,*,/)")

