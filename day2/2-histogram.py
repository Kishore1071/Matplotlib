import matplotlib.pyplot as plt

marks = [45, 10, 22, 55, 38, 30, 61, 15, 68, 90, 82, 75, 80, 95, 90]

plt.hist(
    marks,
    bins=3,
    range=(0, 100),
    # cumulative=True
    # histtype='step', # bar or step, stepfilled

    # orientation = 'horizontal',
    bottom=10,  # bottom space

    facecolor="lightcoral",
    edgecolor='blue',
    linewidth=10,
    linestyle='dotted',
    # alpha
    # hatch
)

plt.show()