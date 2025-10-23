import numpy as np

arr =np.array([10,20,30,40,50])
#boolean masking
print(arr[arr>25]) #30,40,50
print(arr[(arr>15) & (arr<45)]) #20,30,40   
print(arr[(arr<15) | (arr>45)]) #10,50
print(arr[arr!=30]) #10,20,40,50