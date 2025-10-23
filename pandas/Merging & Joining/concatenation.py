'''
vertically(row-wise)
horizontally(column-wise)

pd.concat([df1,df2],axis=0,ignore_index=True)

[df1, df2]=
axis=1

ignore_index = True
'''
import pandas as pd

df_Region1 = pd.DataFrame({
    'RegionID': [1, 2, 3],
    'RegionName': ['North', 'South', 'East'],
})

df_Region2 = pd.DataFrame({
    'RegionID': [4, 5, 6],
    'RegionName': ['West', 'Central', 'Northeast'],
})

df_concat =pd.concat([df_Region1, df_Region2], axis=0, ignore_index=True)
print(df_concat)