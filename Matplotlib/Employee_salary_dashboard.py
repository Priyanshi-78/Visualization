#Create an Employee Salary Dashboard

import matplotlib.pyplot as plt

departments = ["HR", "IT", "Finance", "Sales", "Marketing"]
salaries = [35000, 60000, 50000, 45000, 40000]

plt.figure(figsize=(10, 5))

# Department-wise Bar Chart:
plt.subplot(1, 2, 1)
plt.bar(
departments,
salaries,
color="Pink"
)
plt.title("Department-wise Salary")
plt.xlabel("Departments")
plt.ylabel("Salary")

# Salary Distribution Histogram
plt.subplot(1, 2, 2)
plt.hist(
salaries,
color="Yellow"
)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.savefig("employee_salary_dashboard.png")
plt.show()