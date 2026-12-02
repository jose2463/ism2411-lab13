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

# import pandas as pd

# df = pd.read_csv("data/retail_sales.csv")

# south = df[df['region'] == 'South']

# print("Number of South sales:", len(south))

# print("\nSouth region records:")
# print(south.head())

# Exercise 3 - Top 5 by Revenue

# import pandas as pd

# df = pd.read_csv("data/retail_sales.csv")

# top_5 = df.sort_values('revenue', ascending=False).head(5)

# print(top_5)

# Exercise 4 - Two - Conditional Filtering

# import pandas as pd

# df = pd.read_csv("data/retail_sales.csv")

# big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

# print("Number of big South sales:", len(big_south))
# print(big_south.head())

#Exercise 5- New column

# import pandas as pd

# df = pd.read_csv("data/retail_sales.csv")

# df['per_unit'] = df['revenue'] / df['quant  ity']

# print(df.head())

# print("Mean per-unit price:", df['per_unit'].mean())

# Exercise 6 - Unique Values

# import pandas as pd

# df = pd.read_csv("data/retail_sales.csv")

# print(df['region'].unique())
# print(df['region'].value_counts())

# Exercise 7 - Select Colums

# import pandas as pd

# df = pd.read_csv("data/retail_sales.csv")

# selected = df[['region', 'product', 'revenue']]

# print(selected.shape)

# Exercise 8 - Save to csv

# import pandas as pd

# df = pd.read_csv("data/retail_sales.csv")

# df.to_csv('data/explored.csv', index=False)

# print("File saved successfully!")

import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

print("First 5 rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

south = df[df['region'] == 'South']

print("\nNumber of South sales:", len(south))
print(south.head())

top_5 = df.sort_values('revenue', ascending=False).head(5)

print("\nTop 5 sales by revenue:")
print(top_5)

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print("\nNumber of big South sales:", len(big_south))
print(big_south.head())

print("\nMean revenue:", big_south['revenue'].mean())

df['per_unit'] = df['revenue'] / df['quantity']

print("\nFirst 5 rows with per_unit:")
print(df.head())

print("\nMean per-unit price:", df['per_unit'].mean())

print("\nUnique regions:")
print(df['region'].unique())

print("\nRegion counts:")
print(df['region'].value_counts())

selected = df[['region', 'product', 'revenue']]

print("\nSelected DataFrame shape:")
print(selected.shape)

df.to_csv('data/explored.csv', index=False)

print("\nFile saved successfully!")