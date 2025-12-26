#: Creating a matrix with a List of list
matrix = [[1, 2, 3],
         [4, 5, 6],
       [7, 8, 9]]
print(matrix)

# Take user input to create a matrix
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix = []

print("Enter the entries row-wise:")
for i in range(rows):          # A for loop for row entries
    a = []
    for j in range(cols):      # A for loop for column entries
         a.append(int(input()))
    matrix.append(a)
print(matrix)

# Accessing elements of the matrix
print("Element at 2nd row and 3rd column:", matrix[1][2])  # Output: 6
print("Element at 1st row and 1st column:", matrix[0][0])  # Output: 1
print("Element at 3rd row and 2nd column:", matrix[2][1])  # Output: 8

# Modifying elements of the matrix
matrix[0][0] = 10
matrix[1][1] = 20
matrix[2][2] = 30
print("Modified matrix:", matrix)
# Output: [[10, 2, 3], [4, 20, 6], [7, 8, 30]]

# Iterating through the matrix
print("Matrix elements:")
for row in matrix:
    for element in row:
        print(element, end=' ')
    print()  # for new line after each row
# Output:
# 10 2 3


#Adding two matrices
p=int(input("Enter number of rows: "))
q=int(input("Enter number of columns: "))

matrix1 = []
matrix2 = []
result = []
print("Enter entries for first matrix row-wise:")
for i in range(p):          # A for loop for row entries
    a = []
    for j in range(q):      # A for loop for column entries
         a.append(int(input()))
    matrix1.append(a)

print("Enter entries for second matrix row-wise:")
for i in range(p):          # A for loop for row entries
    a = []
    for j in range(q):      # A for loop for column entries
         a.append(int(input()))
    matrix2.append(a)
print("First matrix:", matrix1)
print("Second matrix:", matrix2)

# Adding two matrices
for i in range(p):
    row = []
    for j in range(q):
        row.append(matrix1[i][j] + matrix2[i][j])
    result.append(row)
print("Resultant matrix after addition:", result)# Output: Resultant matrix after addition: [[...], [...], ...]
# Output: [[10, 2, 3], [4, 20, 6], [7, 8, 30]]

# Transposing a matrix
s=int(input("Enter number of rows: "))
t=int(input("Enter number of columns: "))
matrix = []
transpose = []
print("Enter entries for the matrix row-wise:")
for i in range(s):          # A for loop for row entries
    a = []
    for j in range(t):      # A for loop for column entries
         a.append(int(input()))
    matrix.append(a)
print("Original matrix:", matrix)

# Transposing the matrix
for i in range(t):
    row = []
    for j in range(s):
        row.append(matrix[j][i])
    transpose.append(row)

#Multiplying two matrices
# Multiplying two matrices with user input
p = int(input("Enter number of rows of first matrix: "))
q = int(input("Enter number of columns of first matrix: "))

r = int(input("Enter number of rows of second matrix: "))
s = int(input("Enter number of columns of second matrix: "))

# Check if multiplication is possible
if q != r:
    print("Matrix multiplication not possible! (columns of A != rows of B)")
else:
    # Input first matrix
    print("Enter entries for first matrix row-wise:")
    A = []
    for i in range(p):
        row = []
        for j in range(q):
            row.append(int(input()))
        A.append(row)

    # Input second matrix
    print("Enter entries for second matrix row-wise:")
    B = []
    for i in range(r):
        row = []
        for j in range(s):
            row.append(int(input()))
        B.append(row)

    # Multiplication
    result = []
    for i in range(p):
        row = []
        for j in range(s):
            val = 0
            for k in range(q):   # or k in range(r)
                val += A[i][k] * B[k][j]
            row.append(val)
        result.append(row)

    # Print result
    print("First Matrix:", A)
    print("Second Matrix:", B)
    print("Resultant Matrix after multiplication:", result)

