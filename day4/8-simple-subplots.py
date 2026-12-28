import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))

# First subplot
plt.subplot(1, 2, 1)
plt.plot([1, 2, 3], [10, 20, 30])
plt.title("Line Chart")

# Second subplot
plt.subplot(1, 2, 2)
plt.bar([1, 2, 3], [10, 20, 30])
plt.title("Bar Chart")

plt.show()