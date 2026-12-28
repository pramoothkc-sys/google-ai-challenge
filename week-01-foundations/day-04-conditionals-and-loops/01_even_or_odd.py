"""
Day 4 – Exercise 1: Even or Odd
Google – The Big Code, Week 1 Foundations

Checks whether an integer is even or odd using the modulus operator (%).
Sample Input: 14
Expected Output: 14 is an Even number.
"""

number = int(input("Enter an integer: "))

# A number is even if dividing it by 2 leaves a remainder of 0
if number % 2 == 0:
    print(f"{number} is an Even number.")
else:
    print(f"{number} is an Odd number.")
