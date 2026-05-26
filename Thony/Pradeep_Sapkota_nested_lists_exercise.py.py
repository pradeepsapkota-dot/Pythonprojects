""" NESTED LISTS and Multidimensional Lists in Python
To understand how nested lists and multidimensional lists work in Python — how to create them, access and modify elements, add or remove data, and iterate through them.

Part 1: Investigation
Research and explain in your own words (with examples):
What is a nested list in Python?
How is it similar to and different from a 2D (multidimensional) list?
How do you create a nested list?
How can you access specific elements inside nested lists?
How do you add, remove, and update elements inside nested lists?
How do loops help when working with nested lists?
What are some real-world uses for nested lists (e.g., matrices, seating charts, game boards)?
Part 2: Practice with Code
Create a Python script named nested_lists_exercise.py that includes the following tasks.

Step 1: Create

Create a nested list called matrix representing a 3×3 grid:

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

Step 2: Access

Print the element at the first row, second column.
Print the entire second row.
Print the last element of the last row.
(Hint: use both indexing and negative indexing!)

Step 3: Modify

Change the value 5 to 0.
Add a new fourth row [10, 11, 12].
Replace the third column in every row with [99, 99, 99, 99].
(Hint: use a loop to update multiple rows.)

Step 4: Delete

Remove the first row.
Delete the last element from the second row.
Step 5: Loops and Display

Use a nested for loop to print all elements in matrix row by row.
Print the sum of all elements in the matrix.
Print the diagonal elements of the matrix (top-left to bottom-right).
Part 3: Answer 
In a short paragraph (4–5 sentences), answer:

What makes nested lists powerful in Python?
How would you describe the difference between a 1D, 2D, and 3D list?
What challenges do programmers face when working with complex nested lists?
Part 4: Challenge
Write a function called transpose_matrix(matrix) that returns a new matrix where rows become columns and columns become rows.
For example:

[[1, 2, 3],
 [4, 5, 6]]


should become:

[[1, 4],
 [2, 5],
 [3, 6]]

You can use nested loops or a list comprehension.)

Submission:
Submit the following:
Your Python file YOUR_NAME_nested_lists_exercise.py
A short report (text or PDF) with your research answers and reflection"""
""" Step 1 """
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
""" Step 2 """
print(matrix[0][1])
print(matrix[1])
print(matrix[-1][-1])
""" Step 3 """
matrix[1][1]=0
matrix.append([10,11,12])
for row in matrix:
    row[2]=99
""" Step 4 """
del(matrix[0])
del(matrix[1][-1])
""" Step 5 """
for row in matrix:
    for elements in row:
        print(elements,end=" ")
    print()
a=0
for row in matrix:
    for elements in row:
        a+=elements
print(f"The sum of all elements in the matrix is: {a}")
print("Diagonal elements")
for i in range(len(matrix)):
    print(matrix[i][i])    
print(matrix)
""" Challenge """
def transpose_matrix(matrix):
    max_length = 0
    for row in matrix:
        if len(row) > max_length:
            max_length = len(row)
    transposed = []

    for i in range (max_length):
        new = []
        for row in matrix:
            if i < len(row):
                new.append(row[i])
            else:
                new.append(0)
        transposed.append(new)
    return transposed
transposed = transpose_matrix(matrix)
print("Transposed matrix:")
for row in transposed:
    print(row)
    



    
