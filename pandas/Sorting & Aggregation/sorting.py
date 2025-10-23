import pandas as pd

data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David'],
    'age': [35, 30, 95, 40],
    'salary': [70000, 500000, 90000, 80000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# Sorting by age
sorted_df = df.sort_values(by='age',ascending=True)
print("Sorted DataFrame by age:")
print(sorted_df)

# Sorting by age and salary
sorted_df = df.sort_values(by=['age', 'salary'], ascending=[True, True])
print("Sorted DataFrame by age and salary:")
print(sorted_df)