
# =============================
# Section 7 — Functions
# =============================

# In this section, you will learn how to define and call functions,
# work with parameters and return values, and structure programs.

# -----------------------------
# Example 7.1 — Defining and calling a simple function
# -----------------------------
def greet():
    print("Hello, world!")

greet()

# Exercise 7.1 — Write a function say_hello() that prints "Hello, Python learner!" 
# Call it three times.
def say_hello():
    print("Hello, Python learner!")
say_hello()
say_hello()
say_hello()

# -----------------------------
# Example 7.2 — Function with parameters
# -----------------------------
def greet_user(name):
    print("Hello,", name)

greet_user("Alice")
greet_user("Bob")

# Exercise 7.2 — Write a function greet_person(name) that prints a personalized greeting.
# Ask the user for their name and call the function.
def greet_person(name):
    print("Welcome,",name)
a=input("Enter your name: ")
greet_person(a)

# -----------------------------
# Example 7.3 — Function with return value
# -----------------------------
def add(a, b):
    return a + b

result = add(5, 3)
print("Sum:", result)

# Exercise 7.3 — Write a function multiply(x, y) that returns the product of two numbers.
# Ask the user for two numbers, call the function, and print the result.
def multiply(x,y):
    return x*y
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
result = multiply(a,b)
print("Multiple:", result)

# -----------------------------
# Example 7.4 — Printing vs returning
# -----------------------------
def square_print(x):
    print(x * x)

def square_return(x):
    return x * x

square_print(4)
print("Returned square:", square_return(4))

# Exercise 7.4 — Write a function that prints the area of a circle given its radius,
# and another function that returns the area. Use 3.14 for pi.
def area(r):
    print(2*3.14*r)
def area_return(r):
    return 2*3.14*r
area(5)
print("Returned area of circle:", area_return(5))

# -----------------------------
# Example 7.5 — Local vs global variables
# -----------------------------
x = 10

def show_variable():
    x = 5
    print("Inside function:", x)

show_variable()
print("Outside function:", x)

# Exercise 7.5 — Write a program with a global variable 'count'.
# Define a function that creates a local variable also named 'count'.
# Print both inside and outside the function.
count=1
def local():
    count=19
    print("Local function:", count)
local()
print("Global function:", count)

# -----------------------------
# Example 7.6 — Modularizing with multiple functions
# -----------------------------
def calculate_area(width, height):
    return width * height

def display_area(width, height):
    area = calculate_area(width, height)
    print("Area is", area)

display_area(4, 5)

# Exercise 7.6 — Write a program with two functions:
# 1. get_numbers() → asks the user for two numbers and returns them
# 2. show_sum() → calls get_numbers(), adds them, and prints the sum
def get_numbers():
    a=int(input("Enter the first number: "))
    b=int(input("Enter the second number: "))
    return a , b
def show_sum():
    c,d=get_numbers()
    total=c+d
    print("The sum of",c, "+", d, "is", total)
show_sum()
    
