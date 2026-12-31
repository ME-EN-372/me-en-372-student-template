#!/usr/bin/env python3
"""Generate the figures for Homework 12 (buckling of columns) and its key.

Run from anywhere:  python make_hw12_figures.py
Writes PNG files next to this script, and nowhere else. Regenerate after any
edit to the homework numbers so the figures and the text never disagree; the
column-curve numbers are computed here from the same inputs the key uses.

Problem figures: hw12-p1-pvc-pipe.png to hw12-p4-bench-leg.png.
Key figure: key-p3-column-curve.png.

Style (the HW 1 figure conventions): black ink for geometry, gray for
dimension lines, blue for applied loads, red for results. Every arrow is
text-labeled. No titles baked into the images; the markdown carries them.
Notation is Shigley's: end-condition constant C, length l, radius of
gyration k, slenderness ratio l/k.
"""

from math import pi, sqrt
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension/extension lines
LOAD = "#1d4ed8"     # applied forces (blue)
REACT = "#b91c1c"    # results (red)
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
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>",
                                 mutation_scale=16, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=6))
    if label:
        ax.text(tail[0] + dx, tail[1] + dy, label, color=color, ha=ha, va=va,
                fontsize=fs, zorder=7)


def dim_h(ax, x0, x1, y, text, text_dy=0.07, ext_y=None, fs=FS - 1):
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


def ground_hatch(ax, x0, x1, y, below=True, n=8):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    d = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y + d * s * 0.8], color=INK, lw=0.8,
                zorder=4)


def tube_section(ax, cx, cy, ro, ri, od_text, wall_text, mat_text=None):
    """Annular tube cross-section with the outside diameter dimensioned."""
    ax.add_patch(Circle((cx, cy), ro, fc=FILL, ec=INK, lw=1.4, zorder=3))
    ax.add_patch(Circle((cx, cy), ri, fc="white", ec=INK, lw=1.2, zorder=4))
    dim_h(ax, cx - ro, cx + ro, cy + ro + 0.28, od_text, ext_y=cy + ro + 0.06)
    ax.text(cx, cy - ro - 0.22, wall_text, ha="center", va="top", color=INK,
            fontsize=FS - 1)
    if mat_text:
        ax.text(cx, cy - ro - 0.62, mat_text, ha="center", va="top",
                color=INK, fontsize=FS - 1)


def pin(ax, x, y, label_side="right"):
    ax.add_patch(Circle((x, y), 0.09, fc="white", ec=INK, lw=1.4, zorder=5))
    ax.text(x + 0.22, y, "pin", ha="left", va="center", color=INK,
            fontsize=FS - 1)


# ----------------------------------------------------------------------
# Problem 1: PVC pipe from the L36 demonstration
# ----------------------------------------------------------------------

