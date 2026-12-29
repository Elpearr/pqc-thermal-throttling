# how much slower was each condition than C1?
import pandas as pd
import matplotlib.pyplot as plt
from graphStyle import *

data = pd.read_csv(resultsDir / "prediction.csv")
conds = [
    ("C1L", "C1L\nOpen air"),
    ("C2L", "C2L\nSealed box"),
    ("C3L", "C3L\nBox and blanket"),
]
barWidth = 0.26

fig, ax = plt.subplots(figsize=(7, 6.75))

for a, (alg, label, colour, marker) in enumerate(algStyles):
    for c, (cond, condLabel) in enumerate(conds):
        rows = data[(data["alg"] == alg) & (data["cond"] == cond)]
        x = c + (a - 1) * (barWidth + 0.02)
        mean = rows["measuredPct"].mean()

        # bar = average of the 3 runs, dots = each run on its own
        ax.bar(x, mean, width=barWidth, color=colour, label=label if c == 0 else None)
        ax.scatter([x] * len(rows), rows["measuredPct"], color="white",
                   edgecolors=slate, s=28, linewidths=1, zorder=3)
        ax.text(x, rows["measuredPct"].max() + 0.9, f"{mean:.0f}%", ha="center")

ax.set_xticks(range(len(conds)), [condLabel for cond, condLabel in conds])
ax.tick_params(axis="x", length=0)
ax.set_ylim(0, 33)
ax.set_ylabel("Slower than C1 (%)")
ax.legend(loc="upper left")

saveGraph(fig, "slowdown")
