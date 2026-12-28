
import matplotlib.pyplot as plt

# Sample data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

product_a = [120, 150, 140, 180, 200, 220,
             210, 250, 270, 260, 300, 330]

product_b = [100, 130, 125, 150, 170, 190,
             180, 200, 220, 210, 240, 260]

# Create Figure and Axes
fig, ax = plt.subplots(figsize=(12, 6), dpi=120)

# Figure background
fig.set_facecolor("#F4F6F9")

# Axes background
ax.set_facecolor("#FFFFFF")

# Plot first line
ax.plot(
    months,
    product_a,
    color="#2563EB",
    linewidth=3,
    linestyle="-",
    marker="o",
    markersize=8,
    markerfacecolor="#FFFFFF",
    markeredgecolor="#2563EB",
    markeredgewidth=2,
    label="Product A",
    alpha=0.95,
    zorder=3
)

# Plot second line
ax.plot(
    months,
    product_b,
    color="#F97316",
    linewidth=2.5,
    linestyle="--",
    marker="s",
    markersize=7,
    markerfacecolor="#FFFFFF",
    markeredgecolor="#F97316",
    markeredgewidth=2,
    label="Product B",
    alpha=0.95,
    zorder=3
)

# Title and axis labels
ax.set_title(
    "Monthly Product Sales Performance",
    fontsize=18,
    fontweight="bold",
    color="#1E293B",
    pad=20
)

ax.set_xlabel(
    "Months",
    fontsize=12,
    fontweight="bold",
    labelpad=12
)

ax.set_ylabel(
    "Sales (Units)",
    fontsize=12,
    fontweight="bold",
    labelpad=12
)

# Axis limits
ax.set_ylim(0, 380)

# Axis ticks
ax.set_yticks(range(0, 381, 50))

# Tick styling
ax.tick_params(
    axis="both",
    labelsize=10,
    colors="#475569",
    direction="out",
    length=5,
    width=1.2
)

# Grid styling
ax.grid(
    axis="y",
    color="#CBD5E1",
    linestyle="--",
    linewidth=0.8,
    alpha=0.7
)

# Remove unnecessary spines
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Style remaining spines
ax.spines["left"].set_color("#94A3B8")
ax.spines["bottom"].set_color("#94A3B8")

# Legend styling
ax.legend(
    loc="upper left",
    fontsize=10,
    frameon=True,
    facecolor="#FFFFFF",
    edgecolor="#CBD5E1",
    framealpha=1,
    shadow=False,
    title="Products",
    title_fontsize=11
)

# Highlight maximum value of Product A
max_index = product_a.index(max(product_a))

ax.annotate(
    "Highest Sales",
    xy=(max_index, product_a[max_index]),
    xytext=(max_index - 2, product_a[max_index] + 35),
    fontsize=10,
    fontweight="bold",
    color="#2563EB",
    arrowprops=dict(
        arrowstyle="->",
        color="#2563EB",
        linewidth=1.5
    )
)

# Add padding and layout adjustment
ax.margins(x=0.03)
fig.tight_layout()

# Display chart
plt.show()
