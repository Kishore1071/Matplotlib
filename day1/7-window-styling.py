import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 100, 75, 50]

plt.figure(
    figsize=(10, 6),
    dpi=100,
    facecolor="lightyellow",
    edgecolor="green",
    linewidth=10,
    layout="tight"
)

plt.plot(x, y)

plt.show()