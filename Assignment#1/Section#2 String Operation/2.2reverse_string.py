# Reverse a string

a = "Ramlal Chaudhary"
print("Original String = ", a)

#Method #1 is slicing method with step -1
print("Reversed a String = ", a[::-1])               

#Method #2 is iterator of characters in reverse and join back into string
reversed_str = ''.join(reversed(a))                  
print("Reversed a String = ", reversed_str)


