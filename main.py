import matplotlib.pyplot as plt

x = [a for a in range(1, 6)]
y = [b * 2 for b in range(1, 6)]

plt.plot(x, y)

plt.savefig('revenue_trend.png', dpi=300, bbox_inches='tight')

plt.show()