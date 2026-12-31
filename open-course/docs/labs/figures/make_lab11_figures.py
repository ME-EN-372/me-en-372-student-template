#!/usr/bin/env python3
"""Draw the Lab 11 key's figure: the press fit's contact pressure along the interface.

    python make_lab11_figures.py

Reads lab11-contact-pressure.csv beside this script, which
docs/labs/checks/ccx_lab11_cylinder_pressfit.py writes with
--profile (CalculiX, one shaft end held, mu = 0.2, contact meshes of 0.25 and
0.125 mm), and writes lab11-contact-pressure.png beside it. Axes, labels and
values only; the caption is text on the key page (captions are never drawn
into a figure).
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
DATA, OUT = HERE / "lab11-contact-pressure.csv", HERE / "lab11-contact-pressure.png"
Y0, L, P_HAND = 10.0, 40.0, 150.0             # hub starts at y = 10 mm, 40 mm long; H-2
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
SERIES = {0.25: "#257de0", 0.125: "#f47230"}  # categorical slots 1 and 2, fixed order

rows = [r for r in csv.reader(line for line in DATA.open() if not line.startswith("#"))][1:]
prof = {}
for h, y, p in rows:
    prof.setdefault(float(h), []).append((float(y) - Y0, float(p)))
prof = {h: np.array(sorted(v)) for h, v in prof.items()}

plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": INK2})
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 3.9), dpi=160, sharey=True,
                               gridspec_kw=dict(width_ratios=[2.3, 1], wspace=0.08))
for ax in (ax1, ax2):
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.axhline(P_HAND, color=INK2, lw=1.2, ls=(0, (5, 4)))
    for h in (0.25, 0.125):
        x, p = prof[h].T
        ax.plot(x, p, color=SERIES[h], lw=1.6, label=f"{h:g} mm contact mesh")

# Whole interface: the stations a report might choose.
x, p = prof[0.125].T
for xs, name, dx, ha in ((2.0, "2 mm in", 9, "left"), (L / 2, "mid-length", 0, "center"),
                         (L - 2.0, "2 mm in", -9, "right")):
    ps = float(np.interp(xs, x, p))
    ax1.plot(xs, ps, "o", ms=6, mfc="white", mec=INK, mew=1.2, zorder=5)
    ax1.annotate(name, (xs, ps), xytext=(dx, 16), textcoords="offset points",
                 ha=ha, color=INK, fontsize=9)
ax1.text(L / 2, P_HAND - 12, "H-2, 150 MPa", ha="center", va="top", color=INK2, fontsize=9)
ax1.set_xlim(0, L)
ax1.set_ylim(0, 540)
ax1.set_xlabel("Position along the hub (mm)")
ax1.set_ylabel("Contact pressure (MPa)")
ax1.set_title("Whole interface", fontsize=10, color=INK, loc="left")
ax1.legend(loc="upper center", frameon=False, fontsize=9)

# The last 3 mm at the end with the larger peak, where the meshes part.
ax2.set_xlim(L - 3, L + 0.15)
for h, dy in ((0.25, -4), (0.125, 4)):
    xe, pe = prof[h][-1]
    ax2.annotate(f"{pe:.0f}", (xe, pe), xytext=(-6, dy), textcoords="offset points",
                 ha="right", va="center", color=INK, fontsize=9)
ax2.set_xlabel("Position along the hub (mm)")
ax2.set_title("Last 3 mm, at the end face", fontsize=10, color=INK, loc="left")

fig.savefig(OUT, bbox_inches="tight", facecolor="white")
print(f"wrote {OUT}")
