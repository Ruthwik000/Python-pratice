import pandas as pd

data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David'],
    'age': [35, 30, 95, 40],
    'salary': [70000, 500000, 90000, 80000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

#mean
mean_age = df['age'].mean()
print(f"\nMean Age: {mean_age}")
# Summary statistics
print("\nSummary Statistics:")
print(df.describe())