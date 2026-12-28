import matplotlib.pyplot as plt

scores = [45, 50, 52, 55, 58, 60, 60, 62, 65, 70, 80]

plt.figure(figsize=(6, 6))
plt.violinplot(scores, showmeans=True)
plt.xticks([1], ["Scores"])
plt.ylabel("Score")
plt.title("Distribution of Scores")
plt.show()