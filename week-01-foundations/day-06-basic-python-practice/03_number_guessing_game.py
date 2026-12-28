"""
Day 6 – Practice Program 3: Number Guessing Game
Google – The Big Code, Week 1 Foundations

Uses Python's built-in 'random' module (no external installation needed),
a while loop, and if/elif/else statements.
"""

import random

secret_number = random.randint(1, 20)
attempts = 0
guessed_correctly = False

print("--- Number Guessing Game ---")
print("I have picked a number between 1 and 20. Try to guess it!")

while not guessed_correctly:
    user_text = input("Guess the number (between 1 and 20): ").strip()

    # Make sure the user typed a valid whole number
    if not user_text.isdigit():
        print("Please enter a valid whole number between 1 and 20.")
        continue

    guess = int(user_text)
    attempts = attempts + 1

    if guess < secret_number:
        print("Too low! Try a higher number.")
    elif guess > secret_number:
        print("Too high! Try a lower number.")
    else:
        guessed_correctly = True
        print(f"Correct! You guessed it in {attempts} attempts.")
