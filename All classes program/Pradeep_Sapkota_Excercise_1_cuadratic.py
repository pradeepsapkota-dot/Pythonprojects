# ------------------------------------------------
# Challenge (21) — Quadratic Equation Solver
# ------------------------------------------------
# Task 21 — Solve ax² + bx + c = 0
# Goal:
#   - Ask the user to enter three coefficients: a, b, c (floats).
#   - Compute the discriminant: D = b² - 4ac.
#   - Use the quadratic formula:
#         x1 = (-b + sqrt(D)) / (2a)
#         x2 = (-b - sqrt(D)) / (2a)
#   - If D > 0: print two real solutions.
#   - If D == 0: print one real solution.
#   - If D < 0: print that there are no real solutions.
# Your code:
a=float(input("Enter the first number: "))
b=float(input("Enter the second number: "))
c=float(input("Enter the third number: "))
d= b**2-4*a*c

x1= (-b + d**(1/2))/2*a
x2= (-b - d**(1/2))/2*a

if a == 0:
    print("Zero can not be entered")

if d > 0:
    print("There are two real solutions")

elif d == 0:
    print("There are one real solution")

else:
    print("There are no real solutions")

print(x1)
print(x2)
# TODO