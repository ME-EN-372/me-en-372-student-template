#!/usr/bin/env python3
"""Generate the dimensioned figures for Homework 4 (Week 5), the deflection set.

Run from this directory:  python3 make_figures.py
Outputs PNG files alongside this script. Regenerate after any edit to the
homework numbers so the figures and text never disagree.

The combined-loading figures in this folder that this set does not use (sign
post, spindle, breaker bar, handlebar, two Mohr's-circle solution figures) are
drawn by make_figures_combined.py.

The sol_* functions draw the solution-guide figures: the
plank's shear and moment diagrams, the closet rod's two superposed cases, the
bike-rack arm's cut free body and elastic curve, the plant bracket's
deflection curve against the straight-line guess, and the shelf's sag against
thickness. Every number on them is computed here from the problem data, not
typed, so a changed number cannot leave a stale figure behind.

Style follows the course homework-figure conventions (see
canvas-weekly/Week 2/Homework/figures/make_figures.py): black ink for
geometry, gray for dimension lines, blue for applied loads, red for
reactions/results; every arrow is text-labeled; labels stay clear of drawn
lines; no floating parts.
"""

import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension/extension lines
LOAD = "#1d4ed8"     # applied forces/torques (blue)
REACT = "#b91c1c"    # reactions & results (red)
FILL = "#e5e7eb"     # member fill
FS = 11              # base font size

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
    """Arrow from tail to tip (tip = point of application)."""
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


def dim_v(ax, y0, y1, x, text, text_dx=0.06, fs=FS - 1, ext_x=None):
    if ext_x is not None:
        for y in (y0, y1):
            ax.plot([ext_x, x], [y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(x + text_dx, (y0 + y1) / 2, text, color=INK, ha="left",
            va="center", fontsize=fs, zorder=3)


def ground_hatch(ax, x0, x1, y, below=True, n=8):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    d = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y + d * s * 0.8], color=INK, lw=0.8,
                zorder=4)


