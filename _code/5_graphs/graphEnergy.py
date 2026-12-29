# does running slower save energy? LK1500 compared with C1
import pandas as pd
import matplotlib.pyplot as plt
from graphStyle import *

energy = pd.read_csv(resultsDir / "energySummary.csv")
energy[["board", "cond", "repeat"]] = energy["run"].str.split("_", expand=True)

# same idea as slowdown.py: compare each board with its own C1
c1Rows = energy[energy["cond"] == "C1"]
baseline = c1Rows.groupby(["board", "alg"])[["algMj", "boardMj"]].mean()
locked = energy[energy["cond"] == "LK1500"].merge(baseline, on=["board", "alg"], suffixes=("", "Base"))
locked["algPct"] = (locked["algMj"] / locked["algMjBase"] - 1) * 100
locked["boardPct"] = (locked["boardMj"] / locked["boardMjBase"] - 1) * 100

# column in the data, heading on the graph, and how far down the group starts
groups = [("algPct", "Algorithm only", 0), ("boardPct", "Whole board", 4.3)]

fig, ax = plt.subplots(figsize=(7, 6.9))
rowPositions, rowLabels = [], []

for column, heading, start in groups:
    # the heading sits just above its three bars, lined up with the algorithm names
    ax.text(-0.015, start - 0.95, heading, transform=ax.get_yaxis_transform(),
            fontweight=600, fontsize=18, ha="right", va="center")

    for a, (alg, label, colour, marker) in enumerate(algStyles):
        rows = locked[locked["alg"] == alg]
        y = start + a
        mean = rows[column].mean()
        rowPositions.append(y)
        rowLabels.append(label)

        # bar = average of the 2 boards, dots = each board
        ax.barh(y, mean, height=0.82, color=colour)
        ax.scatter(rows[column], [y] * len(rows), color="white",
                   edgecolors=slate, s=32, linewidths=1, zorder=3)
        if mean > 0:
            ax.text(rows[column].max() + 0.6, y, f"+{mean:.0f}%", ha="left", va="center", fontsize=18)
        else:
            ax.text(rows[column].min() - 0.6, y, f"\u2212{abs(mean):.0f}%", ha="right", va="center", fontsize=18)

ax.axvline(0, color=slate, linewidth=1)
ax.text(-0.6, -1.0, "Less energy", ha="right", va="center", color=slateSecondary)
ax.text(0.6, -1.0, "More energy", ha="left", va="center", color=slateSecondary)

ax.set_yticks(rowPositions, rowLabels)
ax.tick_params(axis="y", length=0)
ax.spines["left"].set_visible(False)
ax.set_ylim(6.9, -1.4)      # upside down, so the first algorithm is at the top
ax.set_xlim(-21, 8)
ax.set_xticks([-20, -15, -10, -5, 0, 5])
ax.set_xlabel("Change in energy per iteration, compared with C1 (%)")

saveGraph(fig, "energy")
