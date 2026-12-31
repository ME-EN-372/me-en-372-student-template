#!/usr/bin/env python3
"""Draw the Lab 13 figure: the I-beam's cross-section, and the first buckled
shape for both ends pinned and for one end fixed and the other free.

    python open-course/docs/labs/figures/make_lab13_figures.py

Writes lab13-section-and-supports.png beside this script. Dimensions, axis
labels and short callouts only; the caption is text in the handout.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent / "lab13-section-and-supports.png"
NAVY, FILL, GRAY, RED = "#002E5D", "#d8e4f0", "#6b6b6b", "#b3261e"

fig, axes = plt.subplots(1, 3, figsize=(11, 4.8), dpi=170,
                         gridspec_kw={"width_ratios": [1.25, 1, 1]})

# ------------------------------------------------------------ cross-section
ax = axes[0]
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-17, 17)
ax.set_ylim(-17, 17)
for y0 in (8, -10):  # flanges, 20 x 2 mm
    ax.add_patch(Rectangle((-10, y0), 20, 2, facecolor=FILL, edgecolor=NAVY, lw=1.4))
ax.add_patch(Rectangle((-1, -8), 2, 16, facecolor=FILL, edgecolor=NAVY, lw=1.4))  # web
ax.annotate("", xy=(14.5, 0), xytext=(-14.5, 0),
            arrowprops=dict(arrowstyle="-|>", color="k", lw=1.0))
ax.annotate("", xy=(0, 14.5), xytext=(0, -14.5),
            arrowprops=dict(arrowstyle="-|>", color="k", lw=1.0))
ax.text(14.8, -1.6, "$x$", fontsize=13)
ax.text(0.8, 14.0, "$y$", fontsize=13)
# dimensions
ax.annotate("", xy=(-10, -12.6), xytext=(10, -12.6),
            arrowprops=dict(arrowstyle="<->", color=GRAY, lw=0.9))
ax.text(0, -15.2, "20 mm", ha="center", fontsize=10, color=GRAY)
ax.annotate("", xy=(-12.6, -10), xytext=(-12.6, 10),
            arrowprops=dict(arrowstyle="<->", color=GRAY, lw=0.9))
ax.text(-13.4, 0, "20 mm", ha="right", va="center", fontsize=10, color=GRAY, rotation=90)
ax.annotate("2 mm", xy=(10, 9), xytext=(11.5, 12.5), fontsize=10, color=GRAY,
            arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
ax.annotate("2 mm", xy=(1, -4), xytext=(4.5, -6.0), fontsize=10, color=GRAY,
            arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
ax.set_title("Cross-section", fontsize=11, color=NAVY)


# ------------------------------------------------------------ the two columns
def column(ax, shape, title, base, top):
    ax.set_xlim(-0.9, 0.9)
    ax.set_ylim(-0.22, 1.25)
    ax.axis("off")
    z = np.linspace(0, 1, 200)
    ax.plot([0, 0], [0, 1], color=GRAY, lw=1.0, ls=(0, (5, 4)))       # straight beam
    ax.plot(0.32 * shape(z), z, color=RED, lw=2.4)                    # buckled shape
    # force at the top, pushing down along the beam
    xt = 0.32 * shape(np.array([1.0]))[0]
    ax.add_patch(FancyArrowPatch((xt, 1.2), (xt, 1.03), arrowstyle="-|>",
                                 mutation_scale=14, color="k", lw=1.4))
    ax.text(xt + 0.06, 1.13, "$F$", fontsize=12)
    for zz, kind in ((0.0, base), (1.0, top)):
        x0 = 0.32 * shape(np.array([zz]))[0]
        if kind == "pin":
            ax.plot([x0], [zz], "o", ms=7, mfc="white", mec="k", mew=1.4)
            ax.add_patch(Polygon([(x0 - 0.13, zz + (0.07 if zz else -0.07) * 1.0),
                                  (x0 - 0.13, zz - (0.07 if zz else -0.07) * 1.0),
                                  (x0 - 0.05, zz)], closed=True, facecolor="white",
                                 edgecolor="k", lw=1.1))
            ax.add_patch(Polygon([(x0 + 0.13, zz + (0.07 if zz else -0.07) * 1.0),
                                  (x0 + 0.13, zz - (0.07 if zz else -0.07) * 1.0),
                                  (x0 + 0.05, zz)], closed=True, facecolor="white",
                                 edgecolor="k", lw=1.1))
        elif kind == "fixed":
            ax.add_patch(Rectangle((-0.3, -0.09), 0.6, 0.09, facecolor="#e6e6e6",
                                   edgecolor="none"))
            ax.plot([-0.3, 0.3], [0, 0], color="k", lw=1.6)
            for xh in np.linspace(-0.28, 0.24, 9):
                ax.plot([xh, xh + 0.05], [-0.09, 0], color=GRAY, lw=0.8)
    ax.text(0.5, 0.02, {"pin": "pinned", "fixed": "fixed"}[base], fontsize=10, color=GRAY)
    ax.text(0.5, 0.95, {"pin": "pinned", "free": "free"}[top], fontsize=10, color=GRAY)
    ax.text(-0.85, 0.5, "$l$ = 1000 mm", fontsize=10, color=GRAY, rotation=90, va="center")
    # the beam runs along z; the sideways direction is left unlabeled on purpose,
    # because which way the beam bends is a question in the handout
    ax.add_patch(FancyArrowPatch((-0.75, -0.17), (-0.75, 0.06), arrowstyle="-|>",
                                 mutation_scale=10, color="k", lw=1.0))
    ax.text(-0.73, 0.06, "$z$", fontsize=11)
    ax.set_title(title, fontsize=11, color=NAVY)


column(axes[1], lambda z: np.sin(np.pi * z), "Both ends pinned", "pin", "pin")
column(axes[2], lambda z: 1 - np.cos(np.pi * z / 2), "One end fixed, one free", "fixed", "free")

fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight", facecolor="white")
print(f"wrote {OUT}")
