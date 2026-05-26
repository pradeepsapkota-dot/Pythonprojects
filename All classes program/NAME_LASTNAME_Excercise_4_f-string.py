# ------------------------------------------------
# Task XX — f-strings and Decimals
# ------------------------------------------------
# Goal:
#   Write a program that:
#     1. Asks the user to enter the price of an item (float).
#     2. Asks the user to enter how many items they are buying (int).
#     3. Compute the total cost = price * quantity.
#     4. Print the price, quantity, and total using f-strings.
#        - Show the price with 2 decimals.
#        - Show the total with 2 decimals.
#        - Also show the total in scientific notation (just for practice).
#
# Example (if price = 3.456, quantity = 4):
#   Item price: 3.46 €
#   Quantity: 4
#   Total cost: 13.82 €
#   Total (sci. notation): 1.382e+01
#
# Hint:
#   f"{value:.2f}"   → 2 decimals
#   f"{value:.3f}"   → 3 decimals
#   f"{value:.2e}"   → scientific notation
#
# Your code:
a=float(input("Enter the price of an item: "))
b=int(input("Enter how many items you are buying: "))
Total_Cost=a*b
print(f"Item price:{a:.2f} € \n Quantity:{b} \n Total cost:{Total_Cost:.3f} € \n Total (sci. notation): {Total_Cost:.2e}")
# TODO