# Check if a number is even or odd

a = int(input("Enter a number: "))

if a % 2 == 0:                          #remainder(%) can be use to check the even or odd numbers
    print(f"{a} is a even number. ")
else:
    print(f"{a} is a odd number. ")