import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,20,25,30,40]

plt.scatter(
    x,
    y,
    s=100, # size
    c="orange", # marker color
    # c=[10, 20, 30, 40, 50], # Different color for each plot
    marker="o",
    alpha=0.7,
    linewidths=2,
    edgecolors='green',
)

plt.show()