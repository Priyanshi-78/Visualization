import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("Employee.csv")

sns.set_theme(style="darkgrid")

# Histogram:
plt.figure(figsize=(8, 5))
sns.histplot(
data=df,
x="Age",
bins=10
)
plt.title("Histogram of Age")
plt.savefig("histogram_age.png")
plt.show()
plt.close()

# Count Plot
plt.figure(figsize=(8, 5))
sns.countplot(
data=df,
x="Gender"
)
plt.title("Count Plot of Gender")
plt.savefig("countplot_gender.png")
plt.show()
plt.close()

# Scatter Plot:
plt.figure(figsize=(8, 5))
sns.scatterplot(
data=df,
x="Age",
y="ExperienceInCurrentDomain"
)
plt.title("Age vs Experience")
plt.savefig("scatterplot_age_experience.png")
plt.show()
plt.close()

# Box Plot:
plt.figure(figsize=(8, 5))
sns.boxplot(
data=df,
y="Age"
)
plt.title("Box Plot of Age")
plt.savefig("boxplot_age.png")
plt.show()
plt.close()

# Heatmap
plt.figure(figsize=(10, 6))

numeric_df = df[
["JoiningYear", "PaymentTier", "Age","ExperienceInCurrentDomain", "LeaveOrNot"]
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
