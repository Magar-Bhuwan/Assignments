# Number guessing game (basic)

import random                               #built in random modules and allows us to work with random numbers
# A random number between 1 and 50
number_to_guess = random.randint(1, 50)     #random.randint(1, 50) --> generates random numbers between (1, 50)

guess = None

print("Welcome!")
print("Guess a number between 1 and 50")

while guess != number_to_guess:
    guess = int(input("Enter your guess: "))
    
    if guess < number_to_guess:
        print("Too low! Try again.")
    elif guess > number_to_guess:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the number.")