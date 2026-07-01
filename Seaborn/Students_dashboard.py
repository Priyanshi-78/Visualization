#Create a Student Dashboard.
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Student Data
data = {
    "Name": ["Rahul", "Aman", "Priya", "Neha", "Rohan"],
    "Course": ["BCA", "BBA", "BCA", "BCom", "BBA"],
    "Marks": [85, 78, 92, 74, 88]
}

df = pd.DataFrame(data)
print(df)

#Theme:
sns.set_theme(style="darkgrid")

# Count Plot:
sns.countplot(
data=df,
x="Course"
)
plt.title("Student Count by Course")
plt.savefig("count_plot_2.png")
plt.show()

# Box Plot:
sns.boxplot(
data=df,
y="Marks"
)
plt.title("Marks Distribution")
plt.savefig("box_plot_2.png")
plt.show()

# Histogram
sns.histplot(
data=df,
x="Marks",
bins=5
)
plt.title("Marks Distribution ")
plt.savefig("histogram_2.png")
plt.show()