import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2)

ax[0].plot([1, 2, 3], [4, 5, 6])
ax[0].set_title('Chart 1')

ax[1].bar([1, 2, 3], [4, 5, 6])
ax[1].set_title('Chart 2')

plt.show()