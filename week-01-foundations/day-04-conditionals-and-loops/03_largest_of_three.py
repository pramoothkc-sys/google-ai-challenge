"""
Day 4 – Exercise 3: Largest of Three Numbers
Google – The Big Code, Week 1 Foundations

Compares three numbers using if, elif, else, and the 'and' operator.
Sample Input: 12, 45, 27
Expected Output: The largest number is: 45.0
"""

first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))
third_num = float(input("Enter third number: "))

if first_num >= second_num and first_num >= third_num:
    largest = first_num
elif second_num >= first_num and second_num >= third_num:
    largest = second_num
else:
    largest = third_num

print("The largest number is:", largest)
