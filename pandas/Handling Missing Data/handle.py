
import pandas as pd

data ={
    'name': ['Alice', None, 'Charlie','David', 'Eva','Frank'],
    'age': [25, None, 35, 40, 45, 50],
    'salary': [70000,  None, 90000, 100000, 110000, 120000],
    'performance': [85,  None, 95, 80, 75, 70]
}

df = pd.DataFrame(data)
print(df)

# #dropna()
# df.dropna(inplace=True)
# print(df)

# #fillna()
# df.fillna(0, inplace=True)
# print(df)
#df.fillna(0,inplace=True) #replace all missing values with 0

df['age'].fillna(df['age'].mean(), inplace=True)
print(df)