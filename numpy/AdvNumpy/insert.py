 # np.insert(arr, index, value , axis=None)
'''
arr-original array
index-position to insert
value-value to insert
axis-axis along which to insert (default is None)
axis=0,row-wise
axis=1,column-wise
'''
import numpy as np
#1d array
arr = np.array([[1, 2, 3,4, 5, 6]])
new_arr = np.insert(arr, 2, 10)  # insert 10 at index 2
print(new_arr)  # [ 1  2 10  3  4  5  6]
#2d array
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
new_arr_2d = np.insert(arr_2d, 1, 10, axis=0)  # insert 10 at index 1 along rows
print(new_arr_2d)
new_arr_2d = np.insert(arr_2d, 1, 10, axis=1)  # insert 10 at index 1 along rows
print(new_arr_2d)
new_arr_2d = np.insert(arr_2d, 1, [10,30], axis=1)  # insert 10 at index 1 along rows
print(new_arr_2d)
new_arr_2d = np.insert(arr_2d, 1, [10,30], axis=None)  # insert 10 at index 1 along rows
print(new_arr_2d)
