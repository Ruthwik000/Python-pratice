'''
np.concatenate((array1,array2), axis=0)
axis 0 > vertical stacking
axis 1 > horizontal stacking
'''
import numpy as np

# 1D arrays: concatenate works along axis=0 (the only valid axis for 1D)
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print("1D concat (axis=0):", np.concatenate((arr1, arr2), axis=0))
# axis=1 is invalid for 1D arrays -> raises an error
try:
    np.concatenate((arr1, arr2), axis=1)
except Exception as e:
    print("1D axis=1 error:", e)

# 2D arrays: axis=0 stacks rows (vertical), axis=1 stacks columns (horizontal)
a2d_1 = np.array([[1, 2, 3],
                  [4, 5, 6]])
a2d_2 = np.array([[7,  8,  9],
                  [10, 11, 12]])

print("\n2D shapes:", a2d_1.shape, a2d_2.shape)
print("concatenate axis=0 (vertical stacking) -> adds rows:")
print(np.concatenate((a2d_1, a2d_2), axis=0))

print("concatenate axis=1 (horizontal stacking) -> adds columns:")
print(np.concatenate((a2d_1, a2d_2), axis=1))

# Equivalent helpers:
print("\nEquivalent using helpers:")
print("vstack (same as axis=0):")
print(np.vstack((a2d_1, a2d_2)))
print("hstack (same as axis=1):")
print(np.hstack((a2d_1, a2d_2)))