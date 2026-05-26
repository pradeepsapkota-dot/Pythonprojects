
# =============================================
# Mega Practice — Easy Input-Based Exercises (with Examples)
# =============================================
# Each exercise now includes a short Example before the Task.
# Examples use fixed values (no input()) so this file runs end-to-end without pausing.
# Students: write your solutions under each TODO using input() as requested.

# ------------------------------------------------
# 1) Greet by name
# Example:
name = input("Your name please: ")
print(f"Hello, {name}!")
# TASK: Ask the user for their name and print: Hello, <name>!
# TODO:
n=input("Enter your name: ")
print(f"Hello, {name}!")


# ------------------------------------------------
# 2) Age next year
# Example:
age = int(input("Your age please: "))
print(f"Next year you will be {age + 1}.")
# TASK: Ask "How old are you?" (int). Print: Next year you will be X.
# TODO:
ae=int(input("Enter your age: "))
print(f"Next year you will be {ae+1}")

# ------------------------------------------------
# 3) Sum of two integers
# Example:
a = int(input("Introduce value of a: "))
b =int(input("Introduce value of b: "))

print("Sum:", a + b)
# TASK: Ask for two integers and print their sum.
# TODO:
a = int(input("Introduce value of a: "))
b =int(input("Introduce value of b: "))
print("Sum:", a + b)

# ------------------------------------------------
# 4) Simple average
# Example:
a = float(input("Introduce value of a: "))
b =float(input("Introduce value of b: "))
c = float(input("Introduce value of a: "))
print(f"Average: {(a+b+c)/3:.2f}")
# TASK: Ask for three floats and print the average with two decimals.
# TODO:


# ------------------------------------------------
# 5) Celsius to Fahrenheit
# Example:
c = float(input("Introduce value in celcius: "))
print(f"Fahrenheit: {c * 9/5 + 32:.1f}")
# TASK: Ask for Celsius (float). Print: Fahrenheit: <value> with 1 decimal.
# TODO:


# ------------------------------------------------
# 6) Rectangle area
# Example:
w = float(input("Introduce value of width: "))
h = float(input("Introduce value of height: "))

print(f"Area = {w*h} m^2")
# TASK: Ask width and height (floats). Print: Area = <area> m^2
# TODO:


# ------------------------------------------------
# 7) Greeting with title-case
# Example:

raw_name = input("Your name please in title-case (NOT CAPITAL): ")
print(f"Welcome, {raw_name.title()}!")
# TASK: Ask for a first name (string). Print: Welcome, <TitleCaseName>!
# TODO:


# ------------------------------------------------
# 8) Even or odd
# Example:

