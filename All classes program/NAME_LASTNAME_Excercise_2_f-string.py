# ------------------------------------------------
# Task XX — Practice with f-strings
# ------------------------------------------------
# Goal:
#   Write a program that:
#     1. Asks the user to enter a positive integer N.
#     2. Prints all numbers from 1 to N (inclusive).
#     3. For each number:
#          - If the number is even, print: "<num> is even"
#          - If the number is odd, print: "<num> is odd"
#   Use f-strings to format your output.
#
# Example (if N = 5):
#   1 is odd
#   2 is even
#   3 is odd
#   4 is even
#   5 is odd
#
# Your code:
N=int(input("Enter a number: "))
for i in range(1,N+1):
    if(i%2==0):
        print(f"{i} is even")
    else:
        print(f"{i} is odd")
# TODO