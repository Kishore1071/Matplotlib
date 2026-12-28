import matplotlib.pyplot as plt
import numpy as np

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 10]
])

plt.imshow(data)

plt.colorbar(label="Values")
plt.title("Simple Heatmap")
plt.xlabel("Columns")
plt.ylabel("Rows")

plt.show()