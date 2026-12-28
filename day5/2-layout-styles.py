import matplotlib.pyplot as plt

fig, ax = plt.subplots(2, 2, figsize=(10, 6))

# fig.subplots_adjust(
#     wspace=4,
#     hspace=0.5
# )

ax[0, 0].plot([1, 2, 3], [10, 20, 30])
ax[0, 0].set_title("Line Chart")

ax[0, 1].bar([1, 2, 3], [10, 20, 30])
ax[0, 1].set_title("Bar Chart")

ax[1, 0].scatter([1, 2, 3], [10, 20, 30])
ax[1, 0].set_title("Scatter Plot")

ax[1, 1].pie([40, 30, 30])
ax[1, 1].set_title("Pie Chart")

plt.tight_layout()
plt.show()