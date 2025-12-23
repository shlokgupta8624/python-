

import random
secret_number = random.randint(1, 10)
print(secret_number)

print("🎯 Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 10.")
print("Can you guess it? 🤔")

guess = int(input("enter the number:")) 

if guess < secret_number:
    print(" Try again.")
elif guess > secret_number:    
    print(" Too high! Try again.")
else:
    print("🎉 Congratulations! You guessed it right!")