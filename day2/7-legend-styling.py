import matplotlib.pyplot as plt

plt.plot([1,2,3], [10,20,30], label="2024")
plt.plot([1,2,3], [15,25,35], label="2025")

plt.legend()
plt.legend(
    loc="upper center",
    fontsize=12,
    title="Years",
    title_fontsize=14,
    facecolor="lightyellow",
    edgecolor="black",
    # frameon=False,
    framealpha=0.8,
    ncol=2,
    shadow=True,
    fancybox=True,
    labelcolor="blue"
)

plt.show()