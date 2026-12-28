"""
Day 4 – Exercise 5: Sum of Numbers from 1 to N
Google – The Big Code, Week 1 Foundations

Calculates 1 + 2 + ... + N using both a for loop and a while loop
so you can compare how both loops solve the same problem.
Sample Input: 10
Expected Output:
Sum from 1 to 10 using for loop   : 55
Sum from 1 to 10 using while loop : 55
"""

n = int(input("Enter a positive integer N: "))

if n < 1:
    print("Please enter a positive integer (1 or greater).")
else:
    # Method 1: for loop
    for_sum = 0
    for current_num in range(1, n + 1):
        for_sum = for_sum + current_num

    # Method 2: while loop
    while_sum = 0
    counter = 1
    while counter <= n:
        while_sum = while_sum + counter
        counter = counter + 1

    print(f"Sum from 1 to {n} using for loop   : {for_sum}")
    print(f"Sum from 1 to {n} using while loop : {while_sum}")
