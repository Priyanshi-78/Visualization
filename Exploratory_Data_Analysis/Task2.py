import pandas as pd

df = pd.read_csv("Employee.csv")

#Missing Values:
print("Missing Values:")
print(df.isnull().sum())

#Duplicate Records:
print("\nDuplicate Records:")
print(df.duplicated().sum())

#Unique Cities:
print("\nUnique Cities:")
print(df["City"].unique())

#City Count:
print("\nCity Count:")
print(df["City"].value_counts())