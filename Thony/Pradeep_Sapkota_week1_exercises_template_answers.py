# ===============================================
# Week 1 — Python Basics: 20 Exercises (Template)
# ===============================================
# Name:Pradeep Sapkota
# Student Email:amk1009898@gmail.com
# Student ID Number:2501553
# Date:28.08.2025
# File: Pradeep_Sapkota_week1_exercises_templace.py
#
# Instructions:
# - Work from TOP to BOTTOM.
# - Write ALL your solutions in THIS file.
# - Do NOT delete the task headers.
# - Add short comments explaining your logic.
# - Run the file frequently to test as you go.
# - When finished, save as: YOUR_NAME_week1_exercises.py and submit.
# ===============================================

print(">>> Week 1 template loaded. Start solving from Task 1 ...\n")

# ------------------------------------------------
# Very Easy (1–5) — print, comments, variables
# ------------------------------------------------

# Task 1 — Hello Python
# Goal: Print 'Hello Python'
#Your code:
       print("'Hello Python'")
# TODO


# Task 2 — Two lines
# Goal: Print your full name on the first line and your city on the second line.
# Your code:
         print("Pradeep Sapkota")
          print("Riihimäki")
# TODO


# Task 3 — Comments
# Goal: Include ONE single-line comment and ONE triple-quoted multi-line comment.
# Then print 'Comments ready'.
# Your code:
  #This is a single line comment and here is another type of comment
       """
          I am HAMK Student.
         This is the example of multiple line.
       """
       print("Comments ready")
# TODO


# Task 4 — Three variables & types
# Goal: name (str), age (int), is_student (bool). Print each and its type.
# Your code:
name= "Pradeep Sapkota"
age= 20
is_student=True
print(name, type(name))
print(age, type(age))
print(is_student, type(is_student))
# TODO


# Task 5 — String building
# Goal: Store first and last name, then print 'Hello, my name is <First Last>.'
# Your code:
first_name = "Pradeep"
last_name = "Sapkota"
print("Hello, my name is " , first_name , " " , last_name , ".")
# TODO


# ------------------------------------------------
# Easy (6–10) — input, casting, arithmetic
# ------------------------------------------------

# Task 6 — Your greeting
# Goal: Ask for name with input() and print 'Hello, <name>!'.
# Your code:
name= input("What is your name?")
print("Hello, ",name,"!")
# TODO


# Task 7 — Age next year
# Goal: Ask for age (input), convert to int, add 1, print result.
# Your code:
age=int(input("What is your age?"))
age = age+1
print("Your next year age is:", age)
# TODO


# Task 8 — Mini adder
# Goal: Ask two numbers (input), convert to float, print their sum.
# Your code:
a= float(input("Enter first number:"))
b= float(input("Enter second number:"))
c=a+b
print("The sun of number is:",c)
# TODO


# Task 9 — Type casting pitfalls
# Goal: Given s = "42" and t = "3.5", print int(s), float(s), float(t)
# and explain in a comment why int(t) would error.
# Your code:
s = "42"
t = "3.5"
print(int(s))
print(float(s))    
print(float(t))    
# int(t) would error because "3.5" is not a valid integer string.
# TODO


# Task 10 — Rectangle area & perimeter
# Goal: Ask for width and height (floats). Compute area and perimeter.
# Your code:
width=float(input("Enter the value of width:"))
height=float(input("Enter the value of height:"))
Area= width*height
perimeter= 2*(width + height)
print("area:", Area)
print("perimeter:", perimeter)
# TODO


# ------------------------------------------------
# Core (11–15) — operators, comparison, precedence
# ------------------------------------------------

