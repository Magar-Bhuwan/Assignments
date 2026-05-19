# Swap two numbers without using a third variable

a = 5
b = 6
print("Before swap value of a = ", a)
print("Before swap value of b = ", b)

a, b = b, a                             # Called tuple packing and unpacking method. Where the logic behind it is:
                                        #1. right hand side is evaluated first (b,a) --> (6,5)
                                        #2. assignment happens(unpacking) (a,b =) --> (6,5) 
print("After swap value of a = ", a)
print("Before swap value of b = ", b)
