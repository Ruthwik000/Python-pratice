'''
np.delete(array, obj, axis=None)
flattern array
'''

import numpy as np

arr =np.array([10,20,30,40,50,60])
print(arr)
new_arr=np.delete(arr,2) #delete element at index 2
print(new_arr)

arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
new_arr_2d = np.delete(arr_2d, 1, axis=0)  # delete row at index 1
print(new_arr_2d)