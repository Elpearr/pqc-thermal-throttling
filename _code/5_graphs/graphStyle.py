# shared look for every graph, so they match the poster and the report book
import matplotlib.pyplot as plt
from matplotlib import font_manager
from pathlib import Path

codeDir = Path(__file__).parent
projectDir = codeDir.parent.parent
runsDir = projectDir / "_data" / "runs"
resultsDir = projectDir / "_data" / "results"
graphDir = projectDir / "_graphs"
graphDir.mkdir(exist_ok=True)

# colours
slate = "#2A3540"
slateSecondary = "#435466"
steelBlue = "#3D6A9E"
lightGrey = "#CDD1D5"

# name in the data, name on the graph, colour, and marker shape
algStyles = [
    ("ML-KEM-768", "ML-KEM-768", slate, "o"),
    ("ML-DSA-65", "ML-DSA-65", steelBlue, "s"),
    ("SLH_DSA_PURE_SHAKE_128F", "SLH-DSA-SHAKE-128f", lightGrey, "^"),
]

# load Albert Sans from the fonts folder, so it doesn't have to be installed
for fontFile in (codeDir / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(fontFile)

plt.rcParams.update({
    "font.family": "Albert Sans",
    "font.size": 16,
    "text.color": slate,
    "axes.labelcolor": slate,
    "axes.edgecolor": slate,
    "xtick.color": slate,
    "ytick.color": slate,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "pdf.fonttype": 42,     # keeps the text as real text in the PDF
})


def saveGraph(fig, name):
    # PDF for the report, and a big PNG with a see-through background for the poster
    fig.savefig(graphDir / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(graphDir / f"{name}.png", dpi=600, bbox_inches="tight", transparent=True)
    print(f"saved {name}")
