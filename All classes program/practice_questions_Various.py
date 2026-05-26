"""PRACTICE QUESTION BANK — TEXT VERSION
=====================================

1) STRINGS — COUNT WORDS & LONGEST WORD
---------------------------------------
Q1.1
Write a program that asks the user to enter a sentence.
Print the number of words and the shortest word.
Example
Enter a sentence: Learning Python improves problem solving
Number of words: 5
shortest word: Python"""
a=input("Enter a sentence: ")
word=a.split()
b=len(word)
shortest=min(word,key = len)
print("Number of words: ",b)
print("shortest word: ",shortest)

"""Q1.2
Write a program that asks the user to enter a sentence.
Print the number of words and the longest word.
Example
Enter a sentence: Consistency beats intensity over time
Number of words: 5
Longest word: Consistency

Q1.3
Write a program that asks the user to enter a sentence.
Print the number of words and the longest word.
Example
Enter a sentence: Data-driven decisions create value
Number of words: 4
Longest word: Data-driven

Q1.4
Write a program that asks the user to enter a sentence.
Print the number of words and the longest word.
Example
Enter a sentence: Practice makes progress not perfection
Number of words: 6
Longest word: perfection


2) MULTIPLE-SELECT — VALID PYTHON VARIABLE NAMES
------------------------------------------------
Q2.1
Which of the following are valid Python variable names? (Select all that apply)
a. total_2025 = 0 #correct
b. first-name = "Ana" #Not (cannot use hypen)
c. _count = 3 #correct
d. break = 1   #Not (function)
e. price$ = 9.99 #Not (special character)
f. price_per_unit = 1.2 #Correct
g. Var = 5 #Correct
h. 3points = 3  #Not (number cannot be at top)

Q2.2
Which of the following are valid Python variable names? (Select all that apply)
a. userName = "Ali"
b. user name = "Ali"
c. __cache = {}  #Correct (can use two_)
d. €rate = 0.05
e. max_value = 100
f. class = "A"
g. x2 = 7
h. value-avg = 1.5

Q2.3
Which of the following are valid Python variable names? (Select all that apply)
a. result = None
b. total% = 10
c. _temp1 = -5
d. 0index = 0
e. avg_score = 88
f. for = 2
g. name_ = "Kai"
h. grade-level = "B"

Q2.4
Which of the following are valid Python variable names? (Select all that apply)
a. MY_VALUE = 1
b. my value = 1
c. dataSet1 = []
d. month# = 10
e. __init__ = "ok"
f. rate-per-hour = 20
g. _ = 42
h. 12dozen = 144


3) FUNCTION + I/O — BMI
-----------------------
Q3.1
Create a function calculate_bmi(weight, height) that returns BMI = weight / height^2.
Ask the user for weight (kg) and height (m), then print the BMI with 1 decimal.
Example
Enter your weight in kg: 63
Enter your height in meters: 1.70
Your BMI is 21.8"""
def calculate_bmi(weight, height):
    return  weight / height**2
w=float(input("Enter your weight: "))
h=float(input("Enter your height: "))
bmi=calculate_bmi(w,h)
print(f"Your BMI is {bmi:.1f}")

"""Q3.2
Create calculate_bmi(weight, height) and print BMI with 1 decimal.
Example
Enter your weight in kg: 80
Enter your height in meters: 1.82
Your BMI is 24.2

Q3.3
Create calculate_bmi(weight, height) and print BMI with 1 decimal.
Example
Enter your weight in kg: 55
Enter your height in meters: 1.60
Your BMI is 21.5

Q3.4
Create calculate_bmi(weight, height) and print BMI with 1 decimal.
Example
Enter your weight in kg: 95
Enter your height in meters: 1.90
Your BMI is 26.3


4) MCQ — ARITHMETIC EXPRESSIONS
-------------------------------
Q4.1
What is the result of the expression?
result = ((12 - 4 * 2) ** 2 + 6 ** 2 / 3 + 7 - 2 * 5 + 2) / 2
a. 10
b. 9.0
c. 8
d. 12.5
e. 14
f. 7.5
g. 11
h. 6

Q4.2
What is the result of the expression?
result = (3 ** 3 + 18 / 3 - 4 * 2 + (5 - 2) ** 2)
a. 19
b. 18.0
c. 20
d. 17
e. 16.0
f. 22
g. 21
h. 15

Q4.3
What is the result of the expression?
result = (25 // 4 + 25 % 4) * 2 - 3
a. 11
b. 12
c. 13
d. 14
e. 9
f. 7
g. 10
h. 8

Q4.4
What is the result of the expression?
result = ( (2 + 3) * 4 - 5 ** 2 ) / 5 + 1.5
a. 0.5
b. 1.5
c. 2.0
d. 3.5
e. 4.0
f. 2.5
g. 1.0
h. 0.0


5) FUNCTION + I/O — FACTORIAL
-----------------------------
Q5.1
Create a function factorial(n) that returns n!.
Ask the user for a number and print: The factorial of X is Y.
Example
Enter a number: 6
The factorial of 6 is 720"""
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
a=int(input("Enter a number: "))
fact=factorial(a)
print(f"The factorial of {a} is {fact} ")

