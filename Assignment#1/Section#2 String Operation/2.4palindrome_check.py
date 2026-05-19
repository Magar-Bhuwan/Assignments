# Check if a string is a palindrome

a = "level"
print("String = ", a)
if a == a[::-1]:
    print("Yes it is palindrome")
else:
    print("No it is not palindrome")