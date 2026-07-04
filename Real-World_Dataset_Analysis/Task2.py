import pandas as pd

df = pd.read_csv("SampleSuperstore.csv")

#Sub-Category-wise Sales
subcategory_sales = df.groupby("Sub-Category")["Sales"].sum()
print("\nSub-Category-wise Sales:")
print(subcategory_sales)

#Category-wise Revenue
category_revenue = df.groupby("Category")["Sales"].sum()
print("\nCategory-wise Revenue:")
print(category_revenue)

#City-wise Revenue
city_revenue = df.groupby("City")["Sales"].sum()
print("\nCity-wise Revenue:")
print(city_revenue)

#State-wise Revenue
state_revenue = df.groupby("State")["Sales"].sum()
print("\nState-wise Revenue:")
print(state_revenue)