#!/usr/bin/env python3
"""Generate the figures for the Week 2 lecture materials (L3 shear-moment).

Run from this directory:  python3 make_figures.py
Outputs PNG files alongside this script. Regenerate after any edit to the
lecture example numbers so the figures and text never disagree.

Style: textbook schematic - black ink for geometry, gray for dimension
lines, blue for applied loads, red for reactions/results. Every arrow is
text-labeled, so color is never the only carrier of meaning. (Same idiom
as canvas-weekly/Week 2/Homework/figures/make_figures.py.)
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon, Rectangle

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
    ax.text(tail[0] + dx, tail[1] + dy, label, color=color, ha=ha, va=va,
            fontsize=fs, zorder=7)


def dim_h(ax, x0, x1, y, text, text_dy=None, ext_y=None, fs=FS - 1):
    """Horizontal dimension line with extension lines and centered text."""
    if ext_y is not None:
        for x in (x0, x1):
            ax.plot([x, x], [ext_y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    if text_dy is None:
        text_dy = -0.02 * (ax.get_ylim()[1] - ax.get_ylim()[0] or 1)
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def ground_hatch(ax, x0, x1, y, below=True, n=8):
    """Hatched ground/wall line from x0 to x1 at height y."""
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    d = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y + d * s * 0.8], color=INK, lw=0.8,
                zorder=4)


def wall_hatch(ax, x, y0, y1, left=True, n=6):
    """Hatched vertical wall line from y0 to y1 at position x."""
    ax.plot([x, x], [y0, y1], color=INK, lw=1.4, zorder=4)
    s = (y1 - y0) / n
    d = -1 if left else 1
    for i in range(n):
        y = y0 + s * (i + 1)
        ax.plot([x, x + d * s * 0.8], [y, y - s * 0.8], color=INK, lw=0.8,
                zorder=4)


def pin_support(ax, x, y, h):
    """Pin: triangle with apex at (x, y), hatched base."""
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h), (x + h * 0.7, y - h)],
                         closed=True, fc="white", ec=INK, lw=1.4, zorder=4))
    ground_hatch(ax, x - h * 1.1, x + h * 1.1, y - h, n=5)


def roller_support(ax, x, y, h):
    """Roller: triangle + rollers, hatched base."""
    ax.add_patch(Polygon([(x, y), (x - h * 0.6, y - h * 0.75),
                          (x + h * 0.6, y - h * 0.75)],
                         closed=True, fc="white", ec=INK, lw=1.4, zorder=4))
    r = h * 0.12
    for dx in (-h * 0.3, h * 0.3):
        ax.add_patch(Circle((x + dx, y - h * 0.75 - r), r, fc="white",
                            ec=INK, lw=1.2, zorder=4))
    ground_hatch(ax, x - h * 1.0, x + h * 1.0, y - h * 0.75 - 2 * r, n=5)


def moment_arc(ax, cx, cy, r, ccw=True, color=REACT, label=None, dxy=(0, 0),
               fs=FS - 1):
    """Curved moment arrow centered at (cx, cy)."""
    t1, t2 = (-60, 180) if ccw else (0, 240)
    ax.add_patch(Arc((cx, cy), 2 * r, 2 * r, theta1=t1, theta2=t2,
                     color=color, lw=1.8, zorder=6))
    th = np.radians(t2 if ccw else t1)
    tip = (cx + r * np.cos(th), cy + r * np.sin(th))
    d = 1 if ccw else -1
    tangent = (-np.sin(th) * d, np.cos(th) * d)
    tail = (tip[0] - tangent[0] * 0.01, tip[1] - tangent[1] * 0.01)
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>",
                                 mutation_scale=14, lw=1.8, color=color,
                                 zorder=6))
    if label:
        ax.text(cx + dxy[0], cy + dxy[1], label, color=color, ha="center",
                va="center", fontsize=fs, zorder=7)


# ----------------------------------------------------------------------
# Figure 1: positive sign convention for internal V and M
# ----------------------------------------------------------------------

def l3_sign_convention():
    fig, ax = plt.subplots(figsize=(7.6, 3.2))
    clean(ax, (-0.4, 6.8), (-1.75, 1.75))

    # left piece of the cut beam
    ax.add_patch(Rectangle((0, -0.3), 2.6, 0.6, fc=FILL, ec=INK, lw=1.4))
    # right piece of the cut beam
    ax.add_patch(Rectangle((3.7, -0.3), 2.6, 0.6, fc=FILL, ec=INK, lw=1.4))

    # positive V: down on the right face of the left piece,
    # up on the left face of the right piece
    ax.add_patch(FancyArrowPatch((2.9, -0.35), (2.9, -1.2),
                                 arrowstyle="-|>", mutation_scale=16, lw=2.2,
                                 color=REACT, shrinkA=0, shrinkB=0, zorder=6))
    ax.text(3.04, -0.78, "+V", color=REACT, ha="left", va="center",
            fontsize=FS, zorder=7)
    ax.add_patch(FancyArrowPatch((3.4, 0.35), (3.4, 1.2),
                                 arrowstyle="-|>", mutation_scale=16, lw=2.2,
                                 color=REACT, shrinkA=0, shrinkB=0, zorder=6))
    ax.text(3.26, 0.78, "+V", color=REACT, ha="right", va="center",
            fontsize=FS, zorder=7)

    # positive M: sagging - CCW on the right face of the left piece,
    # CW on the left face of the right piece; arcs sit inside each piece,
    # clear of the V arrows
    moment_arc(ax, 1.7, 0.0, 0.52, ccw=True, label="+M", dxy=(-0.95, 0.0))
    moment_arc(ax, 4.6, 0.0, 0.52, ccw=False, label="+M", dxy=(0.95, 0.0))

    ax.text(0.15, 0.5, "left piece", ha="left", color=DIM, fontsize=FS - 1)
    ax.text(6.15, 0.5, "right piece", ha="right", color=DIM,
            fontsize=FS - 1)
    # the sags/rotates summary is caption text - it lives on the slide
    # below the image, not inside it
    fig.savefig(OUT / "l3-sign-convention.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Figure 2: cold open - wall-mounted shelf bracket (cantilever) V/M
# ----------------------------------------------------------------------

def l3_shelf_bracket_vm():
    fig, (axg, axv, axm) = plt.subplots(
        3, 1, figsize=(6.4, 6.2), sharex=True,
        gridspec_kw={"height_ratios": [1.1, 0.85, 0.85], "hspace": 0.14})

    L = 0.25  # m
    P = 200.0  # N

    # geometry: wall at x=0, bracket arm to x=L, load at tip
    axg.set_xlim(-0.055, 0.31)
    axg.set_ylim(-0.09, 0.075)
    axg.set_aspect("equal")
    axg.axis("off")
    wall_hatch(axg, 0.0, -0.075, 0.075, left=True)
    axg.add_patch(Rectangle((0, -0.011), L, 0.022, fc=FILL, ec=INK, lw=1.4))
    force(axg, (L, -0.075), (L, -0.013), "P = 200 N", color=LOAD, dx=0.008,
          dy=-0.026, ha="left", fs=FS - 1)
    dim_h(axg, 0, L, 0.042, "L = 250 mm", text_dy=0.008, ext_y=0.014)
    axg.text(-0.008, -0.088, "wall (fixed)", ha="left", va="top", color=DIM,
             fontsize=FS - 2)
    axg.set_title("Shelf bracket = cantilever with a tip load", fontsize=FS,
                  loc="left", color=INK)

    # shear diagram: V = +P everywhere (taking x from the wall)
    axv.plot([0, L], [P, P], color=INK, lw=2.0)
    axv.plot([0, 0], [0, P], color=INK, lw=2.0)
    axv.plot([L, L], [P, 0], color=INK, lw=2.0)
    axv.fill_between([0, L], [P, P], color=LOAD, alpha=0.12, lw=0)
    axv.axhline(0, color=DIM, lw=0.9)
    axv.text(L / 2, P * 0.55, "V = +200 N (constant)", ha="center",
             color=INK, fontsize=FS - 1)
    axv.set_ylabel("V (N)")
    axv.set_ylim(-60, 290)
    axv.set_yticks([0, 200])

    # moment diagram: M(x) = -P (L - x), extreme at the wall
    xs = np.linspace(0, L, 50)
    m = -P * (L - xs)
    axm.plot(xs, m, color=INK, lw=2.0)
    axm.fill_between(xs, m, color=LOAD, alpha=0.12, lw=0)
    axm.axhline(0, color=DIM, lw=0.9)
    axm.plot([0], [-P * L], "o", color=REACT, ms=5)
    axm.text(0.006, -P * L + 3, "M = −50 N·m at the wall\n(largest "
             "magnitude - that's where brackets crack)", ha="left",
             va="bottom", color=REACT, fontsize=FS - 1)
    axm.set_ylabel("M (N·m)")
    axm.set_xlabel("x from wall (m)")
    axm.set_ylim(-64, 14)
    axm.set_yticks([-50, 0])
    axm.set_xticks([0, L])

    for ax in (axv, axm):
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=FS - 2)
    fig.align_ylabels((axv, axm))
    fig.savefig(OUT / "l3-shelf-bracket-vm.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Figure 3: main board example - overhanging beam with UDL + tip load
# ----------------------------------------------------------------------

def l3_board_example_vm():
    fig, (axl, axv, axm) = plt.subplots(
        3, 1, figsize=(6.8, 7.0), sharex=True,
        gridspec_kw={"height_ratios": [1.0, 0.9, 0.9], "hspace": 0.14})

    # geometry: pin at A (x=0), roller at B (x=4), free tip C (x=6)
    # UDL w = 2 kN/m over AB; point load 4 kN down at C
    axl.set_xlim(-0.7, 6.9)
    axl.set_ylim(-1.9, 2.3)
    axl.set_aspect("equal")
    axl.axis("off")
    axl.add_patch(Rectangle((0, -0.11), 6.0, 0.22, fc=FILL, ec=INK, lw=1.4))
    pin_support(axl, 0.0, -0.11, 0.42)
    roller_support(axl, 4.0, -0.11, 0.42)
    # UDL arrows
    for x in np.linspace(0.0, 4.0, 9):
        axl.add_patch(FancyArrowPatch((x, 0.95), (x, 0.17),
                                      arrowstyle="-|>", mutation_scale=10,
                                      lw=1.3, color=LOAD, shrinkA=0,
                                      shrinkB=0, zorder=6))
    axl.plot([0, 4], [0.95, 0.95], color=LOAD, lw=1.4, zorder=6)
    axl.text(2.0, 1.1, "w = 2 kN/m", color=LOAD, ha="center", va="bottom",
             fontsize=FS - 1)
    force(axl, (6.0, 0.15), (6.0, 1.25), "4 kN", color=LOAD, dx=0.1,
          dy=-0.15, ha="left", fs=FS - 1)
    # reactions (shown solved - reveal after the board work)
    force(axl, (0.0, -0.6), (0.0, -1.5), "$R_A$ = 2 kN", color=REACT,
          dx=0.14, dy=0.0, ha="left", fs=FS - 1)
    force(axl, (4.0, -0.75), (4.0, -1.65), "$R_B$ = 10 kN", color=REACT,
          dx=0.14, dy=0.0, ha="left", fs=FS - 1)
    for x, name in [(0, "A"), (4, "B"), (6, "C")]:
        axl.text(x, 1.65 if x < 5 else 1.65, name, ha="center", va="bottom",
                 color=INK, fontweight="bold", fontsize=FS - 1)
    dim_h(axl, 0, 4, -1.75, "4 m", text_dy=-0.1)
    dim_h(axl, 4, 6, -1.75, "2 m", text_dy=-0.1)
    axl.set_title("Board example: overhanging beam, UDL + tip load "
                  "(reactions shown solved)", fontsize=FS, loc="left",
                  color=INK)

    # shear: V(x) = 2 - 2x on [0,4]; jump +10 at B; V = +4 on [4,6]
    axv.plot([0, 4], [2, -6], color=INK, lw=2.0)
    axv.plot([4, 4], [-6, 4], color=INK, lw=2.0)
    axv.plot([4, 6], [4, 4], color=INK, lw=2.0)
    axv.plot([0, 0], [0, 2], color=INK, lw=2.0)
    axv.plot([6, 6], [4, 0], color=INK, lw=2.0)
    axv.fill_between([0, 4], [2, -6], color=LOAD, alpha=0.12, lw=0)
    axv.fill_between([4, 6], [4, 4], color=LOAD, alpha=0.12, lw=0)
    axv.axhline(0, color=DIM, lw=0.9)
    axv.plot([1], [0], "o", color=REACT, ms=5)
    axv.text(1.06, 0.5, "V = 0 at x = 1 m", color=REACT, ha="left",
             fontsize=FS - 2)
    axv.text(0.8, -3.2, "slope = −w", color=INK, ha="left", fontsize=FS - 2)
    axv.text(4.12, 1.6, "jump = +$R_B$", color=INK, ha="left",
             fontsize=FS - 2)
    axv.set_ylabel("V (kN)")
    axv.set_ylim(-7.6, 6.0)
    axv.set_yticks([-6, 0, 2, 4])

    # moment: M(x) = 2x - x^2 on [0,4]; M(x) = -8 + 4(x-4) on [4,6]
    xs = np.linspace(0, 4, 60)
    axm.plot(xs, 2 * xs - xs ** 2, color=INK, lw=2.0)
    axm.plot([4, 6], [-8, 0], color=INK, lw=2.0)
    axm.fill_between(xs, 2 * xs - xs ** 2, color=LOAD, alpha=0.12, lw=0)
    axm.fill_between([4, 6], [-8, 0], color=LOAD, alpha=0.12, lw=0)
    axm.axhline(0, color=DIM, lw=0.9)
    axm.plot([1], [1], "o", color=REACT, ms=5)
    axm.text(1.05, 1.4, "local max M = +1 kN·m\n(where V = 0)", color=REACT,
             ha="left", va="bottom", fontsize=FS - 2)
    axm.plot([4], [-8], "o", color=REACT, ms=5)
    axm.text(3.9, -9.0, "extreme M = −8 kN·m at B", color=REACT, ha="center",
             va="top", fontsize=FS - 1)
    axm.set_ylabel("M (kN·m)")
    axm.set_xlabel("x (m)")
    axm.set_ylim(-11.5, 4.2)
    axm.set_yticks([-8, 0, 1])
    axm.set_xticks([0, 1, 4, 6])

    for ax in (axv, axm):
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=FS - 2)
    fig.align_ylabels((axv, axm))
    fig.savefig(OUT / "l3-board-example-vm.png")
    plt.close(fig)


if __name__ == "__main__":
    l3_sign_convention()
    l3_shelf_bracket_vm()
    l3_board_example_vm()
    print("wrote figures to", OUT)
