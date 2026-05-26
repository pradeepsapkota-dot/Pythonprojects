# Section 2 — Input and Variables (with Examples)
# NOTE: Example snippets are commented out so the file won't pause waiting for input if you run it.

# Exercise 2.1 — Read a name and greet
# Example:
# name = input("Enter your name: ")
# print(f"Hello, {name}!")

# Task:
# Ask the user: Enter your name:
# Then print exactly: Hello, <name>!
name=input("Enter your name: ")
print(f"Hello, {name}!")


# Exercise 2.2 — First and last name
# Example:
# first = input("First name: ")
# last = input("Last name: ")
# print(first + " " + last)

# Task:
# Ask for first and last name in separate prompts and print them on one line as: <first> <last>
a=input("Enter your First name: ")
b=input("Enter your Second name: ")
print(a+" "+b)

# Exercise 2.3 — Age next year (int conversion)
# Example:
# age_text = input("How old are you? ")
# age = int(age_text)
# print(f"Next year you will be {age + 1}.")

# Task:
# Ask: How old are you?
# Convert to int and print: Next year you will be X.
age_text=input("How old are you? ")
age=int(age_text)
print(f"Next year you will be {age+1}.")

# Exercise 2.4 — Rectangle area (float conversion)
# Example:
# length = float(input("Length (m): "))
# width = float(input("Width (m): "))
# area = length * width
# print(f"Area: {area} m^2")

# Task:
# Ask for length and width as floats and print: Area: <area> m^2
l=float(input("Enter length: "))
w=float(input("Enter width: "))
area= l*w
print(f"Area: {area} m^2")
# Exercise 2.5 — Beware string concatenation
# Example:
# a = input("First number: ")   # '2'
# b = input("Second number: ")  # '3'
# print("As strings:", a + b)   # -> '23'
# print("As numbers:", int(a) + int(b))  # -> 5

# Task:
# Ask for two whole numbers and print two lines:
# As strings: <a+b as strings>
# As numbers: <a+b as integers>
a=input("Enter first number: ")
b=input("Enter second number: ")
print("As strings: ", a+b)
print("As integer: ",int(a)+int(b))

# Exercise 2.6 — Mini calculator (four operations)
# Example:
# x = float(input("x: "))
# y = float(input("y: "))
# print(f"{x} + {y} = {x + y}")
# print(f"{x} - {y} = {x - y}")
# print(f"{x} * {y} = {x * y}")
# print(f"{x} / {y} = {x / y}")

# Task:
# Ask for two numbers (floats). Print sum, difference, product, and quotient exactly as in the example.
a=float(input("Enter first number: "))
b=float(input("Enter second number: "))
print(f"{a}+{b}={a+b}")
print(f"{a}-{b}={a-b}")
print(f"{a}*{b}={a*b}")
print(f"{a}/{b}={a/b}")
# Exercise 2.7 — BMI with formatting
# Example:
# weight = float(input("Weight (kg): "))
# height = float(input("Height (m): "))
# bmi = weight / (height ** 2)
# print(f"BMI: {bmi:.1f}")

# Task:
# Ask for weight (kg) and height (m). Compute BMI = weight / (height^2) and print with one decimal.
w=float(input("Weight(kg): "))
h=float(input("Height(m): "))
bmi= w/(h**2)
print(f"BMI: {bmi:.1f}")

# Exercise 2.8 — Average of three numbers
# Example:
# a = float(input("Number 1: "))
# b = float(input("Number 2: "))
# c = float(input("Number 3: "))
# avg = (a + b + c) / 3
# print(f"Average: {avg:.2f}")

# Task:
# Ask for three numbers and print their average with two decimals as shown.
a=float(input("Enter first number: "))
b=float(input("Enter second number: "))
c=float(input("Enter third number: "))
avg=(a+b+c)/3
print(f"Average: {avg:.2f}")