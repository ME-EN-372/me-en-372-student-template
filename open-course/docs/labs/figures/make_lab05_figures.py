#!/usr/bin/env python3
"""Draw the Lab 5 key figure: the two refinement histories from the CalculiX checks.

    python docs/labs/figures/make_lab05_figures.py

Writes lab05-convergence-histories.png beside this script. Left panel: the
peak axial stress at the groove root of the notched rod, from
../checks/ccx_lab5_notched_rod.py. Right panel: the largest von Mises stress
on the sharp inside corner of the perpendicular beams, from
../checks/ccx_lab5_sharp_corner.py. The lists below are those scripts'
output; ../checks/check_lab5.py holds the same values, checks them against
the key, and checks that this file and the two scripts' mesh ladders agree
with them.

Axis labels, values and one reference line only: the caption is text in the
key.
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullLocator

OUT = Path(__file__).resolve().parent / "lab05-convergence-histories.png"

# ccx_lab5_notched_rod.py: element size at the groove (mm) and the peak (MPa)
GROOVE_H = [0.4, 0.2, 0.1, 0.05, 0.025]
GROOVE_PEAK = [73.98, 73.87, 73.83, 73.81, 73.81]
# ccx_lab5_sharp_corner.py: element size along the corner edge (mm) and the peak (MPa)
CORNER_H = [2.0, 1.0, 0.5, 0.25, 0.125]
CORNER_PEAK = [9.63, 11.01, 13.29, 13.97, 17.10]

# The chart's peak for the groove: K_t of 2.2 times the net-section stress
F, d, KT_CHART = 10_000.0, 20.0, 2.2          # N, mm, as read in the key
CHART_PEAK = KT_CHART * F / (math.pi * d**2 / 4)   # MPa

ROYAL = "#0047BA"                              # the series, both panels
INK, INK2 = "#191919", "#666666"               # text, secondary text
GRID, AXIS = "#e7e7e7", "#c2c2c2"              # hairlines

plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})


def frame(ax, h, ymax, ystep, title, xlabel, ylabel):
    """Log element-size axis, coarse mesh on the left; y from zero."""
    ax.set_xscale("log")
    ax.set_xlim(h[0] * 1.4, h[-1] / 1.4)
    ax.set_xticks(h)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_ylim(0, ymax)
    ax.set_yticks([ystep * k for k in range(int(round(ymax / ystep)) + 1)])
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
    ax.tick_params(colors=INK2, labelcolor=INK2, length=3)
    ax.set_title(title, loc="left", color=INK, fontsize=12.5, pad=10)
    ax.set_xlabel(xlabel, color=INK2)
    ax.set_ylabel(ylabel, color=INK2)


def history(ax, h, peak):
    ax.plot(h, peak, color=ROYAL, lw=2, solid_joinstyle="round",
            solid_capstyle="round", marker="o", ms=8, mfc=ROYAL,
            mec="white", mew=1.5, zorder=3, clip_on=False)


def value(ax, x, y, text, ha="center"):
    ax.annotate(text, (x, y), xytext=(0, 9), textcoords="offset points",
                ha=ha, va="bottom", color=INK, fontsize=11)


fig, (left, right) = plt.subplots(1, 2, figsize=(10.5, 3.9),
                                  gridspec_kw={"wspace": 0.32})

frame(left, GROOVE_H, 90, 20, r"Groove, $r$ = 2 mm",
      r"Element size at the groove, $h$ (mm)", "Peak axial stress (MPa)")
left.axhline(CHART_PEAK, color=INK2, lw=1.5, ls=(0, (4, 3)), zorder=2)
left.text(0.99, CHART_PEAK - 3, rf"chart $K_t\sigma_0$ = {CHART_PEAK:.1f}",
          transform=left.get_yaxis_transform(), ha="right", va="top",
          color=INK2, fontsize=11)
history(left, GROOVE_H, GROOVE_PEAK)
value(left, GROOVE_H[0], GROOVE_PEAK[0], f"{GROOVE_PEAK[0]:.2f}")
value(left, GROOVE_H[-1], GROOVE_PEAK[-1], f"{GROOVE_PEAK[-1]:.2f}")

frame(right, CORNER_H, 20, 5, "Sharp inside corner",
      r"Element size along the corner edge, $h$ (mm)",
      "Peak von Mises stress (MPa)")
history(right, CORNER_H, CORNER_PEAK)
value(right, CORNER_H[0], CORNER_PEAK[0], f"{CORNER_PEAK[0]:.1f}")
value(right, CORNER_H[-1], CORNER_PEAK[-1], f"{CORNER_PEAK[-1]:.1f}")

fig.savefig(OUT)
print(f"wrote {OUT}")
