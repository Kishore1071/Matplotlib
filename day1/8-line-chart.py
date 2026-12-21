import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 100, 75, 50]

plt.plot(
    x,
    y,
    color='red',
    label="Marks",
    # alpha=0.3,
    lw=5, # or linewidth
    ls='--', # or linestyle
    marker='o',
    ms=10, # or markersize
    markerfacecolor='green',
    markeredgecolor='blue', 
    markeredgewidth=3,
    zorder=3,
)

plt.plot([1, 2, 3, 4, 5], [20, 15, 60, 25, 100], lw=5)

plt.legend()

plt.grid()

plt.show()