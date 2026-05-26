# ===============================================
# Week 2 — Basics of Programming with Python — Week: Control Flow & Loops - Template
# Exercise Pack (14 topics × 4 exercises each = 56 tasks)
# ===============================================
# Name: Pradeep Sapkota
# Student Email: amk1009898@student.hamk.fi
# Student ID Number: 2501553
# Date: 06.09.2025
# File: 2
#
# Instructions:
# - Work from TOP to BOTTOM.
# - Write ALL your solutions in THIS file.
# - Do NOT delete the task headers.
# - Add short comments explaining your logic.
# - Run the file frequently to test as you go.
# - You can run sections independently by commenting others.
# - Keep your code readable and add brief comments where helpful.
# - When finished, save as: YOUR_NAME_week1_exercises.py and submit.
# ===============================================



# ============================================================
# 1) Python – Control Flow (Intro)
# ============================================================

# 1.1 Print numbers 1..10 in order.
# TODO:
for n in range(1, 11):
    print(n)

# 1.2 For each number 1..10, print 'Even' or 'Odd'.
# TODO:
for i in range(1,11):
    if(i%2==0):
        print("Even")
    else:
        print("Odd")
    


# 1.3 Use a loop to print the multiplication table of 5 (from 1×5 to 10×5).
# TODO:
for i in range(1, 11):
    print(f"{i} × 5 = {i * 5}")


# 1.4 Print all numbers from 1..20 that are divisible by 3.
# TODO:
for i in range(1,21):
    if(i%3==0):
        print(i)


# ============================================================
# 2) Python – Decision Making
# ============================================================

# 2.1 Ask the user for a number; print 'Positive' or 'Negative' (treat 0 as 'Zero').
# TODO:
n=float(input("Enter a number: "))
if(n>0):
    print("Positive")
elif(n==0):
    print("Zero")
else:
    print("Negative")

# 2.2 Ask age; print 'Adult' if >= 18 else 'Minor'.
# TODO:
a=int(input("Enter your age: "))
if(a>=18):
    print("Adult")
else:
    print("Minor")

# 2.3 Check if a number is divisible by both 2 and 3.
# TODO:
n=int(input("Enter a number: "))
if(n%2==0):
    print(f"The number is divisible by 2: {n}")
elif(n%3==0):
    print(f"The number is divisible by 3: {n}")
else:
    print(n)

# 2.4 Ask for a grade (0–100) and print 'Fail' (<50), 'Pass' (50–79), or 'Excellent' (>=80).
# TODO:
n=float(input("Enter your grade: "))
if(n>=80):
    print("Excellent")
elif(n>=50 and n<=79):
    print("Pass")
else:
    print("Fail")



# ============================================================
# 3) Python – if Statement
# ============================================================

# 3.1 If number > 100, print 'Big number'.
# TODO:
number=float(input("Enter a number: "))
if(number>100):
    print("Big number")

# 3.2 If name == 'Alice', print 'Hello Alice!'.
# TODO:
name=input("Enter Your Name: ")
if(name=="Alice"):
    print(f"Hello {name}")
# 3.3 If temperature (Celsius) < 0, print 'Freezing!'.
# TODO:
temperature=float(input("Enter the temperature: "))
if(temperature<0):
    print("Freezing")

# 3.4 If password == 'python', print 'Welcome!'.
# TODO:
password=input("Enter your password: ")
if(password=="python"):
    print("Welcome")

# ============================================================
# 4) Python – if-else Statement
# ============================================================

# 4.1 Even or Odd (single number).
# TODO:
n=float(input("Enter a number: "))
if(n%2==0):
    print("Even")
else:
    print("Odd")

# 4.2 Adult or Minor (age).
# TODO:
age=int(input("Enter your age: "))
if(age>=18):
    print("Adult")
else:
    print("Minor")

# 4.3 Positive vs 'Negative or Zero'.
# TODO:
n=float(input("Enter a number: "))
if(n>0):
    print("Postive")
elif(n==0):
    print("Zero")
else:
    print("Negative")

# 4.4 Grade: 'Pass' if >= 50 else 'Fail'.
# TODO:
Grade=float(input("Enter your grade: "))
if(Grade>=50):
    print("Pass")
else:
    print("Fail")


# ============================================================
# 5) Python – Nested if Statement
# ============================================================