"""Q5.2
Create factorial(n) and print the result for user input.
Example
Enter a number: 4
The factorial of 4 is 24"""
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
b=int(input("Enter a number: "))
fact= factorial(b)
print(f"The factorial of {b} is {fact}")

"""Q5.3
Create factorial(n) and print the result for user input.
Example
Enter a number: 7
The factorial of 7 is 5040

Q5.4
Create factorial(n) and print the result for user input.
Example
Enter a number: 3
The factorial of 3 is 6


6) FUNCTION + I/O — IS PRIME
----------------------------
Q6.1
Write is_prime(p) that returns True if p is prime.
Ask the user for a number and print whether it’s prime.
Example
Enter a number: 11
11 is a prime number."""
def is_prime(p):
    if p<=1:
        return False
    for i in range(2,p):
        if p%i==0:
            return False
    return True
a=int(input("Enter a number: "))
if is_prime(a):
    print(f"{a} is a prime number")
else:
    print(f"{a} is not a prime number")
"""Q6.2
Write is_prime(p) and use it to report if the user number is prime.
Example
Enter a number: 12
12 is not a prime number.

Q6.3
Write is_prime(p) and use it to report if the user number is prime.
Example
Enter a number: 97
97 is a prime number.

Q6.4
Write is_prime(p) and use it to report if the user number is prime.
Example
Enter a number: 1
1 is not a prime number.


7) LOOPS — MULTIPLICATION TABLE
-------------------------------
Q7.1
Write a program that asks for a number and prints its multiplication table up to 12.
Example
Enter a number: 7
7 x 1 = 7
...
7 x 12 = 84"""
a=int(input("Enter a number: "))
for i in range(1,13):
    c=a*i
    print(f"{a}x{i} = {c}")

"""Q7.2
Write a program that asks for a number and prints the table up to 10.
Example
Enter a number: 4
4 x 1 = 4
...
4 x 10 = 40

Q7.3
Write a program that asks for a number and prints the table up to 15.
Example
Enter a number: 3
3 x 1 = 3
...
3 x 15 = 45

Q7.4
Write a program that asks for a number and prints the table up to 9.
Example
Enter a number: 9
9 x 1 = 9
...
9 x 9 = 81


8) CONDITIONS — PASS/FAIL
-------------------------
Q8.1
Write a program that asks for a test score and prints:
“Pass” if score ≥ 60, otherwise “Fail”.
Example
Enter your test score: 59
Fail"""

"""Q8.2
Write a program that asks for a test score and prints:
“Pass” if score ≥ 50, otherwise “Fail”.
Example
Enter your test score: 88
Pass

Q8.3
Write a program that asks for a test score and prints:
“Pass” if score ≥ 70, otherwise “Fail”.
Example
Enter your test score: 65
Fail

Q8.4
Write a program that asks for a test score and prints:
“Pass” if score ≥ 40, otherwise “Fail”.
Example
Enter your test score: 40
Pass


9) F-STRINGS — GREETING
-----------------------
Q9.1
Write a program that asks the user for their name and age, then prints using an f-string:
Hello <name>, you are <age> years old!
Example
Enter your name: Lina
Enter your age: 22
Hello Lina, you are 22 years old!"""

"""Q9.2
Same as above, but include the current year as a variable and print:
Hello <name>, you are <age> years old in <year>!
(You can hardcode the year.)

Q9.3
Ask for first name and last name separately, then print:
Hello <first> <last>, you are <age> years old!

Q9.4
Ask for name and favorite language, then print:
Hello <name>, you are <age> and you love <language>!
"""