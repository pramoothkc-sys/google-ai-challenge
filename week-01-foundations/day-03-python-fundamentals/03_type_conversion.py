"""
Day 3 – Type Conversion (Casting)
Google – The Big Code, Week 1 Foundations

Explains why we convert input strings into int or float before
doing math, and shows common conversions.
"""

# Strings containing digits cannot be added numerically until converted
num_text_1 = "15"
num_text_2 = "25"
print("As strings ('15' + '25'):", num_text_1 + num_text_2)

# Converting str -> int
number_1 = int(num_text_1)
number_2 = int(num_text_2)
print("As integers (15 + 25)  :", number_1 + number_2)

# Converting int -> float and float -> int
whole_number = 7
decimal_number = float(whole_number)
print("\nint 7 converted to float :", decimal_number, "| Type:", type(decimal_number))

price = 49.95
rounded_down_price = int(price)  # Drops the decimal part (does not round)
print("float 49.95 to int       :", rounded_down_price, "| Type:", type(rounded_down_price))

# Converting numbers to bool (0 is False, any non-zero number is True)
print("\nbool(0):", bool(0))
print("bool(5):", bool(5))

# Practical example with user input
user_number = float(input("\nEnter any decimal number: "))
print("Double of your number is:", user_number * 2)
