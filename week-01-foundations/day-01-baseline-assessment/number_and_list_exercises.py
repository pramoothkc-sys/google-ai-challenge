"""
Day 1 – Simple Number and List Exercises
Google – The Big Code, Week 1 Foundations

Uses only basic Python variables, lists, conditionals, and loops.
"""

# Exercise 1: Sum and average of three numbers
print("--- Exercise 1: Three Numbers ---")
first_num = 12
second_num = 18
third_num = 24
total = first_num + second_num + third_num
average = total / 3

print(f"Numbers: {first_num}, {second_num}, {third_num}")
print("Sum:", total)
print("Average:", average)

# Exercise 2: Check whether a number is divisible by 5
print("\n--- Exercise 2: Divisible by 5 ---")
check_number = 35
if check_number % 5 == 0:
    result = "Yes"
else:
    result = "No"
print(f"Is {check_number} divisible by 5? {result}")

# Exercise 3: Basic list details (first item, last item, length, sum)
print("\n--- Exercise 3: Basic List Details ---")
marks = [78, 85, 92, 67, 88]
total_marks = 0
for mark in marks:
    total_marks = total_marks + mark

print("Marks list:", marks)
print("First mark:", marks[0])
print("Last mark:", marks[-1])
print("Total subjects:", len(marks))
print("Total marks:", total_marks)

# Exercise 4: Count how many even numbers are in a list
print("\n--- Exercise 4: Count Even Numbers ---")
sample_numbers = [3, 8, 11, 14, 20, 7, 2]
even_count = 0
for num in sample_numbers:
    if num % 2 == 0:
        even_count = even_count + 1

print("Sample list:", sample_numbers)
print("Even number count:", even_count)

# Exercise 5: Create a new list with every number doubled
print("\n--- Exercise 5: Double Every Number ---")
original_numbers = [1, 2, 3, 4, 5]
doubled_numbers = []
for num in original_numbers:
    doubled_numbers.append(num * 2)

print("Original numbers:", original_numbers)
print("Doubled numbers:", doubled_numbers)
