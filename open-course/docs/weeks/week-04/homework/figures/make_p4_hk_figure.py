#!/usr/bin/env python3
"""HW3 Problem 4: the breaker-bar figure with the socket-end section circled,
beside an end view of the shank marking the two candidate critical points.

H is the top and bottom of the shank, where the bending stress peaks and the
transverse shear is zero. K is on the neutral axis at the sides, where the
transverse shear peaks and adds to the torsional shear. Asked for on
2026-09-23 while reading the Problem 4 solution: "where is point H and K?
should have been labeled visually in a repeat copy of the diagram".

    python "canvas-weekly/Week 4/Homework/figures/make_p4_hk_figure.py"

Writes sol-p4-critical-points.png beside this script.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Arc, Circle, Ellipse, FancyArrowPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = HERE / "hw3-p4-breaker.png"
OUT = HERE / "sol-p4-critical-points.png"

BLUE = "#1f4fd8"
RED = "#b8312f"
INK = "#222222"
DIM = "#666666"

fig = plt.figure(figsize=(14, 6), dpi=100)
gs = fig.add_gridspec(1, 2, width_ratios=[1.55, 1.0], wspace=0.02)

# left: the problem figure with the section circled
ax = fig.add_subplot(gs[0])
img = plt.imread(SRC)
ax.imshow(img)
ax.set_axis_off()
h, w = img.shape[:2]
sx, sy = 0.400 * w, 0.455 * h          # the socket end of the shank in the rendered view
ax.add_patch(Ellipse((sx, sy), 0.075 * w, 0.20 * h, angle=-12, fill=False, ec=RED, lw=3))
ax.annotate("the section:\nsocket end of the shank", xy=(sx + 0.03 * w, sy + 0.08 * h),
            xytext=(0.20 * w, 0.70 * h), color=RED, fontsize=15, ha="center",
            arrowprops=dict(arrowstyle="-|>", color=RED, lw=2))

# right: end view of the shank at that section
ax2 = fig.add_subplot(gs[1])
ax2.set_aspect("equal")
ax2.set_xlim(-2.2, 2.2)
ax2.set_ylim(-2.35, 2.35)
ax2.set_axis_off()
r = 1.0
ax2.add_patch(Circle((0, 0), r, fill=True, fc="#e4e6ee", ec=INK, lw=2.5))
ax2.plot([-1.7, 1.7], [0, 0], color=DIM, lw=1.4, linestyle=(0, (6, 4)))
ax2.text(1.75, 0.0, "neutral axis\n(M bends about it)", color=DIM, fontsize=12, va="center")
for x, y, lab, dx, dy in ((0, r, "H", 0, 0.12), (0, -r, "H", 0, -0.12), (-r, 0, "K", -0.14, 0), (r, 0, "K", 0.14, 0)):
    ax2.add_patch(Circle((x, y), 0.09, fc=RED, ec=RED, zorder=5))
    ax2.text(x + dx, y + dy, lab, color=RED, fontsize=18, fontweight="bold",
             ha="center" if dx == 0 else ("right" if dx < 0 else "left"),
             va="center" if dy == 0 else ("bottom" if dy > 0 else "top"))
# the torque, an arc around the section
ax2.add_patch(Arc((0, 0), 2.9, 2.9, angle=0, theta1=200, theta2=340, color=BLUE, lw=2.2))
ax2.add_patch(FancyArrowPatch((1.36, -0.50), (1.44, -0.40), arrowstyle="-|>", mutation_scale=22, color=BLUE, lw=2.2))
ax2.text(0, -1.62, "T = 62.5 N·m", color=BLUE, fontsize=13, ha="center", va="top")
# the transverse shear, straight down, and the bending sense
ax2.add_patch(FancyArrowPatch((-1.55, 0.95), (-1.55, 0.15), arrowstyle="-|>", mutation_scale=22, color=BLUE, lw=2.2))
ax2.text(-1.62, 1.05, "V = 250 N", color=BLUE, fontsize=13, ha="center", va="bottom")
ax2.text(0, 2.2, "end view, d = 16 mm", color=INK, fontsize=14, ha="center", va="top")
# the explanation of H and K lives in the guide under the image, not in the pixels
ax2.set_ylim(-2.0, 2.35)

fig.savefig(OUT, dpi=100, facecolor="white", bbox_inches="tight")
print(f"wrote {OUT}")
