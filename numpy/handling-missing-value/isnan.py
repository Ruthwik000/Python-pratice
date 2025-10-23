import numpy as np

arr = np.array([1, 2, np.nan, 4, np.nan, 6])

print(np.isnan(arr))  # Check for NaN values

#can not be compared
print(np.nan == np.nan)
#np.nan_to_num(array,nan=value) default=0
print(np.nan_to_num(arr,nan=100))
#np.isinf(arr) 10^1000
#1/0

arr_inf = np.array([1, 2, np.inf, -np.inf, 5])
print(np.isinf(arr_inf))  # Check for infinite values

#replace infinte with finte

cleaned_arr = np.nan_to_num(arr_inf, nan=9, posinf=1, neginf=0)
print(cleaned_arr)
