#Create a Monthly Sales Dashboard
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [50000, 65000, 70000, 55000, 80000]

plt.figure(figsize=(8,5))

# Line Chart:
plt.subplot(1,3,1)
plt.plot(
months,
sales,
marker="o",
color="green"
)
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)

# Bar Chart:
plt.subplot(1, 3, 2)
plt.bar(
months,
sales,
color="blue"
)
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")

# Pie Chart:
plt.subplot(1, 3, 3)
plt.pie(
sales,
labels=months,
autopct="%1.1f%%"
)
plt.title("Sales Distribution")
plt.tight_layout()
plt.savefig("sales_dashboard.png")
plt.show()