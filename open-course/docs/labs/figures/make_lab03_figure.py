#!/usr/bin/env python3
"""Draw the Lab 3 setup figure: the square cantilever, its load, and where each maximum sits.

    python open-course/docs/labs/figures/make_lab03_figure.py

Writes lab03-beam-setup.png beside this script. Dimensions and short labels
only, in the symbols of the course notation page (F for the load, l for the
length); the caption is text in the handout.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent / "lab03-beam-setup.png"
NAVY, ROYAL, GRAY, RED = "#002E5D", "#0047BA", "#6b6b6b", "#b3261e"

fig, ax = plt.subplots(figsize=(11, 4.6), dpi=170)
ax.set_xlim(-1.6, 12.4)
ax.set_ylim(-2.7, 3.2)
ax.set_aspect("equal")
ax.axis("off")

# wall
ax.add_patch(Rectangle((-1.3, -2.0), 1.3, 4.0, facecolor="#e6e6e6", edgecolor="none"))
for y in range(-20, 21, 3):
    ax.plot([-1.3, -0.9], [y / 10 - 0.35, y / 10], color=GRAY, lw=0.8)
ax.plot([0, 0], [-2.0, 2.0], color="k", lw=1.5)

# beam (side view) with a 3D hint
L, h = 9.0, 1.4
ax.add_patch(Rectangle((0, -h / 2), L, h, facecolor="#d8e4f0", edgecolor=NAVY, lw=1.5))
d = 0.45
ax.add_patch(Polygon([(0, h / 2), (L, h / 2), (L + d, h / 2 + d), (d, h / 2 + d)],
                     closed=True, facecolor="#c2d3e8", edgecolor=NAVY, lw=1.2))
ax.add_patch(Polygon([(L, -h / 2), (L, h / 2), (L + d, h / 2 + d), (L + d, -h / 2 + d)],
                     closed=True, facecolor="#aac0dc", edgecolor=NAVY, lw=1.2))
# neutral axis
ax.plot([0, L], [0, 0], color=GRAY, lw=0.9, ls=(0, (6, 4)))
ax.text(L / 2 + 0.6, 0.12, "neutral axis", color=GRAY, fontsize=9, ha="left", va="bottom")

# load
ax.add_patch(FancyArrowPatch((L + 0.2, 2.6), (L + 0.2, h / 2 + 0.5), arrowstyle="-|>",
                             mutation_scale=18, color=RED, lw=2.2))
ax.text(L + 0.45, 2.2, r"$F$ = 100 N", color=RED, fontsize=12, fontweight="bold")

# dimensions
ax.annotate("", xy=(L, -1.55), xytext=(0, -1.55), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.2))
ax.text(L / 2, -1.85, r"$l$ = 50 mm to 10 m", ha="center", va="top", color=NAVY, fontsize=11)
ax.annotate("", xy=(-0.55, h / 2), xytext=(-0.55, -h / 2), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.2))
ax.text(-0.75, 0, r"$h$ = 100 mm", rotation=90, ha="center", va="center", color=NAVY, fontsize=11)
# the width runs into the page, along the oblique edges of the end face
off = 0.32
ax.annotate("", xy=(L + d + off, -h / 2 + d - off), xytext=(L + off, -h / 2 - off),
            arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.0))
ax.text(L + d + off + 0.12, -h / 2 + d / 2 - off, r"$b$ = 100 mm", ha="left", va="center",
        color=NAVY, fontsize=10)

# callouts: where each maximum sits
ax.plot([0.15, 1.6], [h / 2, 2.55], color=ROYAL, lw=1.0)
ax.text(1.7, 2.55, r"largest $\sigma$: top and bottom faces at the wall", color=ROYAL,
        fontsize=10.5, va="center")
ax.plot([L / 2, L / 2 + 0.8], [0, -1.0], color=ROYAL, lw=1.0)
ax.text(L / 2 + 0.9, -1.0, r"largest $\tau$: neutral axis", color=ROYAL, fontsize=10.5, va="center")
ax.text(0.1, -h / 2 - 0.12, r"fixed face, $x$ = 0", color="k", fontsize=9.5, va="top")
ax.text(L - 0.1, h / 2 + d + 0.12, r"$x = l$", color="k", fontsize=9.5, ha="right", va="bottom")

fig.savefig(OUT, bbox_inches="tight", facecolor="white")
print(f"wrote {OUT}")
