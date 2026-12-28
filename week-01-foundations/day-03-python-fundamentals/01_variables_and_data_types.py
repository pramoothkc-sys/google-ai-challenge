"""
Day 3 – Variables and Data Types
Google – The Big Code, Week 1 Foundations

Demonstrates the four core beginner data types in Python:
str (text), int (whole number), float (decimal number), bool (True/False).
"""

# Storing values in meaningful variable names
student_name = "Ananya"       # str
student_age = 19              # int
cgpa = 8.6                    # float
is_enrolled = True            # bool

# Displaying values and their data types using type()
print("--- Student Details and Data Types ---")
print("Name       :", student_name, "| Type:", type(student_name))
print("Age        :", student_age, "| Type:", type(student_age))
print("CGPA       :", cgpa, "| Type:", type(cgpa))
print("Enrolled   :", is_enrolled, "| Type:", type(is_enrolled))

# Variables can be updated with a new value
student_age = student_age + 1
print("\nAfter birthday, age is:", student_age)
