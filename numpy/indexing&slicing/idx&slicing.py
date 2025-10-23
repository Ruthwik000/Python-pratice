'''''
array[index] #1d array
array[row_index, col_index] #2d array
'''''
import numpy as np

arr=np.array([10,20,30,40,50])
#indexing
print(arr[0]) 
print(arr[-1])
"""""
slicing
array[start:stop:step]
arr[start:end],start to end -1
"""""

#slicing
arr =np.array([10,20,30,40,50])
print(arr[1:4]) #20,30,40
print(arr[:3]) #10,20,30
print(arr[2:]) #30,40,50
print(arr[::2]) #10,30,50
print(arr[1::2]) #20,40
print(arr[::-1]) #50,40,30,20,10

#fancy indexing
arr=np.array([10,20,30,40,50])
print(arr[[0,2,4]]) #10,30,50