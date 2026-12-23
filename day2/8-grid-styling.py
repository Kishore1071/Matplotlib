import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 40, 45, 50]

plt.plot(x, y)

plt.grid(
    axis='x',
    linestyle='--',
    linewidth=0.5,
    color='orange',
    alpha=0.5
)

plt.show()