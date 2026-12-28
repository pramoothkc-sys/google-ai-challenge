"""
Day 4 – Exercise 2: Positive, Negative, or Zero
Google – The Big Code, Week 1 Foundations

Uses if, elif, and else to classify a number.
Sample Input: -7
Expected Output: -7.0 is a Negative number.
"""

number = float(input("Enter any number: "))

if number > 0:
    print(f"{number} is a Positive number.")
elif number < 0:
    print(f"{number} is a Negative number.")
else:
    print("The number is Zero.")
