import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 100, 80, 50]

plt.figure(figsize=(8, 7))

plt.bar(x,y)

plt.title("Mark Report")

plt.xlabel("Subject", fontsize=14, color="blue", labelpad=10)
plt.ylabel('Marks for 100', fontsize=14, color="green", labelpad=10)

plt.xlim((0, 6))
plt.ylim((0, 200))

plt.tick_params(
    axis="both",
    direction="out",
    length=10,
    width=5,
    colors="black"
)

plt.xticks([1, 2, 3, 4, 5], ['Tamil', 'English', 'Maths', 'Science', 'Social Science'], fontsize=12, rotation=45, color="red")
plt.yticks(fontsize=12, color="purple")

plt.show()