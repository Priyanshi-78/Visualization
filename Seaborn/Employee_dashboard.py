#Create an Employees dashboard

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Priya", "Neha", "Rohan"],
    "Department": ["IT", "HR", "IT", "Sales", "HR"],
    "Salary": [50000, 60000, 70000, 45000, 80000],
    "Experience": [2, 5, 6, 1, 8]
}

df = pd.DataFrame(data)
print(df)

sns.set_theme(style="darkgrid")

# Count Plot:
sns.countplot(
data=df,
x="Department"
)
plt.title("Employee Count by Department")
plt.savefig("count_plot.png")
plt.show()

# Bar Plot:
sns.barplot(
data=df,
x="Department",
y="Salary"
)
plt.title("Salary by Department")
plt.savefig("bar_plot.png")
plt.show()

# Histogram:
sns.histplot(
data=df,
x="Salary",
bins=5
)
plt.title("Salary Distribution")
plt.savefig("histogram.png")
plt.show()