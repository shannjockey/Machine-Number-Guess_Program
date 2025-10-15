'''
Title: Number Machine Guess
Author: Shannon B. (Preferably known as Shann.)
'''import random

# Pick a random number between 1 and 10
secretnum = random.randint(1, 10)

print("I'm thinking of a number between 1 and 10.")

# Ask the player to guess
guess = int(input("Take a guess: "))

# Check if the guess is right
if guess == secretnum:
    print("Hooray!\n You got it!\n\n The correct number was {secretnum} again.")
else:
    print(f"So close!\nThe number was {secretnum}.")

#-- BY SHANN
