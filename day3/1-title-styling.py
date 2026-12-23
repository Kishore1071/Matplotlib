import matplotlib.pyplot as plt

plt.ion()

x = [1, 2, 3, 4, 5]
y = [10, 20, 100, 80, 50]

plt.title(
    "Marks Report",
    fontsize=20,
    fontweight="bold",
    fontstyle="italic",
    color="blue",
    loc="left",   # left, right
    pad=20,
    fontfamily="Arial"
)

plt.plot(x,y)

plt.show()

plt.pause(5)