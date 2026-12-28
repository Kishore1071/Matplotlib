import matplotlib.pyplot as plt
import numpy as np

# Data
categories = ['Python', 'Java', 'JavaScript', 'C++']

students_2024 = [80, 60, 90, 50]
students_2025 = [100, 75, 85, 65]

# X-axis positions
x = np.arange(len(categories))

# Bar width
width = 0.35

# Create bars
plt.bar(x - width/2, students_2024, width, label='2024')
plt.bar(x + width/2, students_2025, width, label='2025')

# Labels and title
plt.xlabel('Programming Languages')
plt.ylabel('Number of Students')
plt.title('Student Enrollments by Programming Language')

# X-axis ticks
plt.xticks(x, categories)

# Legend
plt.legend()

plt.show()