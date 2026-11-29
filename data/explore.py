#1. Without looking at your code, can you explain what a boolean filter does in plain English? Practice saying it out loud.

# A boolean filter is a way to select rows from a DataFrame based on a condition that evaluates to True or False for each row.

#2. What is the difference between df["revenue"] and df[["revenue"]]? When does the distinction matter?

# The difference is that df["revenue"] returns a Series containing the values of the "revenue" column, while df[["revenue"]] returns a DataFrame containing the "revenue" column. You'd use these for different purposes.

#3. If a colleague who only knows Excel asked you to explain why you would choose pandas for this task, what is the single most compelling reason you would give?

# It's a lot more powerful and efficient, letting you handle much larger datasets with ease.


import pandas as pd 
# Exercise 1

df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2

south = df[df['region'] == 'South']
print(len(south))
print(south.head())

# Exercise 3 

print(df.sort_values('revenue', ascending=False).head(5))

# Exercise 4

big_south = df[(df['region']=='South') & (df['revenue']>1000)]
print(len(big_south))
print(big_south.head())


# Exercise 5

df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# Exercise 6

print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7

subset = df[['region', 'product', 'revenue']]
print(subset.shape)

# Exercise 8

df.to_csv('data/explored.csv', index=False)
