import numpy as np

prices = np.array([100,200,300])
discount = 10
final_prices = prices - (prices * discount / 100)
print(final_prices)

#1d to 2d 
matrix =np.array([[1,2,3],[4,5,6]])
vector =np.array([10,20,30])

result = matrix + vector
print(result)