def wall_hatch(ax, x, y0, y1, side="left", n=7):
    """Vertical wall line with hatching on the `side` of it."""
    ax.plot([x, x], [y0, y1], color=INK, lw=1.4, zorder=4)
    s = (y1 - y0) / n
    d = -1 if side == "left" else 1
    for i in range(n):
        y = y0 + s * (i + 1)
        ax.plot([x, x + d * s * 0.8], [y, y - s * 0.8], color=INK, lw=0.8,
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


def udl(ax, x0, x1, y_beam, h, label, n=9, fs=FS - 1, label_dy=0.08):
    """Uniform distributed load: header line + evenly spaced down arrows."""
    ax.plot([x0, x1], [y_beam + h, y_beam + h], color=LOAD, lw=1.4, zorder=5)
    s = (x1 - x0) / (n - 1)
    for i in range(n):
        x = x0 + i * s
        ax.add_patch(FancyArrowPatch((x, y_beam + h), (x, y_beam + 0.01),
                                     arrowstyle="-|>", mutation_scale=9,
                                     lw=1.1, color=LOAD, shrinkA=0,
                                     shrinkB=0, zorder=5))
    ax.text((x0 + x1) / 2, y_beam + h + label_dy, label, color=LOAD,
            ha="center", va="bottom", fontsize=fs, zorder=6)


# ----------------------------------------------------------------------
# Homework figures
# ----------------------------------------------------------------------

def hw4_p1_plank():
    """The footbridge plank: a simply supported beam with a hiker at midspan,
    and the two orientations of its cross-section (laid flat, on edge)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.0),
                                   gridspec_kw={"width_ratios": [2.0, 1.15]})
    t = 0.09
    ax1.add_patch(Rectangle((0, -t), 2.4, t, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    pin_support(ax1, 0.06, -t, 0.20)
    roller_support(ax1, 2.34, -t, 0.20)
    force(ax1, (1.2, 0.02), (1.2, 0.62), "800 N (hiker)", color=LOAD,
          dx=0.10, dy=0.02, ha="left", va="bottom", fs=FS - 1)
    dim_h(ax1, 0.06, 2.34, -0.78, "L = 2.0 m", text_dy=-0.06, ext_y=-0.12)
    ax1.text(1.2, -1.12, "load at midspan",
             ha="center", va="top", color=INK, fontsize=FS - 1)
    clean(ax1, (-0.5, 2.95), (-1.75, 1.0))

    # cross-sections: flat and on edge (mm * scale)
    s = 0.006
    ax2.add_patch(Rectangle((-70 * s, -19 * s), 140 * s, 38 * s, fc=FILL,
                            ec=INK, lw=1.4))
    dim_h(ax2, -70 * s, 70 * s, 38 * s, "140 mm", text_dy=0.05,
          ext_y=25 * s)
    dim_v(ax2, -19 * s, 19 * s, 92 * s, "38 mm", ext_x=76 * s)
    ax2.text(0, -0.32, "laid flat", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    ax2.add_patch(Rectangle((-19 * s, -0.62 - 140 * s), 38 * s, 140 * s,
                            fc=FILL, ec=INK, lw=1.4))
    dim_v(ax2, -0.62 - 140 * s, -0.62, 40 * s, "140 mm", ext_x=25 * s)
    ax2.text(0, -0.70 - 140 * s, "on edge", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-0.75, 1.15), (-1.85, 0.55))
    fig.savefig(OUT / "hw4-p1-plank.png")
    plt.close(fig)


def hw4_p2_closet_rod():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.0),
                                   gridspec_kw={"width_ratios": [2.4, 1]})
    t = 0.05
    ax1.add_patch(Rectangle((0, -t), 1.2, t, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    pin_support(ax1, 0, -t, 0.11)
    roller_support(ax1, 1.2, -t, 0.11)
    udl(ax1, 0.02, 1.18, 0, 0.16, "clothes:  w = 60 N/m", n=13)
    force(ax1, (0.6, -0.52), (0.6, -0.06), "", color=LOAD)
    ax1.text(0.66, -0.33, "garment bag\nF = 80 N", color=LOAD, ha="left",
             va="center", fontsize=FS - 1)
    dim_h(ax1, 0, 1.2, -0.72, "L = 1.2 m", text_dy=-0.045, ext_y=-0.58)
    ax1.text(0.6, -0.90, "brackets: simple supports", ha="center",
             va="top", color=INK, fontsize=FS - 2)
    clean(ax1, (-0.30, 1.75), (-1.08, 0.45))

    # right: tube cross-section
    ax2.add_patch(Circle((0, 0), 0.5, fc=FILL, ec=INK, lw=1.4))
    ax2.add_patch(Circle((0, 0), 0.44, fc="white", ec=INK, lw=1.2))
    dim_h(ax2, -0.5, 0.5, 0.72, "OD = 25 mm", text_dy=0.06, ext_y=0.06)
    ax2.plot([0.47, 0.86], [-0.30, -0.62], color=DIM, lw=0.8)
    ax2.text(0.88, -0.68, "wall = 1.5 mm", color=INK, ha="left", va="top",
             fontsize=FS - 1)
    ax2.text(0, -1.12, "steel tube\ncross-section", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-0.95, 1.9), (-1.75, 1.05))
    fig.savefig(OUT / "hw4-p2-closet-rod.png")
    plt.close(fig)


def hw4_p3_rack_arm():
    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    t = 0.045
    wall_hatch(ax, 0, -0.30, 0.30, side="left")
    ax.add_patch(Rectangle((0, -t / 2), 0.30, t, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    ax.text(0.06, 0.35, "wall plate (fixed)", ha="left", va="bottom",
            color=INK, fontsize=FS - 1)
    force(ax, (0.30, -0.26), (0.30, -0.04), "", color=LOAD)
    ax.text(0.335, -0.17, "F = 200 N (bike)", color=LOAD, ha="left",
            va="center", fontsize=FS - 1)
    dim_h(ax, 0, 0.30, 0.16, "", ext_y=0.04)
    ax.text(0.155, 0.205, "L = 300 mm", color=INK, ha="left", va="bottom",
            fontsize=FS - 1)
    ax.add_patch(FancyArrowPatch((0.015, -0.10), (0.10, -0.10),
                                 arrowstyle="-|>", mutation_scale=10,
                                 lw=1.0, color=DIM, zorder=5))
    ax.text(0.11, -0.10, "x", color=DIM, ha="left", va="center",
            fontsize=FS - 1)
    ax.text(0.32, -0.36, "solid round bar, d = 16 mm", ha="center", va="top",
            color=INK, fontsize=FS - 1)
    clean(ax, (-0.12, 0.66), (-0.50, 0.48))
    fig.savefig(OUT / "hw4-p3-rack-arm.png")
    plt.close(fig)


def hw4_p4_plant_bracket():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.9),
                                   gridspec_kw={"width_ratios": [2.6, 1]})
    t = 0.032
    wall_hatch(ax1, 0, -0.28, 0.28, side="left")
    ax1.add_patch(Rectangle((0, -t / 2), 0.40, t, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    ax1.text(-0.03, 0.33, "wall mount (fixed)", ha="left", va="bottom",
             color=INK, fontsize=FS - 1)
    force(ax1, (0.40, -0.27), (0.40, -0.04), "", color=LOAD)
    ax1.text(0.435, -0.14, "P = 180 N (plant)", color=LOAD, ha="left",
             va="center", fontsize=FS - 1)
    ax1.plot([0.20], [-0.016], marker="v", color=INK, ms=6, zorder=6)
    ax1.plot([0.20, 0.20], [-0.04, -0.26], color=DIM, lw=0.8, zorder=2)
    ax1.text(0.18, -0.30, "planned second hook at midspan\n"
             "(200 mm from the wall)", ha="center",
             va="top", color=INK, fontsize=FS - 2)
    dim_h(ax1, 0, 0.40, 0.15, "L = 400 mm", text_dy=0.035, ext_y=0.035)
    clean(ax1, (-0.12, 0.76), (-0.52, 0.42))

    # right: rectangular cross-section, 6 wide x 32 deep (mm)
    ax2.add_patch(Rectangle((-0.06, -0.32), 0.12, 0.64, fc=FILL, ec=INK,
                            lw=1.4))
    dim_h(ax2, -0.06, 0.06, 0.44, "6 mm", text_dy=0.05, ext_y=0.34)
    dim_v(ax2, -0.32, 0.32, 0.22, "32 mm", ext_x=0.08)
    ax2.text(0, -0.50, "flat-bar\ncross-section", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-0.45, 0.85), (-0.95, 0.60))
    fig.savefig(OUT / "hw4-p4-plant-bracket.png")
    plt.close(fig)


def hw4_p5_bookshelf():
    """A simply supported shelf under books plus a speaker at midspan.

    The thickness is called out because the whole problem is solving for
    it: part (b) sets the total deflection equal to span/360 and inverts
    the h-cubed.
    """
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    L, th = 3.0, 0.16

    # the shelf
    ax.add_patch(Rectangle((0, 0), L, th, fc=FILL, ec=INK, lw=1.4, zorder=3))
    pin_support(ax, 0, 0, 0.30)
    roller_support(ax, L, 0, 0.30)

    udl(ax, 0.06, L - 0.06, th, 0.30, "")
    ax.text(0.06, th + 0.38, "books: 22 kg\n(uniform)", color=LOAD,
            ha="left", va="bottom", fontsize=FS - 1, zorder=6)
    force(ax, (L / 2, th + 0.05), (L / 2, th + 0.95),
          "speaker\n6 kg", ha="center")

    dim_h(ax, 0, L, -0.52, "L = 900 mm")
    ax.text(L / 2, -0.95, "width b = 250 mm (front to back), "
            "thickness $h$ to be chosen", ha="center", va="top",
            fontsize=FS - 1, color=INK)
    ax.text(L / 2, -1.30, "pine, E = 9 GPa", ha="center", va="top",
            fontsize=FS - 1, color=INK)

    clean(ax, xlim=(-0.45, L + 0.45), ylim=(-1.65, 1.5))
    fig.savefig(OUT / "hw4-p5-bookshelf.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Solution-guide figures. Deflection y is positive upward, as in Shigley,
# so a sag is negative. Every labeled number is computed below.
# ----------------------------------------------------------------------

G = 9.81


def _axes_style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)


def _fmt(v, nd):
    """Format a signed value with a true minus sign."""
    s = f"{v:.{nd}f}"
    return s.replace("-", "−")


def sol_p1_vm():
    """Plank: loading with reactions, then V and M against x."""
    F, L = 800.0, 2.0
    R = F / 2
    Mmax = F * L / 4
    fig, (axl, axv, axm) = plt.subplots(
        3, 1, figsize=(7.2, 6.6), sharex=True,
        gridspec_kw={"height_ratios": [0.9, 1, 1], "hspace": 0.14})

    t = 0.06
    axl.add_patch(Rectangle((0, -t / 2), L, t, fc=FILL, ec=INK, lw=1.2))
    force(axl, (L / 2, t / 2 + 0.02), (L / 2, 0.75), f"F = {F:.0f} N",
          color=LOAD, dx=0.05, dy=0.02, ha="left", fs=FS - 1)
    for x in (0.0, L):
        force(axl, (x, -t / 2 - 0.02), (x, -0.75), "", color=REACT)
    axl.text(0.05, -0.62, f"$R_A$ = {R:.0f} N", ha="left", va="center",
             color=REACT, fontsize=FS - 1)
    axl.text(L - 0.05, -0.62, f"$R_B$ = {R:.0f} N", ha="right", va="center",
             color=REACT, fontsize=FS - 1)
    axl.set_ylim(-1.0, 1.05)
    axl.axis("off")

    xs = [0, 0, L / 2, L / 2, L, L]
    vs = [0, R, R, -R, -R, 0]
    axv.plot(xs, vs, color=INK, lw=2.0)
    axv.fill_between([0, L / 2], [R, R], color=LOAD, alpha=0.12, lw=0)
    axv.fill_between([L / 2, L], [-R, -R], color=LOAD, alpha=0.12, lw=0)
    axv.axhline(0, color=DIM, lw=0.9)
    axv.text(L / 4, R + 40, f"+{R:.0f} N", ha="center", va="bottom",
             color=INK, fontsize=FS - 1)
    axv.text(3 * L / 4, -R - 40, f"−{R:.0f} N", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    axv.text(L / 2 + 0.04, 60, "V = 0", ha="left",
             va="bottom", color=REACT, fontsize=FS - 2)
    axv.set_ylabel("V (N)")
    axv.set_ylim(-640, 640)
    axv.set_yticks([-R, 0, R])

    axm.plot([0, L / 2, L], [0, Mmax, 0], color=INK, lw=2.0)
    axm.fill_between([0, L / 2, L], [0, Mmax, 0], color=LOAD, alpha=0.12,
                     lw=0)
    axm.axhline(0, color=DIM, lw=0.9)
    axm.plot([L / 2], [Mmax], "o", color=REACT, ms=5)
    axm.text(L / 2 + 0.06, Mmax + 10,
             f"$M_{{max}}$ = {Mmax:.0f} N·m", ha="left",
             va="bottom", color=REACT, fontsize=FS - 1)
    axm.text(0.66, 25, f"area under V:\n{R:.0f}(1.0)",
             ha="center", va="bottom", color=DIM, fontsize=FS - 2)
    axm.set_ylabel("M (N·m)")
    axm.set_xlabel("x (m)")
    axm.set_ylim(-60, 520)
    axm.set_yticks([0, Mmax])
    axm.set_xticks([0, 0.5, 1.0, 1.5, 2.0])
    for ax in (axv, axm):
        _axes_style(ax)
    fig.align_ylabels((axv, axm))
    fig.savefig(OUT / "sol-p1-vm-diagrams.png")
    plt.close(fig)


def sol_p2_superposition():
    """Closet rod: uniform load alone + center load alone = both."""
    w, F, L = 60.0, 80.0, 1.2
    d_o, d_i = 0.025, 0.022
    EI = 207e9 * math.pi * (d_o**4 - d_i**4) / 64
    yw = -5 * w * L**4 / (384 * EI) * 1e3
    yF = -F * L**3 / (48 * EI) * 1e3

    x = np.linspace(0, L, 200)
    shape_w = x * (L**3 - 2 * L * x**2 + x**3)
    shape_w = shape_w / shape_w.max()
    xa = np.where(x <= L / 2, x, L - x)
    shape_F = xa * (3 * L**2 - 4 * xa**2)
    shape_F = shape_F / shape_F.max()

    k = 0.07  # drawing units per mm of sag, the same in all three panels
    fig, axs = plt.subplots(1, 3, figsize=(10.0, 2.7))
    cases = (
        (yw * shape_w, True, False, f"$y_w$ = {_fmt(yw, 2)} mm",
         "uniform load alone\n(Table A-9, case 7)"),
        (yF * shape_F, False, True, f"$y_F$ = {_fmt(yF, 2)} mm",
         "center load alone\n(Table A-9, case 5)"),
        (yw * shape_w + yF * shape_F, True, True,
         f"y = {_fmt(yw + yF, 2)} mm", "both loads: add the\ntwo sags at midspan"),
    )
    for ax, (ys, has_w, has_F, lab, note) in zip(axs, cases):
        ax.plot([0, L], [0, 0], color=DIM, lw=0.9, ls=(0, (4, 3)))
        ax.plot(x, ys * k, color=INK, lw=2.4)
        for xs_ in (0.0, L):
            ax.add_patch(Polygon([(xs_, 0), (xs_ - 0.05, -0.08),
                                  (xs_ + 0.05, -0.08)], closed=True,
                                 fc="white", ec=INK, lw=1.2, zorder=4))
        if has_w:
            udl(ax, 0.04, L - 0.04, 0.03, 0.12, "", n=9, fs=FS - 2)
            ax.text(0.30 if has_F else L / 2, 0.17, "w = 60 N/m",
                    color=LOAD, ha="center", va="bottom", fontsize=FS - 2)
        if has_F:
            top = 0.42 if has_w else 0.30
            force(ax, (L / 2, 0.03 if not has_w else 0.17), (L / 2, top),
                  "F = 80 N", color=LOAD, dx=0.04, dy=-0.06, ha="left",
                  va="bottom", fs=FS - 2)
        ymid = ys[len(ys) // 2] * k
        ax.text(L / 2, ymid - 0.05, lab, ha="center", va="top", color=REACT,
                fontsize=FS - 1)
        ax.text(L / 2, -0.52, note, ha="center", va="top", color=INK,
                fontsize=FS - 2)
        ax.set_xlim(-0.1, L + 0.1)
        ax.set_ylim(-0.85, 0.55)
        ax.axis("off")
    fig.text(0.355, 0.62, "+", ha="center", va="center", fontsize=20,
             color=INK)
    fig.text(0.648, 0.62, "=", ha="center", va="center", fontsize=20,
             color=INK)
    fig.savefig(OUT / "sol-p2-superposition.png")
    plt.close(fig)


def sol_p3_cut_and_curve():
    """Bike-rack arm: free body of the piece beyond a cut at x, and the
    elastic curve with its tip values."""
    F, L, d = 200.0, 0.300, 0.016
    EI = 207e9 * math.pi * d**4 / 64
    ytip = -F * L**3 / (3 * EI) * 1e3
    th = -F * L**2 / (2 * EI)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.0, 3.3),
                                   gridspec_kw={"width_ratios": [1.1, 1]})
    # left: the free body from the cut at x to the tip, in mm
    xc, xt, t = 110.0, 300.0, 16.0
    ax1.add_patch(Rectangle((xc, -t / 2), xt - xc, t, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    ax1.add_patch(FancyArrowPatch((xt, -t / 2 - 2), (xt, -t / 2 - 70),
                                  arrowstyle="-|>", mutation_scale=16,
                                  lw=2.2, color=LOAD, zorder=6))
    ax1.text(xt + 8, -50, "F = 200 N", color=LOAD, ha="left", va="center",
             fontsize=FS - 1)
    ax1.add_patch(FancyArrowPatch((xc, t / 2 + 2), (xc, t / 2 + 70),
                                  arrowstyle="-|>", mutation_scale=14,
                                  lw=2.0, color=REACT, zorder=6))
    ax1.text(xc + 8, 62, "V", color=REACT, ha="left", va="center",
             fontsize=FS)
    ax1.add_patch(FancyArrowPatch((xc - 4, -34), (xc - 4, 34),
                                  connectionstyle="arc3,rad=-0.9",
                                  arrowstyle="-|>", mutation_scale=14,
                                  lw=1.8, color=REACT, zorder=6))
    ax1.text(xc - 42, 0, "M", color=REACT, ha="right", va="center",
             fontsize=FS)
    ax1.text(xc + 6, -t / 2 - 8, "cut at x", ha="left", va="top",
             color=INK, fontsize=FS - 2)
    dim_h(ax1, xc, xt, 96, "L − x", text_dy=6, ext_y=t / 2 + 4)
    ax1.text((xc + xt) / 2, -112, "M(x) = −F(L−x)",
             ha="center", va="top", color=INK, fontsize=FS - 1)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_xlim(20, 400)
    ax1.set_ylim(-160, 130)

    # right: the elastic curve y(x), in mm
    x = np.linspace(0, L, 200)
    y = F * x**2 * (x - 3 * L) / (6 * EI) * 1e3
    ax2.plot(x * 1e3, y, color=INK, lw=2.0)
    ax2.axhline(0, color=DIM, lw=0.9)
    ax2.plot([L * 1e3], [ytip], "o", color=REACT, ms=5)
    ax2.text(L * 1e3 - 6, ytip - 0.12, f"y(L) = {_fmt(ytip, 2)} mm",
             ha="right", va="top", color=REACT, fontsize=FS - 1)
    ax2.text(L * 1e3 - 6, ytip - 0.42,
             f"θ(L) = {_fmt(math.degrees(th), 2)}°",
             ha="right", va="top", color=REACT, fontsize=FS - 1)
    ax2.set_xlabel("x from the wall (mm)")
    ax2.set_ylabel("y (mm)")
    ax2.set_xlim(0, 320)
    ax2.set_ylim(-3.6, 0.4)
    _axes_style(ax2)
    fig.savefig(OUT / "sol-p3-cut-and-curve.png")
    plt.close(fig)


def sol_p4_curve():
    """Plant bracket: the case 1 curve against the straight-line guess."""
    P, L = 180.0, 0.400
    EI = 207e9 * 0.006 * 0.032**3 / 12
    x = np.linspace(0, L, 200)
    y = P * x**2 * (x - 3 * L) / (6 * EI) * 1e3
    ytip = y[-1]
    ymid = P * (L / 2)**2 * (L / 2 - 3 * L) / (6 * EI) * 1e3
    yguess = ytip / 2

    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    ax.axhline(0, color=DIM, lw=0.9)
    ax.plot([0, L * 1e3], [0, ytip], color=DIM, lw=1.4, ls=(0, (5, 3)))
    ax.plot(x * 1e3, y, color=INK, lw=2.2)
    ax.plot([L * 1e3], [ytip], "o", color=INK, ms=5)
    ax.text(L * 1e3 - 6, ytip - 0.05, f"tip: {_fmt(ytip, 2)} mm",
            ha="right", va="top", color=INK, fontsize=FS - 1)
    ax.plot([200], [ymid], "o", color=REACT, ms=6, zorder=5)
    ax.plot([200], [yguess], "o", color=DIM, ms=6, zorder=5)
    ax.annotate(f"{_fmt(ymid, 3)} mm = (5/16) tip", (200, ymid),
                xytext=(245, -0.16), ha="left", va="center", color=REACT,
                fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-", color=REACT, lw=0.8))
    ax.annotate(f"straight-line guess: {_fmt(yguess, 3)} mm",
                (200, yguess), xytext=(40, -0.98), ha="left", va="center",
                color=DIM, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-", color=DIM, lw=0.8))
    ax.add_patch(FancyArrowPatch((200, ymid - 0.02), (200, yguess + 0.02),
                                 arrowstyle="<|-|>", mutation_scale=9,
                                 lw=1.0, color=REACT, shrinkA=0, shrinkB=0))
    ax.annotate(f"{abs(ymid - yguess):.2f} mm higher",
                (200, (ymid + yguess) / 2), xytext=(20, -0.72), ha="left",
                va="center", color=REACT, fontsize=FS - 1,
                arrowprops=dict(arrowstyle="-", color=REACT, lw=0.8))
    ax.set_xlabel("x from the wall (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_xlim(0, 420)
    ax.set_ylim(-1.35, 0.15)
    ax.set_xticks([0, 100, 200, 300, 400])
    _axes_style(ax)
    fig.savefig(OUT / "sol-p4-curve.png")
    plt.close(fig)


def sol_p5_sag_vs_h():
    """Shelf: midspan sag against thickness, for the stated books and for
    twice the books, with the span/360 limit."""
    L, b, E = 0.900, 0.250, 9e9
    F = 6 * G

    def sag(h_mm, books_kg):
        w = books_kg * G / L
        h = h_mm / 1e3
        return (5 * w * L**4 / 384 + F * L**3 / 48) * 12 / (E * b * h**3) * 1e3

    def hmin(books_kg, lim):
        w = books_kg * G / L
        return ((5 * w * L**4 / 384 + F * L**3 / 48) * 12
                / (E * b * lim / 1e3)) ** (1 / 3) * 1e3

    lim = L / 360 * 1e3
    h = np.linspace(14, 26, 300)
    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.plot(h, sag(h, 22), color=INK, lw=2.2)
    ax.plot(h, sag(h, 44), color=INK, lw=1.6, ls=(0, (5, 3)))
    ax.axhline(lim, color=REACT, lw=1.2)
    ax.text(25.9, lim + 0.2, f"limit L/360 = {lim:.2f} mm", ha="right",
            va="bottom", color=REACT, fontsize=FS - 1)
    ax.text(14.2, 2.95, "22 kg of books", ha="left", va="center",
            color=INK, fontsize=FS - 1)
    ax.text(19.6, 4.9, "44 kg (books doubled)", ha="left", va="center",
            color=INK, fontsize=FS - 1)
    h1 = hmin(22, lim)
    h2 = hmin(44, lim)
    for hh, books, txt, dx, ha in (
            (18, 22, f"18 mm: {sag(18, 22):.2f} mm", -0.15, "right"),
            (19, 22, f"19 mm: {sag(19, 22):.2f} mm", 0.25, "left"),
            (19, 44, f"19 mm, doubled: {sag(19, 44):.2f} mm", 0.25, "left")):
        ax.plot([hh], [sag(hh, books)], "o", color=INK, ms=5, zorder=5)
        ty = sag(hh, books) - (0.45 if hh == 18 else 0.0)
        ax.text(hh + dx, ty, txt, ha=ha, va="center",
                color=INK, fontsize=FS - 2)
    for hh, txt in ((h1, f"$h_{{min}}$ = {h1:.2f} mm"),
                    (h2, f"doubled: {h2:.1f} mm")):
        ax.plot([hh, hh], [0, lim], color=REACT, lw=0.9, ls=(0, (2, 2)))
        ax.plot([hh], [lim], "o", color=REACT, ms=5, zorder=5)
        ax.text(hh + 0.12, 0.6, txt, ha="left", va="center",
                color=REACT, fontsize=FS - 2)
    ax.set_xlabel("shelf thickness h (mm)")
    ax.set_ylabel("midspan sag |y| (mm)")
    ax.set_xlim(14, 26)
    ax.set_ylim(0, 6.5)
    _axes_style(ax)
    fig.savefig(OUT / "sol-p5-sag-vs-h.png")
    plt.close(fig)


if __name__ == "__main__":
    sol_p1_vm()
    sol_p2_superposition()
    sol_p3_cut_and_curve()
    sol_p4_curve()
    sol_p5_sag_vs_h()
    hw4_p1_plank()
    hw4_p2_closet_rod()
    hw4_p3_rack_arm()
    hw4_p4_plant_bracket()
    hw4_p5_bookshelf()
    print("wrote figures to", OUT)
