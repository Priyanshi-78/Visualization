#Download any Employee or Sales dataset from Kaggle.
import pandas as pd

df = pd.read_csv("Employee.csv")   

# Head: Display first 5 rows
print("\nHead:")
print(df.head())

# Tail: Display last 5 rows
print("\nTail:")
print(df.tail())

# Info: Display information about the dataset
print("\nInfo:")
df.info()

# Describe: Display statistical summary
print("\nDescribe:")
print(df.describe())

# Shape: Display shape of the dataset
print("\nShape:")
print(df.shape)