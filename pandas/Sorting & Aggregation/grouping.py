import pandas as pd

data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David'],
    'age': [35, 30, 30, 40],
    'salary': [70000, 500000, 90000, 80000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

grouped = df.groupby('age')['salary'].sum()

print(grouped)
'''
df.groupby('age')--create unique groups based on age
'''
grouped = df.groupby(['age','name'])['salary'].sum()

print(grouped)