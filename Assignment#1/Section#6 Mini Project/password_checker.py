# Password Strength Checker

import re            #re module = regular expressions allows us to search, match & manipulate string patterns

# user input
password = input("Enter your password: ")

# Criteria checks
length_error = len(password) < 8                                        #lenght cheks: must at least 8 characters
digit_error = re.search(r"\d", password) is None                        #checks if password contains at least one number                   
uppercase_error = re.search(r"[A-Z]", password) is None                 #password contain at least on upper and lower case letters
lowercase_error = re.search(r"[a-z]", password) is None
symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None  #checks must be at least one symbols

# Evaluation password strength
if not (length_error or digit_error or uppercase_error or lowercase_error or symbol_error):
    print("Strong password. ")
elif len(password) >= 6 and not (digit_error or uppercase_error or lowercase_error):
    print("Medium password. ")
else:
    print("Weak password. please enter a mixed letters, symbols, numbers, etc. ")