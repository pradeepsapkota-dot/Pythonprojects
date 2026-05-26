
# =============================
# Section 5 — Loops
# =============================

# In this section, you will practice Python loops (while and for),
# including control statements like break, continue, and else clauses.

# -----------------------------
# Example 5.1 — While loop
# -----------------------------
count = 1
while count <= 5:
    print("Number:", count)
    count += 1

# Exercise 5.1 — Write a program that prints numbers from 10 down to 1 using a while loop.
count=10
while count>=1:
    print("Number:",count)
    count -=1

# -----------------------------
# Example 5.2 — Infinite loop with break
# -----------------------------
while True:
    answer = input("Type 'exit' to stop: ")
    if answer == "exit":
        print("Loop stopped!")
        break

# Exercise 5.2 — Write a program that asks the user to enter positive numbers.
# Stop when the user enters a negative number.
while True:
    n=float(input("Enter a positive number(negative to stop): "))
    if n < 0:
        print("You have enter a negative number.")
        break



# -----------------------------
# Example 5.3 — For loop with range
# -----------------------------
for i in range(1, 6):
    print("Step", i)

# Exercise 5.3 — Write a program that prints the squares of numbers from 1 to 10.
for i in range(1,11):
    print(f"The square of {i}: {i**2}")

# -----------------------------
# Example 5.4 — Looping through a string
# -----------------------------
word = "Python"
for letter in word:
    print(letter)

# Exercise 5.4 — Write a program that counts how many vowels are in a word entered by the user.
count = 0
Vowels= "aeiouAEIOU"
a=input("Enter a word: ")
for letter in a:
    if letter in Vowels:
        count +=1
print(f"The vowels in {a} is: {count}")
# -----------------------------
# Example 5.5 — Continue statement
# -----------------------------
for i in range(1, 6):
    if i == 3:
        continue
    print("Number:", i)

# Exercise 5.5 — Write a program that prints numbers from 1 to 10,
# but skips multiples of 3.

for i in range(1,11):
    if i == 3:
        continue
    print("Number: ",i)
# -----------------------------
# Example 5.6 — For-else loop
# -----------------------------
for i in range(1, 4):
    print("Checking:", i)
else:
    print("Loop finished!")

# Exercise 5.6 — Write a program that searches for the number 7 in a list [3, 8, 2, 7, 5].
# If found, print "Found!", else print "Not found!".
numbers = [3, 8, 2, 7, 5]
if 7 in numbers:
    print("Found!")
else:
    print("Not Found!")

# -----------------------------
# Example 5.7 — Nested loops
# -----------------------------
for i in range(1, 4):
    for j in range(1, 4):
        print(f"({i}, {j})")

# Exercise 5.7 — Write a program that prints a multiplication table from 1 to 5.
for i in range(1,6):
    for j in range(1,6):
        print(f"{i} x {j}: {i*j:2}")