import pandas as pd

data ={
    'name': ['Alice', 'Bob', 'Charlie','David', 'Eva','Frank'],
    'age': [25, 30, 35, 40, 45, 50],
    'salary': [70000, 80000, 90000, 100000, 110000, 120000],
    'performance': [85, 90, 95, 80, 75, 70]
}

df = pd.DataFrame(data)
print(df)

df['bonus'] = df['salary'] * 0.10

print(df)

#insert method
#df.insert(loc,"Column_Name",somedata)

df.insert(0,"Employee ID", [17, 24, 31, 4, 5, 6])
print(df)