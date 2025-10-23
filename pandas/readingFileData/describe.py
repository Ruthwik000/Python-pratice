import pandas as pd

data ={
    "Name": ["John", "Jane", "Tom","ruthwik","rishi","bob","raju","raj"],
    "Age": [28, 34, 29, 25, 30, 22, 27, 26],
    "City": ["New York", "Los Angeles", "Chicago","Hyderabad","Bangalore","Mumbai","Pune","Delhi"],
    "salary": [70000, 80000, 75000, 60000, 90000, 50000, 65000, 72000]
}

df =pd.DataFrame(data)
print(df)
print('Descriptive statistics:')
print(df.describe())
#summary statistics