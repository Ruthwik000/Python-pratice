import pandas as pd

data ={
    'name': ['Alice', 'Bob', 'Charlie','David', 'Eva','Frank'],
    'age': [25, 30, 35, 40, 45, 50],
    'salary': [70000, 80000, 90000, 100000, 110000, 120000],
    'performance': [85, 90, 95, 80, 75, 70]
}

df = pd.DataFrame(data)
print(df)

#adding new value
#df.loc[row_index, "Column_Name"]=new_value
df.loc[0,'salary'] = 55000
print(df)
#removing 
#df.drop(columns =["Column_Name"], inplace = True)
df.drop(columns =["age", "performance"], inplace = True)
print(df)# inplace = True  means it will change the original dataframe

