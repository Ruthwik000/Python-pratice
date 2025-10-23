import pandas as pd 

df_customers = pd.DataFrame({
    'CustomerID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie'],
})

df_orders = pd.DataFrame({
    'OrderID': [101, 102, 103],
    'CustomerID': [1, 2, 4],
})
#merge
#inner
merged = pd.merge(df_customers, df_orders, on='CustomerID', how='inner')

print("Merged DataFrame:")
print(merged)
#outer
merged_outer = pd.merge(df_customers, df_orders, on='CustomerID', how='outer')
print("\nOuter Merged DataFrame:")
print(merged_outer)
#left
merged_left = pd.merge(df_customers, df_orders, on='CustomerID', how='left')
print("\nLeft Merged DataFrame:")
print(merged_left)
#right
merged_right = pd.merge(df_customers, df_orders, on='CustomerID', how='right')
print("\nRight Merged DataFrame:")
print(merged_right)