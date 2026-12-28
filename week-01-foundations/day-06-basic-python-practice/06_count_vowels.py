"""
Day 6 – Practice Program 6: Count Vowels in a String
Google – The Big Code, Week 1 Foundations

Counts how many vowels (a, e, i, o, u — uppercase or lowercase)
appear in a word or sentence entered by the user.
"""

print("--- Count Vowels in a String ---")
text = input("Enter a word or sentence: ")
vowels = "aeiouAEIOU"

vowel_count = 0
for character in text:
    if character in vowels:
        vowel_count = vowel_count + 1

print("Input text        :", text)
print("Total vowels found:", vowel_count)
