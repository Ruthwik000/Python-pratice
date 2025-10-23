import numpy as np
import pandas as pd

df = pd.read_csv('C:/Users/ruthw/OneDrive/Desktop/python-laberies/numpy/indain employee dataset/sales_data_sample.csv', encoding='latin1')
print(df.head())

print("Missing values in each column:")
print(df.isnull().sum())

# Fill missing values in 'SALES' with 0
df['SALES'].fillna(0, inplace=True)

# Fill missing values in 'QUANTITYORDERED' with the median
df['QUANTITYORDERED'].fillna(df['QUANTITYORDERED'].median(), inplace=True)

# Fill missing values in 'PRICEEACH' with the mean
df['PRICEEACH'].fillna(df['PRICEEACH'].mean(), inplace=True)

# Fill missing values in 'ORDERLINENUMBER' with the mode
df['ORDERLINENUMBER'].fillna(df['ORDERLINENUMBER'].mode()[0], inplace=True)

# Fill missing values in 'STATUS' with 'Unknown'
df['STATUS'].fillna('Unknown', inplace=True)

print("\nMissing values after imputation:")
print(df.isnull().sum())