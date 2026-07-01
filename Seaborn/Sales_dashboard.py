#Create a Sales Dashboard
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Sales Data
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [50000, 60000, 75000, 70000, 90000],
    "Profit": [10000, 12000, 15000, 14000, 18000]
}

df = pd.DataFrame(data)
print(df)

sns.set_theme(style="darkgrid")

# Line Plot:
sns.lineplot(
data=df,
x="Month",
y="Sales",
marker="o"
)
plt.title("Monthly Sales Trend")
plt.savefig("line_plot_3.png")
plt.show()

# Scatter Plot
sns.scatterplot(
data=df,
x="Sales",
y="Profit"
)
plt.title("Sales vs Profit")
plt.savefig("scatter_plot_3.png")
plt.show()

#Heatmap:
numeric_df = df[["Sales", "Profit"]]
sns.heatmap(
numeric_df.corr(),
annot=True,
cmap="Blues"
)
plt.title("Correlation Heatmap")
plt.savefig("heatmap_3.png")
plt.show()