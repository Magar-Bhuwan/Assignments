# Generate Fibonacci series

n = int(input("Enter a number: "))

a, b = 0, 1
sum_fibo = 0

for i in range(n):
    sum_fibo += a
    a, b = b, a + b

print("Sum of fibonacci series = ", sum_fibo)