# Task 11 — Calculator v1
# Goal: Ask two numbers (floats). Print sum, diff, product, / and //.
# Your code:
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Sum:", a+b)
print("Diff:", a-b)
print("Product:", a*b)
print("Division:", a/b)
print("Floor division:", a//b)
# TODO


# Task 12 — Comparison checks
# Goal: Ask two integers a and b. Print results of ==, !=, <, >, <=, >=.
# Your code:
a = int(input("Enter integer: "))
b = int(input("Enter integer: "))
print("a == b:", a==b) #is equal to
print("a != b:", a!=b) #is not equal to
print("a < b:", a<b) #is samller than
print("a > b:", a>b) #is bigger than
print("a <= b:", a<=b) #is smaller and equal than
print("a >= b:", a>=b) #is equal and bigger than
# TODO


# Task 13 — Which is bigger?
# Goal: Ask two integers and print: first is larger / smaller / both equal.
# Your code:
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
if a > b:
    print("First number is larger")
elif a < b:
    print("First number is smaller")
else:
    print("Both equal")
# TODO


# Task 14 — Precedence puzzle
# Goal: Compute expressions without and with parentheses (see spec).
#   1) 2 + 3 * 4
#   2) 10 / 2 + 3
#   3) 5 + 2 * 3 ** 2
# Then repeat with parentheses to force different results.
# Your code:
print(2 + 3 * 4)          # 14
print((2 + 3) * 4)        # 20
print(10 / 2 + 3)         # 8.0
print(10 / (2 + 3))       # 2.0
print(5 + 2 * 3 ** 2)     # 23
print((5 + 2) * 3 ** 2)   # 63

# TODO


# Task 15 — Receipt line
# Goal: Ask for item (str) and price (float). Print: 'Item: X | Price: Y €'
# Your code:
X = input("Enter item: ")
Y = float(input("Enter price: "))
print("Item:", X, "| Price:", Y, "€")
# TODO


# ------------------------------------------------
# Applied (16–18) — precedence in context
# ------------------------------------------------

# Task 16 — Temperature converter
# Goal: Ask for Celsius (float). Print Fahrenheit using F = C * 9/5 + 32.
# Your code:
C= float(input("Enter the temperature in Celsius:"))
F= C*9/5 +32
print("The temperature in Faherenheit is: ",F)
# TODO


# Task 17 — Shopping cart (precedence focus)
# Goal: Ask price1 (float), price2 (float), qty2 (int), discount (%) (int).
# Compute:
#   total_no_discount = price1 + price2 * qty2
#   total_with_discount = (price1 + price2 * qty2) * (1 - discount/100)
# Also compute a WRONG parenthesized version to compare.
# Your code:
price1 = float(input("Enter price1: "))
price2 = float(input("Enter price2: "))
qty2 = int(input("Enter qty2: "))
discount = int(input("Enter discount %: "))
total_no_discount = price1 + price2 * qty2
total_with_discount = (price1 + price2 * qty2) * (1 - discount/100)
wrong_total = ((price1 + price2) * qty2) * (1 - discount/100)
print("No discount:", total_no_discount)
print("With discount:", total_with_discount)
print("Wrong total (for comparison):", wrong_total)
# TODO


# Task 18 — Simple BMI
# Goal: Ask weight_kg and height_m (floats). Compute bmi = kg / (m ** 2).
# Print BMI with two decimals.
# Your code:
weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in m: "))
bmi = weight / (height ** 2)
print("BMI:", bmi)
# TODO


# ------------------------------------------------
# Integrative (19–20) — multi-step & precedence
# ------------------------------------------------

# Task 19 — User card
# Goal: Ask first_name, last_name, year_of_birth (int), and city.
# Compute age as (2025 - year_of_birth). Print '<LastName, FirstName> - Age: X - City: Y'
# Your code:
first_name=input ("Enter your first name: ")
last_name=input ("Enter your last name: ")
year_of_birth= int(input("Enter your date of birth: "))
city= input("Enter your city name ")
age=2025 - year_of_birth
print("Last Name:", last_name, " First Name:",first_name, " - Age:", age, "- City:", city)
# TODO


# Task 20 — Operator showdown (paper first)
# Goal: Predict results in comments, then print actual results for:
#   (10 - 3) * 2 + 5 ** 2 // 3
#   100 / 5 + 2 * 3 ** 2 - (8 % 3)
#   (7 + 3) > 2 * 5
# Explain which operators applied first.
# Your code:
#(10-3)*2+5**2//3
#First Parentheses: (10 - 3) = 7
#Second Exponentiation: 5 ** 2 = 25
#Third Multiplication and floor division left to right: 7 * 2 = 14, 25 // 3 = 8
#Fourth Addition: 14 + 8 = 22
print((10 - 3) * 2 + 5 ** 2 // 3) #Actual result: 22
#   100 / 5 + 2 * 3 ** 2 - (8 % 3)
#First Paraenthese: (8%3) = 2
#Second Exponnentiation: 3**2 = 9
#Third Multiplication and division left to right: 100 / 5 = 20, 2 * 9 = 18
#Fourth Addition/subtraction left to right: 20.0 + 18 = 38, 38 - 2 = 36
print(100 / 5 + 2 * 3 ** 2 - (8 % 3))  # Actual result: 36.0

#(7 + 3) > 2 * 5
# First Parentheses: (7 + 3) = 10
# Second Multiplication: 2 * 5 = 10
# Third Comparison: 10 > 10 = False
print((7 + 3) > 2 * 5)  # Actual result: False
# TODO


# ===============================================
# End of file — ensure ALL tasks above are done.
# Save as: Pradeep_Sapkota_week1_exercises.py and submit to teacher.
# ===============================================
