"""
Day 1 – Predict the Output Checker
Google – The Big Code, Week 1 Foundations

Run this file after writing down your own predictions for the
snippets in README.md to check your answers.
"""

print("=== Predict the Output Verification ===\n")

# Snippet 1: Operator precedence (* runs before +)
print("Snippet 1:")
x = 5
y = 3
print(x + y * 2)  # Expected: 11

# Snippet 2: String concatenation with +
print("\nSnippet 2:")
a = "10"
b = "20"
print(a + b)  # Expected: 1020

# Snippet 3: Updating a variable using its old value
print("\nSnippet 3:")
count = 4
count = count + 3
print(count)  # Expected: 7

# Snippet 4: Positive and negative list indexing
print("\nSnippet 4:")
numbers = [10, 20, 30, 40]
print(numbers[1])   # Expected: 20
print(numbers[-1])  # Expected: 40

# Snippet 5: range(start, stop) stops before 'stop'
print("\nSnippet 5:")
for i in range(1, 5):
    print(i, end=" ")  # Expected: 1 2 3 4
print()
