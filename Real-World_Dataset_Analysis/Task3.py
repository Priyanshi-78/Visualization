import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("SampleSuperstore.csv")

sns.set_theme(style="darkgrid")

#Bar Chart
plt.figure(figsize=(8, 5))

category_sales = df.groupby("Category")["Sales"].sum().reset_index()

sns.barplot(
data=category_sales,
x="Category",
y="Sales"
)
plt.title("Category-wise Sales")
plt.savefig("bar_chart.png")
plt.show()
plt.close()

#Line Chart
plt.figure(figsize=(8, 5))

region_sales = df.groupby("Region")["Sales"].sum().reset_index()
sns.lineplot(
data=region_sales,
x="Region",
y="Sales",
marker="o"
)
plt.title("Region-wise Sales")
plt.savefig("line_chart.png")
plt.show()
plt.close()

#Histogram
plt.figure(figsize=(8, 5))

sns.histplot(
data=df,
x="Sales",
bins=10
)
plt.title("Sales Distribution")
plt.savefig("histogram.png")
plt.show()
plt.close()

#Scatter Plot
plt.figure(figsize=(8, 5))

sns.scatterplot(
data=df,
x="Sales",
y="Profit"
)
plt.title("Sales vs Profit")
plt.savefig("scatter_plot.png")
plt.show()
plt.close()

#Heatmap
plt.figure(figsize=(8, 5))

numeric_df = df[
    ["Sales", "Quantity", "Discount", "Profit"]
]
sns.heatmap(
numeric_df.corr(),
annot=True,
cmap="Blues"
)
plt.title("Heatmap")
plt.savefig("heatmap.png")
plt.show()
plt.close()
