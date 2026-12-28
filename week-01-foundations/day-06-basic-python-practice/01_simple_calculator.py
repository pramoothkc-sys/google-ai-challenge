"""
Day 6 – Practice Program 1: Simple Calculator
Google – The Big Code, Week 1 Foundations

Supports +, -, *, and / on two numbers entered by the user.
"""

print("--- Simple Calculator ---")
first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))
operator = input("Choose an operation (+, -, *, /): ").strip()

if operator == "+":
    result = first_num + second_num
    print(f"Result: {first_num} + {second_num} = {result:.2f}")
elif operator == "-":
    result = first_num - second_num
    print(f"Result: {first_num} - {second_num} = {result:.2f}")
elif operator == "*":
    result = first_num * second_num
    print(f"Result: {first_num} * {second_num} = {result:.2f}")
elif operator == "/":
    if second_num == 0:
        print("Error: Cannot divide by zero.")
    else:
        result = first_num / second_num
        print(f"Result: {first_num} / {second_num} = {result:.2f}")
else:
    print("Invalid operator. Please choose +, -, *, or /.")
