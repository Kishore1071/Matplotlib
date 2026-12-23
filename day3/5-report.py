import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

months = np.array([
    'Jan', 'Feb', 'Mar', 'Apr', 'May'
])

products_sold = np.array(
    [10, 25, 15, 8, 40]
)

df = pd.DataFrame({
    "months": months,
    'sales': products_sold
})

plt.bar(
    df['months'], df['sales'],
)

plt.title("Month-wise Sales Report")
plt.xlabel('Months')
plt.ylabel('Sales')

plt.show()