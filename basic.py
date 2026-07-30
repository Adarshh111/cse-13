#11 th code 
import numpy as np

# 1D array
array_1d = np.array([1, 2, 3, 4, 5])

# 2D array
array_2d = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# 3D array
array_3d = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

# Function to print array details
def display_details(array, name):
    print("\n", name)
    print("Array:")
    print(array)
    print("Shape:", array.shape)
    print("Size:", array.size)
    print("Dimensions:", array.ndim)
    print("Data Type:", array.dtype)

display_details(array_1d, "1D Array")
display_details(array_2d, "2D Array")
display_details(array_3d, "3D Array")

# 12 th code 

import numpy as np

# Create two matrices
A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

# Addition
print("Addition:")
print(A + B)

# Subtraction
print("\nSubtraction:")
print(A - B)

# Matrix multiplication
print("\nMatrix Multiplication:")
print(np.dot(A, B))

# Transpose
print("\nTranspose of A:")
print(A.T)

# Determinant
print("\nDeterminant of A:")
print(np.linalg.det(A))

# Inverse
print("\nInverse of A:")
print(np.linalg.inv(A))