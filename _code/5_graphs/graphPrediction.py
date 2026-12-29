# is the slowdown just the clock? expected against measured slowdown
import pandas as pd
import matplotlib.pyplot as plt
from graphStyle import *

data = pd.read_csv(resultsDir / "prediction.csv")
throttled = data[data["cond"].isin(["C1L", "C2L", "C3L"])]

fig, ax = plt.subplots(figsize=(7, 7))

# if the clock explained everything, every point would sit on this line
ax.plot([0, 32], [0, 32], color=slateSecondary, linestyle="--", linewidth=1.5)
ax.text(20.5, 17.3, "Clock speed explains\nall of the slowdown", color=slateSecondary)

for alg, label, colour, marker in algStyles:
    rows = throttled[throttled["alg"] == alg]
    ax.scatter(rows["expectedPct"], rows["measuredPct"], label=label,
               color=colour, marker=marker, s=85, edgecolors=slate, linewidths=1, zorder=3)

ax.set_xlim(0, 32)
ax.set_ylim(0, 32)
ax.set_aspect("equal")
ax.set_xlabel("Slowdown expected from clock speed (%)")
ax.set_ylabel("Slowdown measured (%)")
ax.legend(loc="upper left")

saveGraph(fig, "prediction")
