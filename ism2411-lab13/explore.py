# Exercise 1 - Loading

# import pandas as pd

# df = pd.read_csv("data/retail_sales.csv")

# print("First five rows:")
# print(df.head())

# print("\nShape:")
# print(df.shape)

# print("\nColumn names:")
# print(df.columns.tolist())

# print("\nData types:")
# print(df.dtypes)

# Exercise 2 - Filtering


import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

south = df[df['region'] == 'South']

print("Number of South sales:", len(south))

print("\nSouth region records:")
print(south.head())