def hw12_p1_pvc_pipe():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 4.2),
                                   gridspec_kw={"width_ratios": [1.15, 1]})
    ax1.add_patch(Rectangle((-0.06, -1.5), 0.12, 3.0, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    pin(ax1, 0, 1.5)
    pin(ax1, 0, -1.5)
    force(ax1, (0, 1.62), (0, 2.45), "P, read on the luggage scale",
          dx=0.14, dy=0.02, ha="left")
    force(ax1, (0, -1.62), (0, -2.45), "P", dx=0.14, dy=-0.1, ha="left",
          va="top")
    ax1.text(0.22, 0.0, "PVC pipe,\npinned, $C=1$", ha="left",
             va="center", color=INK, fontsize=FS - 1)
    dim_v(ax1, -1.5, 1.5, -0.5, "l = 1.2 m", text_dx=-0.1, ext_x=-0.1,
          ha="right")
    clean(ax1, (-1.9, 2.3), (-2.8, 2.9))

    tube_section(ax2, 0, 0.3, 0.75, 0.59, "OD 26.7 mm (3/4 in, Schedule 40)",
                 "I = 1.55 × 10$^4$ mm$^4$,  A = 215 mm$^2$",
                 "E = 3.0 GPa")
    clean(ax2, (-1.7, 1.7), (-1.6, 1.7))
    fig.savefig(OUT / "hw12-p1-pvc-pipe.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Problem 2: floor-to-ceiling cat-tree pole
# ----------------------------------------------------------------------

def hw12_p2_cat_pole():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 4.4),
                                   gridspec_kw={"width_ratios": [1.2, 1]})
    ground_hatch(ax1, -1.0, 1.0, 2.1, below=False, n=6)
    ground_hatch(ax1, -1.0, 1.0, -2.1, below=True, n=6)
    ax1.text(-1.05, 2.25, "ceiling", ha="right", va="bottom", color=INK,
             fontsize=FS - 1)
    ax1.text(-1.05, -2.25, "floor", ha="right", va="top", color=INK,
             fontsize=FS - 1)
    # pole, top pad, spring foot with bottom pad
    ax1.add_patch(Rectangle((-0.08, -1.62), 0.16, 3.57, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    ax1.add_patch(Rectangle((-0.26, 1.95), 0.52, 0.15, fc="white", ec=INK,
                            lw=1.2, zorder=4))
    ax1.add_patch(Rectangle((-0.26, -2.1), 0.52, 0.15, fc="white", ec=INK,
                            lw=1.2, zorder=4))
    zz_y = np.linspace(-1.95, -1.62, 9)
    zz_x = 0.13 * np.array([0, 1, -1, 1, -1, 1, -1, 1, 0])
    ax1.plot(zz_x, zz_y, color=INK, lw=1.3, zorder=4)
    ax1.text(0.35, 1.78, "rubber pad", ha="left", va="center", color=INK,
             fontsize=FS - 1)
    ax1.text(0.35, -1.85, "spring-loaded foot", ha="left",
             va="center", color=INK, fontsize=FS - 1)
    # compressive end loads on the pole
    force(ax1, (0.5, 0.85), (0.5, 1.4), "P", dx=0.1, dy=-0.2, ha="left",
          va="center")
    force(ax1, (0.5, -1.05), (0.5, -1.5), "P", dx=0.1, dy=0.2, ha="left",
          va="center")
    ax1.text(0.35, 0.08, r"$P \leq 450$ N", ha="left",
             va="center", color=LOAD, fontsize=FS - 1)
    dim_v(ax1, -1.95, 1.95, -0.6, "l = 2.4 m", text_dx=-0.1, ext_x=-0.1,
          ha="right")
    clean(ax1, (-2.0, 2.4), (-2.7, 2.7))

    tube_section(ax2, 0, 0.2, 0.75, 0.66, "OD = 25 mm", "wall t = 1.5 mm",
                 "aluminum 6061-T6")
    clean(ax2, (-1.6, 1.6), (-1.9, 1.7))
    fig.savefig(OUT / "hw12-p2-cat-pole.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Problem 3: basement jack post, load plate 15 mm off center
# ----------------------------------------------------------------------

def hw12_p3_jack_post():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 4.4),
                                   gridspec_kw={"width_ratios": [1.25, 1]})
    ax1.add_patch(Rectangle((-1.1, 2.0), 2.2, 0.4, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    ax1.text(0, 2.52, "sagging basement beam", ha="center", va="bottom",
             color=INK, fontsize=FS - 1)
    ground_hatch(ax1, -1.1, 1.1, -2.1, below=True, n=6)
    ax1.text(1.15, -2.1, "slab", ha="left", va="center", color=INK,
             fontsize=FS - 1)
    ax1.add_patch(Rectangle((-0.14, -2.0), 0.28, 3.9, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    for y in (1.9, -2.1):
        ax1.add_patch(Rectangle((-0.4, y), 0.8, 0.1, fc="white", ec=INK,
                                lw=1.2, zorder=4))
    # post axis and the offset load line (offset drawn larger than scale)
    ax1.plot([0, 0], [-2.0, 1.85], color=DIM, lw=0.8, ls=(0, (6, 3)),
             zorder=4)
    force(ax1, (0.12, 1.25), (0.12, 1.85), "", lw=2.0)
    ax1.text(0.3, 1.45, "beam load P", ha="left",
             va="center", color=LOAD, fontsize=FS - 1)
    # offset dimension e: the load line extended down the post, with
    # outside arrows pointing in at the post axis and at the load line
    ax1.plot([0.12, 0.12], [0.55, 1.25], color=LOAD, lw=0.8,
             ls=(0, (3, 2)), zorder=5)
    y_e = 0.7
    for x_from, x_to in ((-0.45, 0.0), (0.57, 0.12)):
        ax1.annotate("", (x_to, y_e), (x_from, y_e), zorder=6,
                     arrowprops=dict(arrowstyle="-|>", color=DIM, lw=1.0,
                                     mutation_scale=10, shrinkA=0,
                                     shrinkB=0))
    ax1.text(0.62, y_e, "$e$ = 15 mm", ha="left", va="center",
             color=INK, fontsize=FS - 1)
    # the base reaction acts on the same offset line
    force(ax1, (0.12, -2.0), (0.12, -2.6), "", lw=2.0)
    ax1.text(0.3, -2.45, "P", ha="left", va="center", color=LOAD,
             fontsize=FS - 1)
    ax1.text(0.35, 0.3, "not to scale", ha="left",
             va="center", color=DIM, fontsize=FS - 2)
    ax1.text(0.35, -0.9, "jack post,\npinned, $C=1$",
             ha="left", va="center", color=INK, fontsize=FS - 1)
    dim_v(ax1, -2.0, 1.9, -0.8, "l = 2.4 m", text_dx=-0.1, ext_x=-0.17,
          ha="right")
    clean(ax1, (-2.1, 2.6), (-2.8, 2.9))

    tube_section(ax2, 0, 0.2, 0.9, 0.83, "OD = 76 mm", "wall t = 3 mm",
                 "AISI 1018 hot-rolled")
    clean(ax2, (-1.7, 1.7), (-2.0, 1.9))
    fig.savefig(OUT / "hw12-p3-jack-post.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Problem 4: workbench leg design (pinned-pinned solid round column)
# ----------------------------------------------------------------------

def hw12_p4_bench_leg():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.6, 4.0),
                                   gridspec_kw={"width_ratios": [1.1, 1]})
    ax1.add_patch(Rectangle((-0.08, -1.5), 0.16, 3.0, fc=FILL, ec=INK,
                            lw=1.4, zorder=3))
    pin(ax1, 0, 1.5)
    pin(ax1, 0, -1.5)
    force(ax1, (0, 1.62), (0, 2.45), "P = 4.0 kN,  $n_d$ = 3", dx=0.14,
          dy=0.02, ha="left")
    force(ax1, (0, -1.62), (0, -2.45), "P", dx=0.14, dy=-0.1, ha="left",
          va="top")
    dim_v(ax1, -1.5, 1.5, -0.55, "l = 700 mm", text_dx=-0.1, ext_x=-0.11,
          ha="right")
    ax1.text(0.22, 0.0, "replacement leg,\npinned, $C=1$", ha="left",
             va="center", color=INK, fontsize=FS - 1)
    clean(ax1, (-2.1, 2.4), (-2.8, 3.0))

    ax2.add_patch(Circle((0, 0.2), 0.62, fc=FILL, ec=INK, lw=1.4, zorder=3))
    dim_h(ax2, -0.62, 0.62, 1.05, "d = ?", ext_y=0.86)
    ax2.text(0, -0.62, "solid 1018\nhot-rolled rod",
             ha="center", va="top", color=INK, fontsize=FS - 1)
    clean(ax2, (-1.5, 1.5), (-1.6, 1.7))
    fig.savefig(OUT / "hw12-p4-bench-leg.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Key figure: Euler and Johnson column curves (Shigley Sections 4-12 and
# 4-13) with the set's steel members placed on them
# ----------------------------------------------------------------------

def euler(E, s, C=1.0):
    return C * pi ** 2 * E / s ** 2


def johnson(Sy, E, s, C=1.0):
    return Sy - (Sy * s / (2 * pi)) ** 2 / (C * E)


def column_curve(ax, Sy, E, smax, ymax):
    s1 = sqrt(2 * pi ** 2 * E / Sy)
    sj = np.linspace(0, s1, 200)
    se_valid = np.linspace(s1, smax, 300)
    se_invalid = np.linspace(sqrt(pi ** 2 * E / ymax), s1, 200)
    ax.plot(sj, johnson(Sy, E, sj), color=LOAD, lw=2.0, zorder=3)
    ax.plot(se_valid, euler(E, se_valid), color=INK, lw=2.0, zorder=3)
    ax.plot(se_invalid, euler(E, se_invalid), color=INK, lw=1.2,
            ls=(0, (5, 3)), zorder=3)
    ax.axhline(Sy, color=DIM, lw=0.8, ls=(0, (2, 2)), zorder=1)
    ax.axvline(s1, color=DIM, lw=0.8, zorder=1)
    ax.text(3, Sy + 4, f"$S_y$ = {Sy:.0f} MPa", color=DIM, fontsize=FS - 1,
            ha="left", va="bottom")
    ax.text(s1 + 3, 6, f"$(l/k)_1$ = {s1:.1f}", color=DIM,
            fontsize=FS - 1, ha="left", va="bottom")
    ax.set_xlim(0, smax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel("slenderness ratio  l/k")
    ax.set_ylabel("$P_{cr}/A$  (MPa)", rotation=0, ha="left", va="bottom")
    ax.yaxis.set_label_coords(-0.02, 1.02)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.tick_params(colors=INK, labelsize=FS - 1)
    return s1


def point(ax, s, y, text, dx, dy, ha="left", hollow=False):
    ax.plot(s, y, "o", ms=8, mfc="white" if hollow else REACT, mec=REACT,
            mew=1.6, zorder=6)
    ax.annotate(text, (s, y), (s + dx, y + dy), color=INK, fontsize=FS - 1,
                ha=ha, va="center", zorder=7,
                arrowprops=dict(arrowstyle="-", color=DIM, lw=0.8,
                                shrinkA=2, shrinkB=5))


def key_p3_column_curve():
    E, Sy = 207e3, 220.0
    fig, ax = plt.subplots(figsize=(6.8, 4.0))
    column_curve(ax, Sy, E, 260, 300)
    # jack post, Problem 3
    k = sqrt((76 ** 4 - 70 ** 4) / 16 / (76 ** 2 - 70 ** 2))
    s = 2400 / k
    point(ax, s, johnson(Sy, E, s),
          f"jack post (Problem 3), Johnson:\nl/k = {s:.1f}, "
          f"{johnson(Sy, E, s):.1f} MPa", -88, -95)
    point(ax, s, euler(E, s),
          f"Euler misapplied: {euler(E, s):.1f} MPa,\nabove $S_y$",
          45, 28, hollow=True)
    # bench leg, Problem 5
    s5 = 700 / 4.0
    point(ax, s5, euler(E, s5),
          f"bench leg, 16 mm (Problem 4), Euler:\nl/k = {s5:.0f}, "
          f"{euler(E, s5):.1f} MPa", 5, 75)
    ax.text(25, 172, "Johnson", color=LOAD, fontsize=FS - 1,
            ha="left", va="center")
    ax.text(215, 45, "Euler", color=INK, fontsize=FS - 1,
            ha="left", va="bottom")
    fig.savefig(OUT / "key-p3-column-curve.png")
    plt.close(fig)


if __name__ == "__main__":
    hw12_p1_pvc_pipe()
    hw12_p2_cat_pole()
    hw12_p3_jack_post()
    hw12_p4_bench_leg()
    key_p3_column_curve()
    print("wrote figures to", OUT)