# 5.1 Grade bands: Fail (<50), Good (50–79), Excellent (>=80).
# TODO:
Grade=float(input("Enter your Grade: "))
if(Grade>=80):
    print("Excellent")
elif(Grade>=50 and Grade<=79):
    print("Pass")
else:
    print("Fail")

# 5.2 If number is positive, also print 'Even' or 'Odd'.
# TODO:
n=float(input("Enter a number: "))
if(n>0):
    print("Postive")
    if(n%2==0):
        print("Even")
    else:
        print("Odd")
elif(n==0):
    print("Zero")
else:
    print("Negative")
# 5.3 If age >= 18, also check if >= 65 (senior citizen).
# TODO:
age=int(input("Enter your age: "))
if(age>=18 and age<65):
    print("Adult")
elif(age>=65):
    print("Senior citizen")
else:
    print("Minor")

# 5.4 If divisible by 3, check also if divisible by 5.
# TODO:
n=float(input("Enter a number: "))
if(n%3==0):
    print("It is divisible by 3: ",n)
elif(n%5==0):
    print("It is divisible by 5: ",n)
else:
    print(n)


# ============================================================
# 6) Python – Match-Case Statement (Python 3.10+)
# ============================================================

# 6.1 Input 1–7: print weekday name.
# TODO:
day = int(input("Enter a number for weekday: "))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day number")
# 6.2 Input a letter: vowel (a/e/i/o/u) or consonant.
# TODO:
n=input("Enter a letter: ")
match n:
    case 'a' | 'e' | 'i' | 'o' | 'u':
        print ("Vowel alphabet")
    case _:
        print ("Consonant alphabet")

# 6.3 Input 1–12: print month name.
# TODO:
month = int(input("Enter a number for month: "))

match month:
    case 1:
        print("January")
    case 2:
        print("February")
    case 3:
        print("March")
    case 4:
        print("April")
    case 5:
        print("May")
    case 6:
        print("June")
    case 7:
        print("July")
    case 8:
        print("August")
    case 9:
        print("September")
    case 10:
        print("October")
    case 11:
        print("November")
    case 12:
        print("December")
    case _:
        print("Invalid month number")


# 6.4 Traffic light color ('red', 'yellow', 'green') → action.
# TODO:
light = input("Enter traffic light color (red/yellow/green): ").lower()

match light:
    case "red":
        print("Stop")
    case "yellow":
        print("Get ready")
    case "green":
        print("Go")
    case _:
        print("Invalid color")

# ============================================================
# 7) Python – Loops (Intro)
# ============================================================

# 7.1 Print numbers 1..10 (any loop).
# TODO:
for i in range(1,11):
    print(i)

# 7.2 Print squares of numbers 1..5.
# TODO:
for i in range(1,6):
    print(i**2)

# 7.3 Print all even numbers between 1..20.
# TODO:
for i in range(1,21):
    if(i%2==0):
        print(i)

# 7.4 Count down from 10 to 1 using a while loop.
# TODO:
i=10
while  i>=1:
    print(i)
    i=-1


# ============================================================
# 8) Python – For Loops
# ============================================================

# 8.1 Print 'Hello' 5 times.
# TODO:
for i in range(5):
    print("Hello")

# 8.2 Print numbers 1..50 using a for loop.
# TODO:
for i in range(1,51):
    print(i)

# 8.3 Loop over the string 'Python' and print each character.
# TODO:
for ch in "Python":
    print(ch)

# 8.4 Loop over a list of fruits and print them.
# TODO:
# fruits = ['apple', 'banana', 'cherry']
fruits=["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# ============================================================
# 9) Python – for-else Loops
# ============================================================

# 9.1 Search numbers 1..10 for the value 7; print 'Found!' then break.
# If not found, print 'Not found!' (use for-else).
# TODO:
for i in range(1, 11):
    if i == 7:
        print("Found!")
        break
else:
    print("Not found!")


# 9.2 Search for number 10 in a list; print '10 exists' else '10 not found' (use for-else).
# TODO:
# nums = [2, 4, 6, 8, 12, 14]
number = [2, 4, 6, 8, 12, 14]

for n in number:
    if n == 10:
        print("10 exists")
        break
else:
    print("10 not found")

# 9.3 Print numbers 1..5 and then 'Loop complete' using for-else.
# TODO:
for i in range(1, 6):
    print(i)
else:
    print("Loop complete")

# 9.4 Ask for a name; check in list; if found 'Welcome Alice', else 'Not in the list' (for-else).
# TODO:
# names = ['Bob', 'Alice', 'Eve']
names = ['Bob', 'Alice', 'Eve']
name = input("Enter a name: ")

for n in names:
    if n == name:
        print(f"Welcome {name}")
        break
else:
    print("Not in the list")

# ============================================================
# 10) Python – While Loops
# ============================================================

# 10.1 Print numbers 1..5 with a while loop.
# TODO:
i=1
while i<=5:
    print(i)
    i +=1
# 10.2 Count down from 10 to 1.
# TODO:
i=10
while i>=1:
    print(i)
    i=-1

# 10.3 Keep asking the user for a number until they enter 0.
# TODO:
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        print("You entered 0. Stopping the loop.")
        break

# 10.4 Sum numbers 1..100 using while.
# TODO:
count = 0
i = 1
while i <= 100:
    count += i
    i += 1
print("Sum of numbers from 1 to 100 is:", count)


# ============================================================
# 11) Python – break Statement
# ============================================================

# 11.1 Print numbers 1..10 but stop at 5 using break.
# TODO:
for i in range(1,11):
    if (i==5):
        break
    print(i)
# 11.2 Keep asking the user for numbers; stop if negative.
# TODO:
while True:
    num = int(input("Enter a number (negative number to stop): "))
    if num < 0:
        print("You have entered negative number . Stopping the loop.")
        break

# 11.3 Loop through a list of fruits; stop when 'banana' is found.
# TODO:
# fruits = ['apple', 'orange', 'banana', 'grape']
fruits = ['apple', 'orange', 'banana', 'grape']
for fruit in fruits:
    if fruit == 'banana':
        print("Found banana, stopping the loop.")
        break
    print(fruit)
# 11.4 Guessing game: keep asking until correct secret number (use break).
# TODO:
# secret = 7
secret = 7

for _ in range(100):
    guess = int(input("Guess the secret number: "))
    if guess == secret:
        print("Correct! You guessed the secret number.")
        break
    else:
        print("Try again!")


# ============================================================
# 12) Python – continue Statement
# ============================================================

# 12.1 Print numbers 1..10 skipping 5 (use continue).
# TODO:
for i in range(1, 11):
    if i == 5:
        continue
    print(i)

# 12.2 Print odd numbers 1..20 (skip evens with continue).
# TODO:
for i in range(1,21):
    if i%2==0:
        continue
    print(i)

# 12.3 Loop through a string and skip vowels.
# TODO:
# s = "Programming"
s = "Programming"
vowels = "aeiou"

for char in s:
    if char in vowels:
        continue
    print(char, end="") 


# 12.4 Print numbers 1..10 but skip those divisible by 3.
# TODO:
for i in range(1,11):
    if i%3==0:
        continue
    print(i)


# ============================================================
# 13) Python – pass Statement
# ============================================================

# 13.1 Write an empty if statement with pass.
# TODO:
x = 10

if x > 5:
    pass

print("Program continues...")


# 13.2 For loop that does nothing using pass.
# TODO:
# 13.2 For loop that does nothing
for i in range(5):
    pass
print("Loop finished.")

# 13.3 Define an empty function using pass.
# TODO:
def my_function():
    pass
my_function()

print("Function called successfully.")

# 13.4 Create an empty class using pass.
# TODO:
class MyClass:
    pass
obj = MyClass()
print("Instance of MyClass created:", obj)

# ============================================================
# 14) Python – Nested Loops
# ============================================================

# 14.1 Print coordinate pairs (i, j) for i=1..3 and j=1..2.
# TODO:
for i in range(1, 4):
    for j in range(1, 3):
        print(f"({i}, {j})")

# 14.2 Print a 5×5 multiplication table using nested loops.
# TODO:
for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end="\t")
    print()

# 14.3 Print a star triangle (rows=3):
# *
# * *
# * * *
# TODO:
rows = 3
for i in range(1, rows + 1):
    print("* " * i)

# 14.4 Using nested loops, print even numbers 1..10 and their squares.
# Format: "n -> square"
# TODO:
for n in range(1, 11):
    if n % 2 == 0:
        print(f"{n} -> {n**2}")


# ========= End of Exercise Pack =========
# Tip: To test selectively, comment out other sections while developing.
