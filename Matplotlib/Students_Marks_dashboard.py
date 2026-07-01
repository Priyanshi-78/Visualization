import matplotlib.pyplot as plt

students = ["Aman", "Riya", "Rahul", "Priya", "Neha"]
marks = [78, 85, 92, 70, 88]

plt.figure(figsize=(10, 5))

# Bar Chart
plt.subplot(1, 2, 1)
plt.bar(
students,
marks,
color="skyblue"
)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

# Histogram
plt.subplot(1, 2, 2)
plt.hist(
marks,
color="orange"
)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.savefig("student_marks_dashboard.png")
plt.show()