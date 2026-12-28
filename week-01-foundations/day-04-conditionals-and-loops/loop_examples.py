"""
Day 4 – Quick Reference: for Loop vs while Loop
Google – The Big Code, Week 1 Foundations

Demonstrates the same counting task with both loop types.
"""

# for loop: best when you know how many times to repeat
print("Counting 1 to 5 with a for loop:")
for number in range(1, 6):
    print(number, end=" ")
print()

# while loop: best when repeating until a condition becomes False
print("\nCounting down 5 to 1 with a while loop:")
countdown = 5
while countdown >= 1:
    print(countdown, end=" ")
    countdown = countdown - 1
print("\nDone!")
