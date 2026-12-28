import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
temperature = [30, 32, 31, 34, 33]
error = [1, 2, 1, 1.5, 2]

plt.errorbar(days, temperature, yerr=error,  xerr=error, fmt="o-", capsize=5)
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.title("Daily Temperature with Error Bars")
plt.show()