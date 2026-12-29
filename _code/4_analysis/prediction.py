import pandas as pd
from pathlib import Path

resultsDir = Path(__file__).parent.parent.parent / "_data" / "results"
speed = pd.read_csv(resultsDir / "speedSummary.csv")
energy = pd.read_csv(resultsDir / "energySummary.csv")

# time for one full iteration
speed["totalUs"] = speed["op1MeanUs"] + speed["op2MeanUs"] + speed["op3MeanUs"]

# put the times and clock speeds in one table
both = speed.merge(energy[["alg", "run", "clockMHz"]], on=["alg", "run"])

# same as slowdown.py: split the name, then make the C1 baselines
both[["board", "cond", "repeat"]] = both["run"].str.split("_", expand=True)
c1Rows = both[both["cond"] == "C1"]
baseline = c1Rows.groupby(["board", "alg"])[["totalUs", "clockMHz"]].mean()
withBase = both.merge(baseline, on=["board", "alg"], suffixes=("", "Base"))

# measured slowdown: 274.3 / 214.2
withBase["measuredPct"] = (withBase["totalUs"] / withBase["totalUsBase"] - 1) * 100

# expected slowdown: 1800 / 1412
withBase["expectedPct"] = (withBase["clockMHzBase"] / withBase["clockMHz"] - 1) * 100

print(withBase[["run", "alg", "expectedPct", "measuredPct"]].round(1).to_string())
withBase.to_csv(resultsDir / "prediction.csv", index=False)