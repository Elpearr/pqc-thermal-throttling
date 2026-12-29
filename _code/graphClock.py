# the clock speed during the C3L run on pqc-a, once a second
import pandas as pd
import matplotlib.pyplot as plt
from graphStyle import *

runDir = dataDir / "pqca_C3L_r1"
blocks = pd.read_csv(runDir / "bench_blocks.csv")
clock = pd.read_csv(list(runDir.glob("log_pqc-*.csv"))[0])

# minutes since the first block started
startS = blocks["startMonoNs"].iloc[0] / 1e9
endS = blocks["endMonoNs"].iloc[-1] / 1e9
clock = clock[(clock["monoTimeS"] >= startS) & (clock["monoTimeS"] <= endS)]
minutes = (clock["monoTimeS"] - startS) / 60
clockMHz = clock["clockHz"] / 1e6

# version with axes, for the report and the poster
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(minutes, clockMHz, color=steelBlue, linewidth=0.8)
ax.set_xlim(0, 40)
ax.set_ylim(500, 1900)
ax.set_yticks([600, 1000, 1500, 1800])
ax.set_xlabel("Time since the benchmark started (minutes)")
ax.set_ylabel("Clock speed (MHz)")
saveGraph(fig, "clock")

# just the line, for the dark band across the top of the poster
fig, ax = plt.subplots(figsize=(20, 2.5))
ax.plot(minutes, clockMHz, color="#8FAEDB", linewidth=1.2)
ax.set_xlim(0, 40)
ax.axis("off")
saveGraph(fig, "clockHeader")
