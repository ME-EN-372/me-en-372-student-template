#!/usr/bin/env python3
"""Figures for the Exam 1 practice page (canvas-live/pages/exam-1-practice-problems.md).

Run from this directory:  python3 make_figures.py

Three figures: a footbridge plank on new numbers (so that the page does not
answer Homework 4 Problem 1, which uses the original plank), a clevis pin in
single shear, and the strap with a bolt hole, which is copied from the
Homework 3 figure folder because the strap problem moved here unchanged.
Style follows the course homework-figure conventions: black ink for geometry,
gray for dimension lines, blue for applied loads; labels are values or names,
never sentences.
"""

import shutil
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent
HW3_FIGS = OUT.parents[3] / "Week 4" / "Homework" / "figures"

INK = "#111827"
DIM = "#6b7280"
LOAD = "#1d4ed8"
FILL = "#e5e7eb"
FS = 11

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "mathtext.default": "regular",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})


def clean(ax, xlim=None, ylim=None):
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)


def force(ax, tip, tail, label, color=LOAD, lw=2.2, ha="center", va="bottom",
          dx=0.0, dy=0.0, fs=FS):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>",
                                 mutation_scale=16, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=6))
    if label:
        ax.text(tail[0] + dx, tail[1] + dy, label, color=color, ha=ha, va=va,
                fontsize=fs, zorder=7)


def dim_h(ax, x0, x1, y, text, text_dy=-0.06, ext_y=None, fs=FS - 1):
    if ext_y is not None:
        for x in (x0, x1):
            ax.plot([x, x], [ext_y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def dim_v(ax, y0, y1, x, text, text_dx=0.06, fs=FS - 1, ext_x=None,
          ha="left"):
    if ext_x is not None:
        for y in (y0, y1):
            ax.plot([ext_x, x], [y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(x + text_dx, (y0 + y1) / 2, text, color=INK, ha=ha,
            va="center", fontsize=fs, zorder=3)


def ground_hatch(ax, x0, x1, y, n=8):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y - s * 0.8], color=INK, lw=0.8,
                zorder=4)


def pin_support(ax, x, y, h):
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h), (x + h * 0.7, y - h)],
                         closed=True, fc="white", ec=INK, lw=1.4, zorder=4))
    ground_hatch(ax, x - h * 1.1, x + h * 1.1, y - h, n=5)


def roller_support(ax, x, y, h):
    ax.add_patch(Polygon([(x, y), (x - h * 0.6, y - h * 0.75),
                          (x + h * 0.6, y - h * 0.75)],
                         closed=True, fc="white", ec=INK, lw=1.4, zorder=4))
    r = h * 0.12
    for dx in (-h * 0.3, h * 0.3):
        ax.add_patch(Circle((x + dx, y - h * 0.75 - r), r, fc="white",
                            ec=INK, lw=1.2, zorder=4))
    ground_hatch(ax, x - h * 1.0, x + h * 1.0, y - h * 0.75 - 2 * r, n=5)


