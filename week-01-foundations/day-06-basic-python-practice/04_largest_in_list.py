"""
Day 6 – Practice Program 4: Find the Largest Number in a List
Google – The Big Code, Week 1 Foundations

Reads space-separated numbers from the user and finds the largest
value using a basic for loop instead of relying only on max().
"""

print("--- Find the Largest Number in a List ---")
user_input = input("Enter numbers separated by spaces (e.g. 14 7 42 19 31): ").strip()

if not user_input:
    print("No numbers were entered.")
else:
    number_strings = user_input.split()
    numbers = []
    for text in number_strings:
        numbers.append(int(text))

    # Start by assuming the first number is the largest
    largest = numbers[0]

    # Compare every remaining number against the current largest
    for num in numbers:
        if num > largest:
            largest = num

    print("Your list:", numbers)
    print("Largest number in the list:", largest)
