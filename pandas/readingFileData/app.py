import pandas as pd

# #read data from csv file into a dataframe 
df =pd.read_csv('sales_data_sample.csv',encoding="latin1")
print(df)

#read excel file into a dataframe
df_excel = pd.read_excel('SampleSuperstore.xlsx')
print(df_excel)

#read data from json file into a dataframe
df_json = pd.read_json('sample_Data.json')
print(df_json)