def practice_plank():
    """Simply supported plank, 2.4 m, 1000 N at midspan; section 150 x 40 laid
    flat with the neutral axis marked."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 2.8),
                                   gridspec_kw={"width_ratios": [2.2, 1]})
    t = 0.09
    ax1.add_patch(Rectangle((0, -t), 2.8, t, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    pin_support(ax1, 0.06, -t, 0.20)
    roller_support(ax1, 2.74, -t, 0.20)
    force(ax1, (1.4, 0.02), (1.4, 0.62), "1000 N (hiker)", color=LOAD,
          dx=0.10, dy=0.02, ha="left", va="bottom", fs=FS - 1)
    dim_h(ax1, 0.06, 2.74, -0.78, "L = 2.4 m", text_dy=-0.06, ext_y=-0.12)
    ax1.text(1.4, -1.12, "load at midspan", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax1, (-0.5, 3.35), (-1.45, 1.0))

    s = 0.006
    ax2.add_patch(Rectangle((-75 * s, -20 * s), 150 * s, 40 * s, fc=FILL,
                            ec=INK, lw=1.4))
    ax2.plot([-85 * s, 85 * s], [0, 0], color=DIM, lw=1.0, ls="--", zorder=5)
    ax2.text(90 * s, 0, "NA", color=INK, ha="left", va="center",
             fontsize=FS - 1)
    dim_h(ax2, -75 * s, 75 * s, 40 * s, "150 mm", text_dy=0.05,
          ext_y=26 * s)
    dim_v(ax2, -20 * s, 20 * s, -95 * s, "40 mm", ext_x=-80 * s,
          text_dx=-0.06, ha="right")
    ax2.text(0, -0.30, "laid flat", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax2, (-1.15, 1.05), (-0.65, 0.65))
    fig.savefig(OUT / "practice-plank.png")
    plt.close(fig)


def practice_clevis_pin():
    """A clevis pin through a shackle ear and a chain eye, sheared on the one
    plane A-A between them; the pin's section enlarged beside it."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.0, 3.2),
                                   gridspec_kw={"width_ratios": [2.4, 1]})
    # pin, with its head on the left
    ax1.add_patch(Rectangle((0.0, -0.10), 1.85, 0.20, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    ax1.add_patch(Rectangle((-0.07, -0.17), 0.07, 0.34, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    # shackle ear (left) and chain eye (right), the two plates the pin passes through
    ax1.add_patch(Rectangle((0.10, -0.36), 0.72, 0.72, fc="none", ec=INK,
                            lw=1.4, zorder=2))
    ax1.add_patch(Rectangle((0.92, -0.36), 0.72, 0.72, fc="none", ec=INK,
                            lw=1.4, zorder=2))
    # plate names inside the plates, clear of the pin and of the plane
    ax1.text(0.46, -0.24, "shackle ear", ha="center", va="center", color=INK,
             fontsize=FS - 2)
    ax1.text(1.28, 0.24, "chain eye", ha="center", va="center", color=INK,
             fontsize=FS - 2)
    # the one shear plane, between the two plates
    ax1.plot([0.87, 0.87], [-0.50, 0.50], color=DIM, lw=1.0, ls="--", zorder=4)
    ax1.text(0.87, 0.53, "A", ha="center", va="bottom", color=INK,
             fontsize=FS)
    ax1.text(0.87, -0.53, "A", ha="center", va="top", color=INK, fontsize=FS)
    # the two pulls: the chain eye down onto its plate, the shackle ear up
    force(ax1, (1.28, 0.38), (1.28, 0.85), "", color=LOAD)
    ax1.text(1.35, 0.66, "V = 1.5 kN", color=LOAD, ha="left", va="center",
             fontsize=FS - 1)
    force(ax1, (0.46, -0.38), (0.46, -0.85), "", color=LOAD)
    ax1.text(0.39, -0.66, "V = 1.5 kN", color=LOAD, ha="right", va="center",
             fontsize=FS - 1)
    clean(ax1, (-0.55, 2.10), (-1.05, 1.05))

    # section A-A, enlarged
    ax2.add_patch(Circle((0, 0), 0.5, fc=FILL, ec=INK, lw=1.4))
    dim_h(ax2, -0.5, 0.5, 0.72, "d = 10 mm", text_dy=0.06, ext_y=0.06)
    ax2.text(0, -0.70, "section A-A", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax2, (-0.95, 0.95), (-1.15, 1.15))
    fig.savefig(OUT / "practice-clevis-pin.png")
    plt.close(fig)


def practice_strap():
    src = HW3_FIGS / "hw3-p4-strap.png"
    shutil.copyfile(src, OUT / "practice-strap.png")


if __name__ == "__main__":
    practice_plank()
    practice_clevis_pin()
    practice_strap()
    print("wrote figures to", OUT)
