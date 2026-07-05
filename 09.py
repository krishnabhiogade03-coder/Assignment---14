import numpy as np

arr = np.random.randn(6,6)

print("Matrix :", arr)

print("\nShape :", arr.shape)
print("Size :", arr.size)
print("Data Type :", arr.dtype)

print("\nIndex of Maximum :", np.unravel_index(arr.argmax(), arr.shape))
print("Index of Minimum :", np.unravel_index(arr.argmin(), arr.shape))

print("\nTop Left 3x3 Submatrix :")
print(arr[:3,:3])

arr[arr < 0] = np.abs(arr[arr < 0])

print("\nModified Matrix :", arr)

print("\nMean:", arr.mean())