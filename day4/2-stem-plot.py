import matplotlib.pyplot as plt

# Stem plots are commonly used to visualize signal data

x = [1, 2, 3, 4, 5, 6]
# y = [10, 25, 15, 30, 20, 35]
y = [10, 25, 15, -30, -20, -35]

plt.stem(
    x, y,
    linefmt='orange',
    markerfmt='ro',
    basefmt='b-',
    label='Temperature'
)

plt.legend()

plt.title("Basic Stem Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.show()
