# Perform arithmetic operations (addition, subtraction, multiplication, division)

a = int(input("Enter a first number: "))
b = int(input("Enter a second number: "))

print("Addition = ", a+b)                   #Addition (a+b)
print("Subtraction = ", a-b)                #Subtraction (a-b)
print("Multiplication = ", a*b)             #Multiplication (a*b)
if a == 0:                                  #Adding if or else statement for better more realistic code.
    print("Zero cannot be divided. ")
else:
    print("Division = ", a/b)                  #Division (a/b)
