# ------------------------------------------------
# Task XX — f-strings Table Practice
# ------------------------------------------------
# Goal:
#   Write a program that:
#     1. Asks the user for a positive integer N.
#     2. Prints a multiplication table from 1 to N.
#     3. Use f-strings to align the columns neatly.
#
# Example (if N = 5):
# Multiplication Table (1 to 5)
# -----------------------------
#  1 x n =  
#  2 x n =  
#  3 x n =  
#  4 x n =  
#  5 x n =  
#  6 x n =  
#  7 x n =  
#  ...
#  n x n = 
#
# Hint:
#   You can use formatted widths, for example: f"{value:3}"
#   to make columns align properly.
#
# Your code:
N=int(input("Enter a number: "))
for i in range(1,N+1):
        print(f"{i:2} x {N:2} = {i*N:3} ")

# TODO