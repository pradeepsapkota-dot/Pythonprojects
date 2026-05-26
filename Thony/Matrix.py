"""Write a list representing your weekly class schedule:

schedule = [
    ["Math", "Physics", "PE"],
    ["English", "Chemistry", "Music"],
    ["History", "Programming", "Art"]
]

Print the subject on the first day, second period.
Print all subjects on the last day."""
schedule=[
    ["Math", "Physics", "PE"],
    ["English", "Chemistry", "Music"],
    ["History", "Programming", "Art"]
    ]
print(schedule [0][1])
print(schedule [-1])
print("###########")

""" Practice #2

Start with this list:

data = [[1, 2], [3, 4], [5, 6]]

Replace 4 with 99
Delete the first sublist
Print the new list """

data=[[1,2],[3,4],[5,6]]
print(data)
data[1][1]=99
del(data[0])
print(data)
print("###########")

""" Practice #3 – Print Matrix Elements

Create a 3×3 matrix with your own numbers and print each value in a table-like format. """

m=[[1,2,3],
   [4,5,6],
   [7,8,9],
   [10,11,12]]
#matrix = [A,B,C]
for i in m:
    for j in i:
        print(j, end=" ")
    print()
print("###########")
    
""" Practice 4. Answer the questions:

What happens if you print matrix[2][1]?
How can you modify the above code to create a 5×5 table?"""

m=[]
for i in range(3):
    row=[]
    for j in range(3):
        row.append(i*j)
    m.append(row)
print(m[2][1])
print("#####")

k=[]
for i in range(5):
    row=[]
    for j in range(5):
        row.append(i*j)
    k.append(row)
for row in k:
    print(row)
print("###########")


"""Practice #5 – Sum Each Row

Given:

numbers = [[5, 1, 2], [3, 9, 8], [4, 6, 7]]

Write a loop that prints the sum of each row.

Expected output:

Row 1 sum = 8
Row 2 sum = 20
Row 3 sum = 17"""

numbers = [[5, 1, 2], [3, 9, 8], [4, 6, 7]]
a=1
for row in numbers:
    total=sum(row)
    print(f"Row {a} sum = {total}")
    a= a +1
print("######")
"""Practice #6 

Let the user input values to fill the grid dynamically."""
"""grid=[]

for i in range(3):
    #creating an empty row for every loop
    row=[]
    print(f"Enter 3 numbers for the row{i+1}: ")
    for j in range(3):
        value=int(input(f"Value of {j+1}: "))
        row.append(value)
    grid.append(row)
for row in grid:
    print(row)
print(grid)"""
"""Practice #8

Create a 4×4 list filled with random integers between 1–9.
Print the list neatly formatted (each row on a line).
Print the maximum number from each row."""
import random
d = []
for i in range(4):
    row = []
    for j in range(4):
        row.append(random.randint(1, 9))
    d.append(row)

for i in d:
    print(i, end=" ")
    print()
for i in d:
    maxi = max(i)
    print(f"The maximum number for Row{i}= {maxi}")
