import matplotlib.pyplot as plt

fig, ax = plt.subplots(2, 2)

data = [
    [10, 20, 30],
    [20, 30, 40],
    [30, 40, 50],
    [40, 50, 60]
]

titles = [
    "Chart 1",
    "Chart 2",
    "Chart 3",
    "Chart 4"
]

for i in range(4):

    row = i // 2
    col = i % 2

    print(row, col)

    ax[row, col].plot(data[i])
    ax[row, col].set_title(titles[i])

plt.tight_layout()
plt.show()