"""for i in range(1,6):
    for j in range(1,6):
        print(f"{i} x {j}= {i*j:2}", end="  ")
    print()"""

"""n=int(input("Enter a number: "))
g=1
for i in range (1,n+1):
    g=i*g
print(f"The factorial of the {n}: {g}")"""

"""def factorial(a):
    if a==0:
        return 1
    else:
        return a*factorial(a-1)
n=int(input("Enter a number: "))
fact=factorial(n)
print(f"The factorial of {n}: {fact}")"""
try:
    x = int(input("Enter a number: "))
    print("Square is", x * x)
except ValueError:
    print("That was not a number.")
else:
    print("Calculation successful!") 