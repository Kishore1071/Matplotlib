import matplotlib.pyplot as plt

languages = ["Python", "Java", "JavaScript", "C++"]
values = [40, 25, 20, 15]

plt.pie(
    values,
    labels=languages,

    colors=["gold","skyblue","lightgreen","pink"],

    autopct="%1.2f%%",
    pctdistance=0.7,
    labeldistance=1.2,
    explode=[0.1, 0, 0, 0],
    startangle=90,
    
    # shadow=True,
    counterclock=False,
    radius=1.2,
    # rotatelabels=True,
    frame=True,


    wedgeprops={
        "edgecolor":"black",
        "linewidth":2,
        # "linestyle": "--",
        "width": 0.5,   # for donut
        "alpha": 0.6,
    },

    textprops={
        'fontsize': 12,
        'color': 'blue',
        'fontweight': 'bold',
        'fontstyle': 'italic',
        'fontfamily': 'serif'
    },

    shadow={
        'ox': 0.05,
        'oy': -0.05,
        'alpha': 0.3,
        'color': 'black'
    }
)

plt.show()