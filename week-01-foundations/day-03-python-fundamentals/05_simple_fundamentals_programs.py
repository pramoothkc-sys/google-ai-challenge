"""
Day 3 – Simple Fundamentals Programs
Google – The Big Code, Week 1 Foundations

Combines variables, input/output, type conversion, and arithmetic
operators into three short beginner programs.
"""

# Program 1: Area and Perimeter of a Rectangle
print("--- 1. Rectangle Area and Perimeter ---")
length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))

area = length * width
perimeter = 2 * (length + width)
print(f"Area      : {area:.2f}")
print(f"Perimeter : {perimeter:.2f}")

# Program 2: Celsius to Fahrenheit Converter
print("\n--- 2. Celsius to Fahrenheit ---")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print(f"{celsius:.1f} C = {fahrenheit:.1f} F")

# Program 3: Swap Two Numbers using a Temporary Variable
print("\n--- 3. Swap Two Numbers ---")
first_value = int(input("Enter value A: "))
second_value = int(input("Enter value B: "))
print(f"Before swap: A = {first_value}, B = {second_value}")

temp = first_value
first_value = second_value
second_value = temp
print(f"After swap : A = {first_value}, B = {second_value}")
