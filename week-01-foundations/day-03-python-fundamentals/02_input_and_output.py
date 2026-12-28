"""
Day 3 – Input and Output
Google – The Big Code, Week 1 Foundations

Shows how to read text from the user with input() and display
clean output using print() and f-strings.
"""

# input() always returns a string (text)
student_name = input("Enter your name: ")
student_age = input("Enter your age: ")
department = input("Enter your department: ")

# Printing formatted output
print("\n--- Student Profile ---")
print("Name      :", student_name)
print("Age       :", student_age)
print("Department:", department)
print(f"Hello, {student_name}! Welcome to Google - The Big Code.")
