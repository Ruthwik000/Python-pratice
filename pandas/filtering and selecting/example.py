import pandas as pd

data ={
    "Name": ["John", "Jane", "Tom","ruthwik","rishi","bob","raju","raj"],
    "Age": [28, 34, 29, 25, 30, 22, 27, 26],
    "City": ["New York", "Los Angeles", "Chicago","Hyderabad","Bangalore","Mumbai","Pune","Delhi"],
    "salary": [70000, 80000, 75000, 60000, 90000, 50000, 65000, 72000]
}
df =pd.DataFrame(data)

#display the dataframe
print("Sample Dataframe:")
print(df)
print("Name (Single column return series):")
print(df["Name"])
#selecting multiple columns
subset =df[["Name","Age"]]
print("Subset Dataframe (Name and Age):")
print(subset)

#filtering rows based on condition
filtered = df[(df["Age"] > 30) & (df["salary"] > 70000)]
print("Filtered DataFrame (Age > 30):")
print(filtered)