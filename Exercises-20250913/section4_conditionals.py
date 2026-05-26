# Section 4 — Conditionals (with Examples)
# Focus: if, if-else, if-elif-else, nested conditionals, Boolean logic (and/or/not),
# comparisons, boundary checks, truthy/falsy, conditional expressions, short-circuiting.
#
# NOTE: Examples are runnable; Tasks are prompts for students to implement below them.
# Avoid user input to keep this file runnable end-to-end.

# Exercise 4.1 — Basic if
# Example:
x = 7
if x > 5:
    print("x is greater than 5")

# Task:
# Create a variable temp = 22.
# If temp is greater than 20, print: "Warm day".
temp=22
if temp>20:
    print("Warm day")

# Exercise 4.2 — if–else
# Example:
n = 4
if n % 2 == 0:
    print("even")
else:
    print("odd")

# Task:
# Given a variable hours = 35:
# If hours >= 40 print "Full-time", else print "Part-time".
hours=35
if hours>=40:
    print("Full-time")
else:
    print("Part-time")

# Exercise 4.3 — if–elif–else chain
# Example:
score = 86
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

# Task:
# Using a variable pct = 72, print a letter grade using the same thresholds as above.
pct=72
if pct>=90:
    print("A")
elif pct>=80:
    print("B")
elif pct>=70:
    print("C")
elif pct>=60:
    print("D")
else:
    print("F")

# Exercise 4.4 — Combine conditions (and/or/not)
# Example:
is_member = True
has_coupon = False
if is_member or has_coupon:
    print("You get a discount!")

# Task:
# Let is_raining = True and have_umbrella = False.
# If it is raining AND you do NOT have an umbrella, print: "Take a raincoat".
is_raining = True
have_umbrella = False
if is_raining and not have_umbrella:
    print("Take a raincoat")

# Exercise 4.5 — Boundary conditions
# Example:
age = 18
if 13 <= age <= 19:
    print("Teenager")

# Task:
# With speed = 50, print "Within limit" if speed is between 30 and 60 inclusive,
# otherwise print "Out of limit".
speed=50
if 30<= speed <=60:
    print("Within limit")
else:
    print("Out of limit")
# Exercise 4.6 — Nested if
# Example:
logged_in = True
is_admin = False
if logged_in:
    if is_admin:
        print("Welcome, admin.")
    else:
        print("Welcome, user.")
else:
    print("Please log in.")

# Task:
# With day = "weekend" and weather = "sunny":
# If it's the weekend, then:
#     if weather is "sunny" -> print "Go to park"
#     else -> print "Stay in"
# Else:
#     print "Study hard"
day="weekend"
weather="sunny"
if day:
    if weather:
        print("Go to park")
    else:
        print("Stay in")
else:
    print("Study hard")

# Exercise 4.7 — Short-circuit logic (guarding)
# Example:
den = 0
num = 10
# Avoid division when denominator is zero
if den != 0 and (num / den) > 1:
    print("Greater than one")
else:
    print("Cannot divide or not greater than one")

# Task:
# Let s = "" (empty string). Use an AND condition to only call s.strip() if s is truthy.
# If s is non-empty *after* stripping, print "Has content", else print "Empty".
# (Hint: use short-circuiting to avoid unnecessary calls.)
s=" "
if s and s.strip():
    print("Has content")
else:
    print("Empty")

# Exercise 4.8 — Truthy / Falsy
# Example:
items = []
if items:
    print("Has items")
else:
    print("Empty list")

# Task:
# With msg = "   " (three spaces):
# If msg is truthy after stripping, print "Non-empty text"; else print "Blank".
msg="   "
if msg and msg.strip():
    print("Non-empty text")
else:
    print("Blank")

# Exercise 4.9 — Conditional expression (one-line if–else)
# Example:
n = 5
parity = "even" if n % 2 == 0 else "odd"
print(parity)

# Task:
# With year = 2025, create a variable century and set it to "2000s" if 2000 <= year <= 2099,
# otherwise "Other". Print century.
year=2025
a=2000 if 2000<= year <=2099 else "Other"
print("century")

# Exercise 4.10 — Case-insensitive comparison
# Example:
answer = "Yes"
if answer.lower() == "yes":
    print("Affirmative")

# Task:
# With code = "hamk":
# Check if code matches "HAMK" case-insensitively and print "Match" or "No match".
code = "hamk"
if code.upper()=="HAMK":
    print("Match")
else:
    print("No match")

# Exercise 4.11 — Min/Max with conditions
# Example:
a, b = 10, 3
bigger = a if a > b else b
print("Bigger is", bigger)

# Task:
# Let x = -4, y = 9.
# Print "Positive max" if the larger of x and y is positive, else print "Non-positive max".
x,y=-4,9
bigger = x if x>y else y
if bigger>0:
    print("Positive max")
else:
    print("Non-positive max")


# Exercise 4.12 — Multiple independent ifs vs if–elif
# Example:
t = 15
if t < 0:
    print("Freezing")
if t < 20:
    print("Cool")
# Both can run.
if t < 0:
    print("Freezing")
elif t < 20:
    print("Cool")
# Only one runs.

# Task:
# Using the variable p = 75:
# First, with two independent ifs, print ">=50" if p >= 50 and ">=70" if p >= 70.
# Then redo using if–elif so only one line prints.
p=75
if p>=50:
    print(p,">=50")
if p>=70:
    print(p,">=70")
#Both runs
if p>=70:
    print(p,">=70")
elif p>=50:
    print(p,">=50")

# Exercise 4.13 — Guard pattern for safe operations
# Example:
text = "42"
if text.isdigit():
    num = int(text)
    print(num * 2)
else:
    print("Not a number")

# Task:
# Set raw = "3.14". If raw represents an integer (only digits), print its double as int.
# Else print "Not an int".
raw="3.14"
if raw.isdigit():
    n=int(raw)
    print(n*2)
else:
    print("Not an int")

# Exercise 4.14 — Range and categories
# Example:
h = 1.72
if h < 1.5:
    cat = "short"
elif h < 1.8:
    cat = "average"
else:
    cat = "tall"
print("Category:", cat)

# Task:
# With price = 119.99, categorize:
#   price < 20 -> "budget"
#   20 <= price < 100 -> "standard"
#   price >= 100 -> "premium"
# Print the category.
price=119.99
if price<20:
    n="budget"
elif 20<= price <=100:
    n="standard"
else:
    n="premium"
print("Category:", n)

# Exercise 4.15 — Mini challenge: Ticket machine
# Example structure (fill with your own conditions in the task):
balance = 7.0
fare = 2.8
if balance >= fare:
    balance -= fare
    print("Ticket issued")
else:
    print("Insufficient funds")
print("Balance:", round(balance, 2))

# Task:
# Using variables: balance = 3.5, fare_weekday = 2.8, fare_weekend = 2.2, day = "weekend"
# If day is "weekend" use fare_weekend else fare_weekday. If balance covers the fare,
# print "Ticket issued" and the new rounded balance; else print "Top up needed".
balance = 3.5
fare_weekday=2.8
fare_weekend=2.2
day="weekend"
fare = fare_weekend if day == "weekend" else fare_weekday
if balance>=fare:
    print("Ticket issued")
    print(f"Remaining balance is: {balance - fare_weekend:.2f}")
else:
    print("Top up needed")
        
    