n = int(input("Introduce a number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")
    
print("Even" if n % 2 == 0 else "Odd")
# TASK: Ask for an integer. Print "Even" if even else "Odd".
# TODO:


# ------------------------------------------------
# 9) Compare two numbers
# Example:
x, y = 10, 15
print("a is bigger" if x > y else "b is bigger" if y > x else "equal")
# TASK: Ask for two integers a and b. Print who is bigger or equal.
# TODO:


# ------------------------------------------------
# 10) Password check (case-insensitive)
# Example:
pwd = "HaMk"
print("Access granted" if pwd.lower() == "hamk" else "Denied")
# TASK: Ask for a password. If it equals 'hamk' (any case), print "Access granted", else "Denied".
# TODO:


# ------------------------------------------------
# 11) String length
# Example:
word = "Python"
print("Length:", len(word))
# TASK: Ask for a word. Print: Length: <number of characters>.
# TODO:


# ------------------------------------------------
# 12) Repeat text
# Example:
word, n = "ha", 3
print(word * n)
# TASK: Ask for a word and an integer n. Print the word repeated n times (no spaces).
# TODO:


# ------------------------------------------------
# 13) First and last character
# Example:
w = "robot"
print(w[0], w[len(w)-1])
# TASK: Ask for a word (assume length >= 1). Print the first and the last character.
# TODO:


# ------------------------------------------------
# 14) Safe division
# Example:
num, den = 10.0, 0.0
print("Cannot divide" if den == 0 else num/den)
# TASK: Ask for numerator and denominator (floats). If denominator is 0, print "Cannot divide", else quotient.
# TODO:


# ------------------------------------------------
# 15) Grade category
# Example:
score = 86
print("A" if score>=90 else "B" if score>=80 else "C" if score>=70 else "D" if score>=60 else "F")
# TASK: Ask for a score (0–100). Print A/B/C/D/F as per thresholds.
# TODO:


# ------------------------------------------------
# 16) Tip calculator
# Example:
bill, pct = 20.0, 10.0
total = bill + bill * (pct/100)
print(f"Total: {total:.2f}")
# TASK: Ask for bill (float) and tip percent (float). Print total with 2 decimals.
# TODO:


# ------------------------------------------------
# 17) Join first and last name
# Example:
first, last = "Ada", "Lovelace"
print(f"Full name: {first} {last}")
# TASK: Ask for first and last name separately. Print: Full name: <first last>
# TODO:


# ------------------------------------------------
# 18) Count vowels
# Example:
text = "HELlo"
vowels = "aeiou"
count = sum(1 for ch in text.lower() if ch in vowels)
print("Vowels:", count)
# TASK: Ask for a word (any case). Count a,e,i,o,u ignoring case and print the count.
# TODO:


# ------------------------------------------------
# 19) Times table line
# Example:
n = 4
print(f"{n} x 5 = {n*5}")
# TASK: Ask for n (int). Print: n x 1..10 lines.
# TODO:


# ------------------------------------------------
# 20) Sum from 1 to n
# Example:
n = 5
print("Sum:", sum(range(1, n+1)))
# TASK: Ask for n (int >= 1). Use a loop to sum 1..n and print.
# TODO:


# ------------------------------------------------
# 21) Count down
# Example:
n = 3
while n > 0:
    print(n)
    n -= 1
print("Go!")
# TASK: Ask for n (int). Print a countdown n..1 then "Go!".
# TODO:


# ------------------------------------------------
# 22) Guessing hint
# Example:
secret, guess = 10, 7
print("Higher" if guess < secret else "Lower" if guess > secret else "Correct")
# TASK: Ask for a secret number (int) and a guess (int). Print "Higher", "Lower", or "Correct".
# TODO:


# ------------------------------------------------
# 23) Minimum of three (no min())
# Example:
a, b, c = 9, 2, 5
m = a
if b < m: m = b
if c < m: m = c
print("Min:", m)
# TASK: Ask for three integers and print the smallest using ifs.
# TODO:


# ------------------------------------------------
# 24) Simple login
# Example:
u, p = "student", "1234"
print("Access" if (u=="student" and p=="1234") else "Denied")
# TASK: Ask for username and password. Access only if username == "student" and password == "1234".
# TODO:


# ------------------------------------------------
# 25) Word contains letter
# Example:
w, ch = "hamk", "a"
print(ch in w)
# TASK: Ask for a word and a single character. Print True if char is in word, else False.
# TODO:


# ------------------------------------------------
# 26) Replace spaces with hyphens
# Example:
s = "hello world from hamk"
print(s.replace(" ", "-"))
# TASK: Ask for a sentence and print it with spaces replaced by '-'.
# TODO:


# ------------------------------------------------
# 27) Clean surrounding spaces
# Example:
messy = "   data  "
print(messy.strip())
# TASK: Ask for input with extra spaces. Print it stripped.
# TODO:


# ------------------------------------------------
# 28) Title formatting
# Example:
name = "joHN dOE"
print(name.title())
# TASK: Ask for a name with random casing. Print it in Title Case.
# TODO:


# ------------------------------------------------
# 29) BMI checker
# Example:
w, h = 80.0, 1.75
bmi = w / (h*h)
print(f"BMI: {bmi:.1f}", "Overweight" if bmi>=25 else "Ok")
# TASK: Ask for weight (kg) and height (m). Compute BMI (1 decimal). If BMI >= 25 -> "Overweight" else "Ok".
# TODO:


# ------------------------------------------------
# 30) Leap-ish check (simple)
# Example:
year = 2024
print("Maybe leap" if year % 4 == 0 else "Common")
# TASK: Ask for a year (int). If divisible by 4 -> "Maybe leap", else "Common".
# TODO:


# ------------------------------------------------
# 31) Count occurrences
# Example:
s, pat = "statistics", "st"
print("Count:", s.count(pat))
# TASK: Ask for a sentence and a short pattern. Print how many times the pattern appears using .count().
# TODO:


# ------------------------------------------------
# 32) Uppercase echo
# Example:
line = "hello there"
print(line.upper())
# TASK: Ask for a line and print it back in UPPERCASE.
# TODO:


# ------------------------------------------------
# 33) Currency converter (EUR->USD)
# Example:
euros, rate = 10.0, 1.08
print(f"USD: {euros*rate:.2f}")
# TASK: Ask for euros (float) and rate (float). Print USD = euros * rate (2 decimals).
# TODO:


# ------------------------------------------------
# 34) Number sign
# Example:
x = -3.5
print("Positive" if x>0 else "Zero" if x==0 else "Negative")
# TASK: Ask for a number (float). Print "Positive", "Zero", or "Negative".
# TODO:


# ------------------------------------------------
# 35) Multiples of 3 from 1..n
# Example:
n = 10
for i in range(1, n+1):
    if i % 3 == 0:
        print(i)
# TASK: Ask for n (int). Print all multiples of 3 from 1 to n inclusive (one per line).
# TODO:


# ------------------------------------------------
# 36) Keep asking until non-empty
# Example:
samples = ["", "   ", "Hi"]
# Simulated check:
for s in samples:
    if s.strip():
        print("Thanks!")
        break
# TASK: Repeatedly ask "Enter something:" until user enters non-empty (after .strip()). Then print "Thanks!".
# TODO:


# ------------------------------------------------
# 37) Password strength (very basic)
# Example:
pwd = "abc12345"
has_digit = any(ch.isdigit() for ch in pwd)
print("OK" if len(pwd)>=8 and has_digit else "Weak")
# TASK: Ask for a password. If length >= 8 and it has a digit, print "OK"; else "Weak".
# TODO:


# ------------------------------------------------
# 38) Sum of n inputs
# Example:
nums = [1.0, 2.5, 3.5]
total = 0.0
for v in nums:
    total += v
print("Sum:", total)
# TASK: Ask how many numbers (int k). Then read k numbers (float) and print their sum.
# TODO:


# ------------------------------------------------
# 39) Factorial (loop)
# Example:
n = 5
fact = 1
for i in range(1, n+1):
    fact *= i
print("Factorial:", fact)
# TASK: Ask for n (int >= 0). Compute n! with a loop. Print the result.
# TODO:


# ------------------------------------------------
# 40) Function: add two ints
# Example:
def add(a, b): 
    return a + b
print("Sum:", add(2, 3))
# TASK: Define add(a, b) that returns sum. Ask two ints, call add, print the result.
# TODO:


# ------------------------------------------------
# 41) Function: is_even
# Example:
def is_even(n): 
    return n % 2 == 0
print(is_even(10))
# TASK: Define is_even(n) -> True if even else False. Ask for n and print the result.
# TODO:


# ------------------------------------------------
# 42) Function: greet(name)
# Example:
def greet(name): 
    print(f"Hello, {name}!")
greet("Ernesto")
# TASK: Define greet(name) that prints "Hello, <name>!". Ask the user and call it.
# TODO:


# ------------------------------------------------
# 43) Function: circle area
# Example:
def circle_area(r):
    return 3.14159 * r * r
print(f"Area: {circle_area(2.0):.2f}")
# TASK: Define circle_area(r) using 3.14159. Ask for r (float), print area with 2 decimals.
# TODO:


# ------------------------------------------------
# 44) Function + branching
# Example:
def grade_letter(score):
    if score>=90: return "A"
    elif score>=80: return "B"
    elif score>=70: return "C"
    elif score>=60: return "D"
    else: return "F"
print(grade_letter(83))
# TASK: Define grade_letter(score). Ask for score, print grade_letter(score).
# TODO:


# ------------------------------------------------
# 45) FizzBuzz (short range)
# Example:
n = 15
for i in range(1, n+1):
    if i%3==0 and i%5==0: print("FizzBuzz")
    elif i%3==0: print("Fizz")
    elif i%5==0: print("Buzz")
    else: print(i)
# TASK: Ask for n (<= 30). Implement FizzBuzz from 1..n.
# TODO:


# ------------------------------------------------
# 46) Count digits in text
# Example:
s = "A1b2c#"
print(sum(1 for ch in s if ch.isdigit()))
# TASK: Ask for text. Count how many characters are digits (use .isdigit()). Print the count.
# TODO:


# ------------------------------------------------
# 47) Running total until 'stop'
# Example:
samples = ["2", "3.5", "stop"]
total = 0.0
for t in samples:
    if t.lower() == "stop":
        break
    total += float(t)
print("Total:", total)
# TASK: Repeatedly ask for a number or 'stop'. Keep a running total and print it at the end.
# TODO:


# ------------------------------------------------
# 48) Unique words (basic)
# Example:
sent = "one two two three"
unique = set(sent.split())
print("Unique words:", len(unique))
# TASK: Ask for a short sentence. Split by spaces and print how many UNIQUE words it has.
# TODO:


# ------------------------------------------------
# 49) Word censor (very simple)
# Example:
s = "This is bad news."
print(s.replace("bad", "***"))
# TASK: Ask for a sentence. Replace 'bad' with '***' (case-insensitive is acceptable via lower()+simple logic).
# TODO:
s=input("Enter a sentence: ")


# ------------------------------------------------
# 50) Summarize purchase
# Example:
item, price, qty = "Pen", 1.25, 4
print(f"{item} x {qty} = €{price*qty:.2f}")
# TASK: Ask for item name (str), price (float), qty (int). Print: "<item> x <qty> = €<total>" (2 dec).
# TODO:
