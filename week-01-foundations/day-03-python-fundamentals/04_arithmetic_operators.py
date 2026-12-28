"""
Day 3 – Arithmetic Operators
Google – The Big Code, Week 1 Foundations

Demonstrates all seven basic arithmetic operators in Python:
+, -, *, /, //, %, **
"""

first_number = int(input("Enter first integer: "))
second_number = int(input("Enter second integer (non-zero for division): "))

print("\n--- Arithmetic Results ---")
print("Addition (+)        :", first_number + second_number)
print("Subtraction (-)     :", first_number - second_number)
print("Multiplication (*)  :", first_number * second_number)

# Guard against dividing by zero
if second_number != 0:
    print(f"Division (/)        : {first_number / second_number:.2f}")
    print("Floor Division (//) :", first_number // second_number)
    print("Modulus (%)         :", first_number % second_number)
else:
    print("Division, Floor Division, and Modulus cannot divide by zero.")

print("Exponent (**)       :", first_number ** second_number)
