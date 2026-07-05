import numpy as np

arr = np.random.randint(20, 81, (4, 5))

print("Matrix:", arr)

print("\nMinimum:", arr.min())
print("Maximum:", arr.max())

print("Sum:", arr.sum())
print("Mean:", arr.mean())
print("Standard Deviation:", arr.std())

print("\nRow-wise Sum:")
print(arr.sum(axis=1))

print("\nColumn-wise Sum:")
print(arr.sum(axis=0))