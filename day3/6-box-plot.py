import matplotlib.pyplot as plt
import pandas as pd

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]

s = pd.Series(marks)

print(s.describe())

# Outliers minimum-value Q1(25percentile) median(50percentile) Q3(75percentile) maximum outliers

plt.figure(figsize=(8, 6))

plt.boxplot(
    marks,
    orientation='horizontal',
    patch_artist=True,
    boxprops={
        "facecolor":"lightblue"
    },
    medianprops=dict(color="green", linewidth=3),
    whiskerprops=dict(color="orange"),
    capprops=dict(color="black", linewidth=4),
)

plt.title("Student Marks - Box Plot")
plt.xlabel("Marks")
plt.ylabel("Student")

plt.xticks(marks, [f'test{x}' for x in range(1, len(marks) + 1)])

# plt.grid()

plt.show()