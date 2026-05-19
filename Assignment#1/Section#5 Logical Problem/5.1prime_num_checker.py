# Prime number checker

num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a prime number")
            break                                 #break is use to stop the condition after meet the condition
    else:
        print(num, "is a prime number")
else:
    print(num, "is not a prime number")
