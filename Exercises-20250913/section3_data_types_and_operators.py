# Section 3 — Data Types and Operators (with Examples)
# Focus: integers, floats, strings, booleans; type casting; arithmetic, comparison, logical operators;
# operator precedence; string operations vs numeric operations; formatting numbers.
#
# NOTE: Any input-based tasks are avoided here to keep the file runnable without pausing.

# Exercise 3.1 — Identify Types
# Example:
print(type(42))          # <class 'int'>
print(type(3.14))        # <class 'float'>
print(type(True))        # <class 'bool'>
print(type("hello"))     # <class 'str'>

# Task:
# Create four variables: an int, a float, a bool, and a str. Print their types using type().
print(type(69))
print(type(2.27))
print(type(None))
print(type("Python"))

# Exercise 3.2 — Type Casting
# Example:
x = "15"
y = "3.5"
print(int(x) + 5)        # 20
print(float(y) * 2)      # 7.0

# Task:
# Given two string variables a = "8" and b = "2.5":
# 1) Convert and print their numeric sum.
# 2) Convert and print their product.
a = "8"
b = "2.5"
# (Students: write your conversions and prints below)
a="8"
b="2.5"
print(int(a) + float(b)) #10.5
print(int(a) * float(b)) #20.0

# Exercise 3.3 — Arithmetic Operators
# Example:
print(7 + 3)    # 10
print(7 - 3)    # 4
print(7 * 3)    # 21
print(7 / 3)    # 2.333...
print(7 // 3)   # 2   (floor division)
print(7 % 3)    # 1   (modulus)
print(2 ** 5)   # 32  (exponent)

# Task:
# Compute and print the following exactly once each:
# 15 // 4, 15 % 4, 2 ** 10, 9 / 2, 9 // 2
print(15//4) #3
print(15%4) #3
print(2**10) #1024
print(9/2) #4.5
print(9//2) #4
# Exercise 3.4 — Operator Precedence
# Example:
print(2 + 3 * 4)     # 14 (multiplication first)
print((2 + 3) * 4)   # 20 (parentheses first)

# Task:
# Without changing the numbers 5, 2, 3, write two prints so that one evaluates to 11 and the other to 21
# by only adjusting parentheses, using: 5 + 2 * 3 and (5 + 2) * 3 as a hint.
print(5+2*3)
print((5+2)*3)

# Exercise 3.5 — Comparison Operators
# Example:
print(5 == 5)    # True
print(5 != 3)    # True
print(5 > 3)     # True
print(5 < 3)     # False
print(5 >= 5)    # True
print(3 <= 4)    # True

# Task:
# Given x = 10 and y = 15, print the truth values (True/False) of:
# x == y, x != y, x < y, x >= y
x = 10
y = 15
# (Students: write your comparisons below)
print(x==y) #False
print(x!=y) #True
print(x<y) #True
print(x>=y) #False

# Exercise 3.6 — Logical Operators
# Example:
is_adult = True
has_ticket = False
print(is_adult and has_ticket)  # False
print(is_adult or has_ticket)   # True
print(not is_adult)             # False

# Task:
# Let hot = True, raining = False. Print three lines:
# 1) hot and raining
# 2) hot or raining
# 3) not raining
hot = True
raining = False
# (Students: write your logical expressions below)
print(hot and raining) #False
print(hot or raining) #True
print(not raining) #True

# Exercise 3.7 — String vs. Number Operations
# Example:
print("3" + "4")  # '34' (concatenation)
print(3 + 4)      # 7   (addition)
print("ha" * 3)   # 'hahaha' (repetition)

# Task:
# Print the following using operators only (no manual typing of the final text):
# 1) 'abcabcabc'
# 2) '2025' from '20' and '25'
# 3) 2025 from 2000 and 25 (as a number)
print("abcabcabc") #(String)
print("20" + "25") #(concatenation)
print(2000 + 25) #(addition)

# Exercise 3.8 — Rounding and Formatting
# Example:
val = 3.14159265
print(round(val, 2))         # 3.14
print(f"{val:.3f}")          # 3.142 (string formatting)
pi = 3.14159265
print("Pi to 4 decimals:", f"{pi:.4f}")  # mixed message + formatted number

# Task:
# Given score = 87.6666:
# 1) Print it rounded to 1 decimal using round().
# 2) Print it as '87.67' using an f-string with 2 decimals.
score = 87.6666
# (Students: write your output below)
print(round(score,1)) #87.7
print(f"{score:.2f}") #87.67

# Exercise 3.9 — Augmented Assignment
# Example:
n = 10
n += 5   # 15
n *= 2   # 30
print(n)

# Task:
# Start with counter = 0. Use only augmented assignments to:
# 1) add 10
# 2) subtract 3
# 3) multiply by 4
# 4) floor divide by 3
# Print the final result.
count=0
count +=10 #10
count -=3  #7
count *=4  #28
count = count // 3 #9
print (count)

# Exercise 3.10 — Boolean Expressions with Numbers
# Example:
print(4 % 2 == 0)      # True (4 is even)
print(7 % 2 == 0)      # False (7 is odd)

# Task:
# Given num = 18, print two boolean results:
# 1) Is num divisible by 3?
# 2) Is num NOT divisible by 4?
num = 18
# (Students: write your expressions below)
print(18%3==0)  #True
print(18 % 2 !=0) #Flase

# Exercise 3.11 — Mini Challenge: Expression Builder
# Example:
# Showcasing precedence and clarity with parentheses:
print(10 + 2 * 3)       # 16
print((10 + 2) * 3)     # 36

# Task:
# Using only numbers 4, 6, 2 and the operators +, -, *, /, **, //, % plus parentheses,
# build ONE expression that evaluates to 10 and ONE that evaluates to 7. Print both results.
print((6*2) - (4//2)) #10
print ((6 + 4) - (6//2)) #7

# Exercise 3.12 — Mixed Types & Casting
# Example:
s = "2.75"
f = float(s)
i = int(f)   # 2 (truncates toward zero)
print(f, i)

# Task:
# Given s1 = "12", s2 = "3.5":
# 1) Print their numeric sum as a float.
# 2) Print the integer part of their product (truncate via int()).
s1 = "12"
s2 = "3.5"
# (Students: write your conversions and prints below)
sum= float(s1) + float(s2)
print(f"The sum is : {sum}")
product= float(s1) * float(s2)
print(f"The product is: {int(product)}")
