import pandas as pd 
df =pd.read_json("sample_Data.json")
print('Displaying the info of the data set:')
print(df.info())

data ={
    "Name": ["John", "Jane", "Tom"],
    "Age": [28, 34, 29],
    "City": ["New York", "Los Angeles", "Chicago"]
}

df = pd.DataFrame(data)
print(df)
print('Displaying the info of the data set:')
print(df.info())