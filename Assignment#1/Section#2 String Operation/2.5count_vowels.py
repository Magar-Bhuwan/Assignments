# Count vowels in a string

a = "Ramlal Chauadhary"
vowels = "aeiouAEIOU"

#method #1 using sum of vowels
count = sum(1 for char in a if char in  vowels)
print("Number of vowels = ", count)

#Metho #2 Using the for loop and if condition to check vowels.
count = 0

for char in a:                  #for loop each character checks in if it's vowel
    if char in vowels:
        count += 1

print("Number of Vowels = ", count)