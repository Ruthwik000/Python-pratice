import numpy as np

arr_2d =np.array([[1,2,3],[4,5,6]])
print(arr_2d.shape)
#by shape we can know the dimension of xl table


arr =np.array([[1,2,3,4,5],[10,20,30,40,50]])
print(arr.size)#size is used to know the total number of elements in the array

print(arr.ndim)
#ndim is used to know the number of dimensions of the array
arr1=np.array([[[12,24],[12,3.4]]])
print(arr1.ndim)
print(arr_2d.ndim)


#dtype is used to know the type of elements in the array
print(arr.dtype)
print(arr1.dtype)
int_arr=arr1.astype(int)
print(int_arr)

arr=np.array([1,2,3,4,5])
#math operations
print(arr+2)
print(arr*2)    
print(arr-2)
print(arr/2)    
print(arr**2)
print(arr%2)