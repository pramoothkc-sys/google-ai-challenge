"""
Day 4 – Exercise 4: Multiplication Table
Google – The Big Code, Week 1 Foundations

Uses a for loop with range(1, 11) to print a table from 1 to 10.
Sample Input: 5
Expected Output: 5 x 1 = 5 ... 5 x 10 = 50
"""

number = int(input("Enter a number for its multiplication table: "))

print(f"\n--- Multiplication Table of {number} ---")
for multiplier in range(1, 11):
    product = number * multiplier
    print(f"{number} x {multiplier} = {product}")
