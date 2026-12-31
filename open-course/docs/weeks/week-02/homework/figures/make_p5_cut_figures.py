#!/usr/bin/env python3
"""Two extra figures for the HW1 Problem 5 board walkthrough (canvas-live/pages/hw1-problem-5-on-the-board.md).

Run from this directory:  python3 make_p5_cut_figures.py

sol-p5-sign-convention.png  the positive V and M slice next to the slice the
                            board actually has between A and B (both negative),
                            because "shouldn't V start positive?" came up in
                            the Wednesday, September 9 class.
sol-p5-cut-pieces.png       the board cut at x = 0.6 m with both pieces drawn
                            with the true directions and values, so the
                            two-faces check on the page has a picture. Labels
                            only; the sentences stay on the page.

Same palette and helpers as make_figures.py (imported, its main is guarded).
`force(ax, tip, tail, ...)` draws from tail to tip and puts the label at the
tail. Both figures are solution material: uploaded to Canvas as locked files.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle

from make_figures import DIM, FILL, FS, INK, LOAD, REACT, force

OUT = Path(__file__).resolve().parent


def curl(ax, center, r, clockwise, color, lw=2.0):
    """Curved moment arrow around `center` with radius r, three-quarter turn."""
    t0, t1 = (200, -70) if clockwise else (-20, 250)   # degrees, start to end
    th = np.radians(np.linspace(t0, t1, 40))
    xs, ys = center[0] + r * np.cos(th), center[1] + r * np.sin(th)
    ax.plot(xs[:-1], ys[:-1], color=color, lw=lw, zorder=6, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch((xs[-2], ys[-2]), (xs[-1], ys[-1]), arrowstyle="-|>",
                                 mutation_scale=16, lw=lw, color=color, shrinkA=0, shrinkB=0, zorder=7))


def slice_(ax, cx, cy, w, h, v_positive, m_positive, title, sub):
    ax.add_patch(Rectangle((cx - w / 2, cy - h / 2), w, h, fc=FILL, ec=INK, lw=1.4, zorder=4))
    a = 0.36
    xl, xr = cx - w / 2 - 0.16, cx + w / 2 + 0.16
    # +V: up on the left face, down on the right face. Negative V: the reverse.
    up_left = v_positive
    force(ax, (xl, cy + (a if up_left else -a)), (xl, cy - (a if up_left else -a)), "", color=REACT)
    force(ax, (xr, cy - (a if up_left else -a)), (xr, cy + (a if up_left else -a)), "", color=REACT)
    ax.text(xl - 0.08, cy, "V", color=REACT, ha="right", va="center", fontsize=FS)
    ax.text(xr + 0.08, cy, "V", color=REACT, ha="left", va="center", fontsize=FS)
    # +M: clockwise on the left face, counterclockwise on the right face (sagging).
    curl(ax, (cx - w / 2 + 0.05, cy + h / 2 + 0.42), 0.22, clockwise=m_positive, color=LOAD)
    curl(ax, (cx + w / 2 - 0.05, cy + h / 2 + 0.42), 0.22, clockwise=not m_positive, color=LOAD)
    ax.text(cx - w / 2 + 0.05, cy + h / 2 + 0.42, "M", color=LOAD, ha="center", va="center", fontsize=FS - 1)
    ax.text(cx + w / 2 - 0.05, cy + h / 2 + 0.42, "M", color=LOAD, ha="center", va="center", fontsize=FS - 1)
    ax.text(cx, cy + h / 2 + 0.95, title, color=INK, ha="center", va="bottom", fontsize=FS, fontweight="bold")
    ax.text(cx, cy - h / 2 - 0.55, sub, color=INK, ha="center", va="top", fontsize=FS - 1, linespacing=1.4)


def sol_p5_sign_convention():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.6))
    for ax in (a1, a2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-1.7, 1.9)
    # Labels only, each under five words (check_figure_captions.py): the
    # sentences that explain them are on the page.
    slice_(a1, 0, 0, 1.4, 0.7, v_positive=True, m_positive=True,
           title="Positive V, positive M",
           sub="turns clockwise\nsags")
    slice_(a2, 0, 0, 1.4, 0.7, v_positive=False, m_positive=False,
           title="Between A and B",
           sub="V = −1050 N\nturns counterclockwise\nhogs")
    fig.savefig(OUT / "sol-p5-sign-convention.png")
    plt.close(fig)


def beam(ax, x0, x1, y=0.0, h=0.12):
    ax.add_patch(Rectangle((x0, y - h / 2), x1 - x0, h, fc=FILL, ec=INK, lw=1.2, zorder=4))


def down_at(ax, x, label, color, from_below=False, fs=FS - 1, dx=0.08):
    """Downward force of `label` at x: drawn onto the beam from above, or
    pulling down from below (a tie-down) when from_below."""
    if from_below:
        force(ax, (x, -0.62), (x, -0.06), label, color=color, dx=dx, dy=-0.52, ha="left", va="center", fs=fs)
    else:
        force(ax, (x, 0.06), (x, 0.62), label, color=color, dx=dx, dy=0.0, ha="left", va="center", fs=fs)


def up_at(ax, x, label, color, fs=FS - 1, dx=0.08):
    """Upward force of `label` at x, pushing up from below the beam."""
    force(ax, (x, -0.06), (x, -0.62), label, color=color, dx=dx, dy=0.0, ha="left", va="center", fs=fs)


def up_face(ax, x, label, color, fs=FS - 1):
    """Upward face force drawn above the beam at a cut face."""
    force(ax, (x, 0.62), (x, 0.06), label, color=color, dx=0.08, dy=0.30, ha="left", va="center", fs=fs)


def sol_p5_cut_pieces():
    fig, (at, al, ar) = plt.subplots(3, 1, figsize=(6.8, 8.6),
                                     gridspec_kw={"height_ratios": [1, 1, 1], "hspace": 0.45})
    xc = 0.6
    for ax in (at, al, ar):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-0.45, 3.65)
        ax.set_ylim(-1.0, 0.9)
    names = [(0, "A"), (1.2, "B"), (3.0, "C")]

    # whole board, true directions, cut marked
    beam(at, 0, 3.0)
    down_at(at, 0, "1050 N", REACT, from_below=True)
    up_at(at, 1.2, "1750 N", REACT)
    down_at(at, 3.0, "700 N", LOAD, dx=-0.08)
    at.texts[-1].set_ha("right")
    at.plot([xc, xc], [-0.4, 0.4], color=DIM, lw=1.2, ls="--", zorder=5)
    at.text(xc, 0.46, "x = 0.6 m", color=DIM, ha="center", va="bottom", fontsize=FS - 1)
    for x, name in names:
        at.text(x, -0.95, name, ha="center", va="bottom", color=INK, fontweight="bold", fontsize=FS - 1)
    at.text(-0.4, 0.82, "Whole board", color=INK, ha="left", va="top", fontsize=FS)

    # left piece: A to the cut. Face force 1050 N up, face moment 630 N m clockwise.
    beam(al, 0, xc)
    down_at(al, 0, "1050 N", REACT, from_below=True)
    up_face(al, xc, "1050 N", INK)
    curl(al, (xc + 0.38, -0.42), 0.2, clockwise=True, color=LOAD)
    al.text(xc + 0.66, -0.42, "630 N·m", color=LOAD, ha="left", va="center", fontsize=FS - 1)
    al.text(2.0, 0.30, "V = −1050 N", color=INK, ha="left", va="center", fontsize=FS)
    al.text(2.0, -0.42, "M = −630 N·m", color=INK, ha="left", va="center", fontsize=FS)
    al.text(0, -0.95, "A", ha="center", va="bottom", color=INK, fontweight="bold", fontsize=FS - 1)
    al.text(-0.4, 0.82, "Left piece", color=INK, ha="left", va="top", fontsize=FS)

    # right piece: cut to C. Face force 1050 N down, face moment 630 N m counterclockwise.
    beam(ar, xc, 3.0)
    force(ar, (xc, -0.62), (xc, -0.06), "1050 N", color=INK, dx=-0.08, dy=-0.30, ha="right", va="center", fs=FS - 1)
    curl(ar, (xc - 0.38, 0.42), 0.2, clockwise=False, color=LOAD)
    ar.text(xc - 0.66, 0.42, "630 N·m", color=LOAD, ha="right", va="center", fontsize=FS - 1)
    up_at(ar, 1.2, "1750 N", REACT)
    down_at(ar, 3.0, "700 N", LOAD, dx=-0.08)
    ar.texts[-1].set_ha("right")
    ar.text(1.75, 0.30, "V = −1050 N", color=INK, ha="left", va="center", fontsize=FS)
    ar.text(1.75, -0.42, "M = −630 N·m", color=INK, ha="left", va="center", fontsize=FS)
    for x, name in names[1:]:
        ar.text(x, -0.95, name, ha="center", va="bottom", color=INK, fontweight="bold", fontsize=FS - 1)
    ar.text(-0.4, 0.82, "Right piece", color=INK, ha="left", va="top", fontsize=FS)

    fig.savefig(OUT / "sol-p5-cut-pieces.png")
    plt.close(fig)


if __name__ == "__main__":
    sol_p5_sign_convention()
    sol_p5_cut_pieces()
    print("wrote sol-p5-sign-convention.png and sol-p5-cut-pieces.png to", OUT)
