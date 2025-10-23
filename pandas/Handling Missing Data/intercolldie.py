import pandas as pd

data ={
    'name': ['Alice', "rishi", 'Charlie','David', 'Eva','Frank'],
    'age': [25, None, 35, 40, 45, 50],
    'salary': [70000,  None, 90000, 100000, 110000, 120000],
    'performance': [85,  None, 95, 80, 75, 70]
}

df = pd.DataFrame(data)
print(df)
#linear , polynomial ,time

df.interpolate(method='linear', inplace=True)