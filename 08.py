import numpy as np

A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
B = np.array([[9, 8, 7], [6, 5, 4], [3, 2, 1]])

print("Element wise Multiplication :", A * B)
print("Matrix multiplication using @:", A @ B)
print("Matrix multiplication using dot() :", np.dot(A, B))

# A * B multiplies corressponding elements.
# A @ B performs actual matrix multiplication.