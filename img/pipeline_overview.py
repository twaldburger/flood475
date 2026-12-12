"""The notebook's pipeline as one figure: phases down, steps across."""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

GREY, BAND, INK = "#7a7a7a", "#f7f3ee", "#1f1f1f"
PHASES = [
    ("1  Launchpad",  "#1f9d55",
     ["Connect to\nEarth Engine", "Choose the\nflood target",
      "Choose the\npredictors\n(drivers)", "Draw the\nstudy areas"]),
    ("2  Data",       "#e07b1f",
     ["Build the stack:\ntarget + predictors\n→ GEE asset",
      "Sample training\npoints\n→ GEE asset", "Sample validation\npoints\n→ GEE asset"]),
    ("3  Model",      "#2f6fb3",
     ["Train the\nRandom Forest", "Read feature\nimportance", "Validate:\naccuracy, F-score"]),
    ("4  Prediction", "#8a5bb8",
     ["Predict susceptibility,\nprobability, uncertainty",
      "Classify\nhazard classes", "Map, inspect\nand export"]),
    ("5  What's next", GREY,
     ["Satellite Embeddings\n(annual, 10 m)", "Swap the\npredictors", "Repeat the\npipeline"]),
]

TOP, BOTTOM, GAP = 88.0, 2.0, 2.4
BANDS = len(PHASES)
BAND_H = (TOP - BOTTOM - GAP * (BANDS - 1)) / BANDS
BOX_H = BAND_H - 4.4
LABEL_W, X0, X1 = 8.5, 13.0, 97.0

fig, ax = plt.subplots(figsize=(13.0, 8.4))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

for i, (label, colour, steps) in enumerate(PHASES):
    top = TOP - i * (BAND_H + GAP)
    bottom = top - BAND_H
    cy = bottom + BAND_H / 2
    ax.add_patch(FancyBboxPatch((2.5, bottom), 95.0, BAND_H,
                                boxstyle="round,pad=0.25,rounding_size=1.0",
                                linewidth=0, facecolor=BAND, zorder=0))
    ax.add_patch(FancyBboxPatch((2.8, bottom + 1.0), 0.8, BAND_H - 2.0,
                                boxstyle="round,pad=0,rounding_size=0.4",
                                linewidth=0, facecolor=colour, zorder=1))
    ax.text(2.8 + LABEL_W / 2, cy, label, rotation=90, va="center", ha="center",
            fontsize=12, color=colour, weight="bold")

    n = len(steps)
    gap = 4.6
    width = (X1 - X0 - gap * (n - 1)) / n
    for j, text in enumerate(steps):
        bx = X0 + j * (width + gap)
        ax.add_patch(FancyBboxPatch((bx, cy - BOX_H / 2), width, BOX_H,
                                    boxstyle="round,pad=0.2,rounding_size=0.7",
                                    linewidth=1.3, edgecolor=colour,
                                    facecolor="white", zorder=2))
        ax.text(bx + width / 2, cy, text, ha="center", va="center",
                fontsize=11, color=INK, linespacing=1.4, zorder=3)
        if j < n - 1:
            ax.add_patch(FancyArrowPatch((bx + width + 0.5, cy), (bx + width + gap - 0.5, cy),
                                         arrowstyle="-|>", mutation_scale=14,
                                         color=colour, linewidth=1.5, zorder=2))
    if i < BANDS - 1:
        ax.add_patch(FancyArrowPatch((55, bottom - 0.2), (55, bottom - GAP + 0.4),
                                     arrowstyle="-|>", mutation_scale=15,
                                     color=GREY, linewidth=1.4, zorder=2))

ax.text(2.5, 97.2, "From flood observations to a flood-susceptibility map",
        fontsize=17, weight="bold", color=INK)
ax.text(2.5, 93.2, "Phase by phase, left to right. Every data product is a Google Earth Engine asset - "
                   "nothing is downloaded; each step is one or more cells below.",
        fontsize=10.5, color=GREY)
fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
fig.savefig(pathlib.Path(__file__).with_suffix(".png"), dpi=200, facecolor="white")
print("ok")
