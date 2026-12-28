import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
sales = [10, 15, 12, 20, 18]

plt.plot(days, sales)
plt.fill_between(days, sales, alpha=0.4)

plt.xlabel("Day")
plt.ylabel("Units sold")
plt.title("Daily Sales")
plt.show()