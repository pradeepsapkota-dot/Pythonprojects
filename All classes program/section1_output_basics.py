# Section 1 — Output and Basics (with Examples)

# Exercise 1.1 — Your First Print
# Example:
print("Hello, Python!")

# Task:
# Write a program that displays:
# Hello, world!
print("Hello, world!")


# Exercise 1.2 — Printing Multiple Lines
# Example:
print("Line 1")
print("Line 2")
print("Line 3")

# Task:
# Write a program that displays this message on three separate lines:
# Python is fun
# I am learning programming
# Step by step
print("Python is fun")
print("I am learning programming")


# Exercise 1.3 — Escape Sequences
# Example:
print("Name\tAge")
print("Alice\t20")
print("Bob\t25")

# Task:
# Write a program that prints:
# Column A    Column B
# 1           100
# 2           200
# 3           300
# Hint: Use \t for tabs and \n for new lines.
print("ColumnA\tColumnB\n")
print("1\t100\n")
print("2\t200\n")
print("3\t300\n")

# Exercise 1.4 — Simple Math in Print
# Example:
print("4 + 5 =", 4 + 5)

# Task:
# Write a program that displays:
# 2 + 3 = 5
# 7 - 4 = 3
# 6 * 8 = 48
print("2 + 3 =", 2 + 3)
print("7 - 4 =", 7 - 4)
print("6 * 8=", 6 * 8)

# Exercise 1.5 — Printing with f-Strings
# Example:
a = 10
b = 2
print(f"The result of {a} / {b} is {a / b}")

# Task:
# Write a program that stores two numbers in variables and then prints:
# The sum of 7 and 3 is 10
a=7
b=3
print (f"The result of {a} + {b} is {a+b}")


# Exercise 1.6 — Combining Text and Numbers
# Example:
age = 30
print(f"I am {age} years old")

# Task:
# Write a program that displays:
# I am 25 years old
# but make the number come from a variable, not typed directly in the text.
a=25
print(f"I am {a} years old")
