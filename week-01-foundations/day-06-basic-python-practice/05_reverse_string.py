"""
Day 6 – Practice Program 5: Reverse a String
Google – The Big Code, Week 1 Foundations

Reverses a string using a basic loop so the logic is easy to follow.
Also notes Python's slicing shortcut for reference.
"""

print("--- Reverse a String ---")
text = input("Enter a word or sentence: ")

reversed_text = ""
for character in text:
    # Add each character to the FRONT of reversed_text
    reversed_text = character + reversed_text

print("Original string              :", text)
print("Reversed string (using loop) :", reversed_text)

# Bonus note: Python also supports a one-line slicing shortcut: text[::-1]
print("Reversed string (slicing)    :", text[::-1])
