import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]

product_a = [10, 15, 12, 18, 20]
product_b = [5, 10, 8, 12, 15]
product_c = [8, 6, 10, 9, 12]

plt.stackplot(
    months,
    product_a,
    product_b,
    product_c,
    labels=["Product A", "Product B", "Product C"]
)

plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales by Product")
plt.legend(loc="upper left")
plt.show()