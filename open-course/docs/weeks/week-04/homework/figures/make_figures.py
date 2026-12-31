#!/usr/bin/env python3
"""Generate the dimensioned figures for Homework 3 and its solution guide.

Run from this directory:  python3 make_figures.py
Writes the solution-guide figures (sol-p1-centroid, sol-p2-post-fbd,
sol-p3-element-mohr, sol-p4-element-mohr, sol-p5-fbd, sol-p5-elements)
alongside this script; --statement also redraws the Problem 1 T-section.
The Problem 3 to 5 statement figures are CAD renders from
make_figures_cad.py and are never drawn here. hw3_p1_plank, hw3_p4_strap and
hw3_p5_bracket draw retired figures and are not called. Regenerate after any
edit to the homework numbers so the figures and text never disagree.

Style (per the HW 1 figure conventions): black ink for geometry, gray for
dimension lines, blue for applied loads, red for reactions/results. Every
arrow is text-labeled, no text touches drawn lines, no floating parts.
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


def dim_v(ax, y0, y1, x, text, text_dx=0.10, fs=FS - 1, ext_x=None,
          ha="left"):
    if ext_x is not None:
        for y in (y0, y1):
            ax.plot([ext_x, x], [y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(x + (text_dx if ha == "left" else -text_dx), (y0 + y1) / 2,
            text, color=INK, ha=ha, va="center", fontsize=fs, zorder=3)


def ground_hatch(ax, x0, x1, y, below=True, n=8):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4, zorder=4)
    s = (x1 - x0) / n
    d = -1 if below else 1
    for i in range(n):
        x = x0 + s * (i + 1)
        ax.plot([x, x - s * 0.8], [y, y + d * s * 0.8], color=INK, lw=0.8,
                zorder=4)


def wall_hatch(ax, x, y0, y1, left=True, n=7):
    ax.plot([x, x], [y0, y1], color=INK, lw=1.4, zorder=4)
    s = (y1 - y0) / n
    d = -1 if left else 1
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


def t_section(ax, scale=0.03, ec=INK):
    """Draw the T cross-section (mm coordinates * scale), origin at the
    bottom-center of the web. Returns the scale for annotation reuse."""
    s = scale
    ax.add_patch(Rectangle((-5 * s, 0), 10 * s, 40 * s, fc=FILL, ec=ec,
                           lw=1.4, zorder=3))
    ax.add_patch(Rectangle((-30 * s, 40 * s), 60 * s, 10 * s, fc=FILL,
                           ec=ec, lw=1.4, zorder=3))
    return s


# ----------------------------------------------------------------------
# Homework figures
# ----------------------------------------------------------------------

def hw3_p1_plank():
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
    ax2.text(0, -0.32, "laid flat (b)", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    ax2.add_patch(Rectangle((-19 * s, -0.62 - 140 * s), 38 * s, 140 * s,
                            fc=FILL, ec=INK, lw=1.4))
    dim_v(ax2, -0.62 - 140 * s, -0.62, 40 * s, "140 mm", ext_x=25 * s)
    ax2.text(0, -0.70 - 140 * s, "on edge (c)", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-0.75, 1.15), (-1.85, 0.55))
    fig.savefig(OUT / "hw3-p1-plank.png")
    plt.close(fig)


def hw3_p2_tsection():
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    s = t_section(ax)
    dim_h(ax, -30 * s, 30 * s, 62 * s, "60 mm", text_dy=0.05, ext_y=52 * s)
    dim_v(ax, 40 * s, 50 * s, 42 * s, "10 mm", ext_x=32 * s)
    dim_v(ax, 0, 40 * s, -42 * s, "40 mm", ext_x=-8 * s, ha="right")
    dim_h(ax, -5 * s, 5 * s, -14 * s, "10 mm", text_dy=-0.05, ext_y=-4 * s)
    ax.text(0, -0.68, "M = 250 N·m, sagging", ha="center", va="top",
            color=INK, fontsize=FS - 1)
    clean(ax, (-2.1, 1.9), (-1.35, 2.15))
    fig.savefig(OUT / "hw3-p2-tsection.png")
    plt.close(fig)


def hw3_p4_strap():
    fig, ax = plt.subplots(figsize=(7.0, 2.8))
    # strap in plan view: width 50 mm vertical, length horizontal
    s = 0.012
    hw = 25 * s          # half-width of the strap (0.3)
    L = 2.2
    ax.add_patch(Rectangle((-L / 2, -hw), L, 2 * hw, fc=FILL, ec=INK,
                           lw=1.4, zorder=3))
    ax.add_patch(Circle((0, 0), 6 * s, fc="white", ec=INK, lw=1.4,
                        zorder=4))
    force(ax, (-L / 2 - 0.72, 0), (-L / 2 - 0.06, 0), "", color=LOAD)
    ax.text(-L / 2 - 0.40, 0.12, "P = 15 kN", color=LOAD, ha="center",
            va="bottom", fontsize=FS - 1)
    force(ax, (L / 2 + 0.72, 0), (L / 2 + 0.06, 0), "", color=LOAD)
    ax.text(L / 2 + 0.40, 0.12, "P = 15 kN", color=LOAD, ha="center",
            va="bottom", fontsize=FS - 1)
    # width dimension far right, extension lines pass above/below the arrow
    xd = L / 2 + 1.02
    for y in (-hw, hw):
        ax.plot([L / 2 + 0.03, xd + 0.10], [y, y], color=DIM, lw=0.8,
                zorder=2)
    ax.add_patch(FancyArrowPatch((xd, -hw), (xd, hw), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(xd + 0.16, 0, "w = 50 mm", color=INK, ha="left", va="center",
            fontsize=FS - 1)
    # hole diameter: leader from the hole edge to a label in open space
    ax.plot([6 * s * np.cos(np.radians(45)), 0.42],
            [6 * s * np.sin(np.radians(45)), 0.55], color=DIM, lw=0.8,
            zorder=3)
    ax.text(0.45, 0.55, "hole d = 12 mm", color=INK,
            ha="left", va="center", fontsize=FS - 1)
    ax.text(0, -0.52, "strap thickness t = 5 mm (into the page)",
            ha="center", va="top", color=INK, fontsize=FS - 1)
    clean(ax, (-2.55, 3.2), (-0.95, 0.98))
    fig.savefig(OUT / "hw3-p4-strap.png")
    plt.close(fig)


def hw3_p5_bracket():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.0),
                                   gridspec_kw={"width_ratios": [1.9, 1]})
    wall_hatch(ax1, 0, -0.55, 0.55, left=True, n=6)
    ax1.add_patch(Rectangle((0, -0.10), 1.5, 0.20, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    ax1.text(-0.12, 0.72, "wall\n(fixed)", ha="right", va="center",
             color=INK, fontsize=FS - 1)
    ax1.text(0.75, 0.24, "awning bracket bar", ha="center", va="bottom",
             color=INK, fontsize=FS - 1)
    force(ax1, (1.5, -0.90), (1.5, -0.14), "", color=LOAD)
    ax1.text(1.62, -0.55, "F = 900 N\n(snow load)", color=LOAD, ha="left",
             va="center", fontsize=FS - 1)
    dim_h(ax1, 0, 1.5, 0.62, "L = 300 mm", text_dy=0.06, ext_y=0.14)
    clean(ax1, (-0.85, 2.85), (-1.25, 1.05))

    s = 0.012
    ax2.add_patch(Rectangle((-12.5 * s, -25 * s), 25 * s, 50 * s, fc=FILL,
                            ec=INK, lw=1.4))
    dim_h(ax2, -12.5 * s, 12.5 * s, 34 * s, "b = 25 mm", text_dy=0.05,
          ext_y=27 * s)
    dim_v(ax2, -25 * s, 25 * s, 24 * s, "h = 50 mm", ext_x=14.5 * s)
    ax2.text(0, -0.44, "cross-section\n(h vertical)", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-0.8, 1.6), (-1.15, 0.85))
    fig.savefig(OUT / "hw3-p5-bracket.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Solution-guide figures
#
# No sentence is drawn into the pixels: a label is a value or a name, and the
# explanation lives in the guide under the image. Mohr's circle follows the
# course convention (Shigley section 3-6, the Week 4 decks): a shear stress
# that turns the element clockwise plots ABOVE the sigma axis, and the two
# in-plane principal stresses are sigma_A >= sigma_B until the free-surface
# zero is ranked in.
# ----------------------------------------------------------------------

def sol_p1_centroid():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.0, 3.6),
                                   gridspec_kw={"width_ratios": [1.15, 1]})
    s = t_section(ax1)
    # neutral axis at y = 35 mm
    ax1.plot([-46 * s, 46 * s], [35 * s, 35 * s], color=REACT, lw=1.2,
             ls=(0, (6, 3)), zorder=5)
    ax1.text(-7 * s - 0.04, 35 * s - 0.10, "neutral axis", color=REACT,
             ha="right", va="top", fontsize=FS - 1)
    dim_v(ax1, 0, 35 * s, 58 * s, "ȳ = 35 mm", ext_x=36 * s)
    dim_v(ax1, 35 * s, 50 * s, -50 * s, "15 mm", ext_x=-32 * s, ha="right")
    ax1.text(0, -0.30, "I = 208,333 mm⁴ = 2.08 × 10⁻⁷ m⁴", ha="center",
             va="top", color=INK, fontsize=FS - 1)
    clean(ax1, (-2.6, 2.6), (-1.05, 1.95))

    # bending-stress distribution (sagging: bottom tension, top compression)
    ybot, yna, ytop = 0.0, 35 * s, 50 * s
    sc = 0.016  # MPa -> axis units
    ax2.plot([0, 0], [ybot, ytop], color=DIM, lw=1.0)
    ax2.plot([42 * sc, 0, -18 * sc], [ybot, yna, ytop], color=INK, lw=1.8)
    for y, val in [(ybot, 42), (0.5 * yna, 21)]:
        ax2.add_patch(FancyArrowPatch((0, y), (val * sc, y),
                                      arrowstyle="-|>", mutation_scale=9,
                                      lw=1.2, color=REACT, shrinkA=0,
                                      shrinkB=0, zorder=5))
    ax2.add_patch(FancyArrowPatch((0, ytop), (-18 * sc, ytop),
                                  arrowstyle="-|>", mutation_scale=9,
                                  lw=1.2, color=REACT, shrinkA=0, shrinkB=0,
                                  zorder=5))
    ax2.plot([-0.35, 0.78], [yna, yna], color=REACT, lw=1.0,
             ls=(0, (6, 3)))
    ax2.text(0.84, yna, "σ = 0", color=REACT, ha="left", va="center",
             fontsize=FS - 1)
    ax2.text(42 * sc + 0.06, ybot - 0.02, "+42.0 MPa\n(tension, web bottom)",
             color=REACT, ha="left", va="center", fontsize=FS - 1)
    ax2.text(-18 * sc - 0.06, ytop + 0.13, "−18.0 MPa (compression,\nflange top)",
             color=REACT, ha="left", va="bottom", fontsize=FS - 1)
    ax2.text(0.35, -0.30, "M = 250 N·m, sagging", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-1.05, 2.4), (-1.05, 1.95))
    fig.savefig(OUT / "sol-p1-centroid.png")
    plt.close(fig)


def moment_arc(ax, cx, cy, r, ccw=True, color=REACT, t1=200, t2=340, lw=1.8):
    """Curved moment arrow around (cx, cy); ccw sets the arrowhead sense."""
    ax.add_patch(Arc((cx, cy), 2 * r, 2 * r, angle=0, theta1=t1, theta2=t2,
                     color=color, lw=lw, zorder=6))
    a, b = (t2, t2 - 12) if ccw else (t1, t1 + 12)
    tip = (cx + r * np.cos(np.radians(a)), cy + r * np.sin(np.radians(a)))
    tail = (cx + r * np.cos(np.radians(b)), cy + r * np.sin(np.radians(b)))
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", mutation_scale=13,
                                 lw=lw, color=color, zorder=6))


def sol_p2_post_fbd():
    """Free body of the post above the base cut, with the internal loads the
    base exerts on it and the two extreme-fiber stresses."""
    fig, ax = plt.subplots(figsize=(6.4, 5.2))
    w = 0.16            # drawn half-width of the post
    H = 3.0             # 3.0 m to the wind resultant
    ax.add_patch(Rectangle((-w, 0), 2 * w, H + 0.35, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    ax.add_patch(Rectangle((-0.75, H - 0.15), 1.5, 0.75, fc="white", ec=INK,
                           lw=1.4, zorder=4))
    ax.text(0, H + 0.22, "sign", ha="center", va="center", color=INK,
            fontsize=FS - 1, zorder=5)
    # the cut at the base
    ax.plot([-w - 0.12, w + 0.12], [0, 0], color=INK, lw=1.2, ls=(0, (4, 2)),
            zorder=5)
    # applied loads (blue)
    force(ax, (-0.75, H + 0.1), (-1.75, H + 0.1), "F = 200 N (wind)",
          dx=0.0, dy=0.10, ha="center", va="bottom")
    force(ax, (0, H + 0.62), (0, H + 1.32), "W = 350 N",
          dx=0.10, dy=-0.25, ha="left", va="center")
    # internal loads at the cut, acting on this free body (red)
    force(ax, (0, -0.02), (0, -1.0), "N = 350 N", color=REACT,
          dx=0.10, dy=0.0, ha="left", va="center")
    force(ax, (w + 0.02, -0.25), (w + 1.0, -0.25), "V = 200 N", color=REACT,
          dx=0.08, dy=0.0, ha="left", va="center")
    moment_arc(ax, 0, 0, 0.55, ccw=True, t1=125, t2=245)
    ax.text(-0.62, -0.55, "M = 600 N·m", color=REACT, ha="right", va="top",
            fontsize=FS - 1)
    dim_v(ax, 0, H + 0.1, 2.05, "3.0 m", ext_x=w + 0.05)
    ax.text(-w - 0.08, 1.0, "windward\n+95.2 MPa", color=REACT, ha="right",
            va="bottom", fontsize=FS - 1)
    ax.text(w + 0.08, 1.0, "leeward\n−95.8 MPa", color=REACT, ha="left",
            va="bottom", fontsize=FS - 1)
    clean(ax, (-2.3, 2.8), (-1.35, H + 1.5))
    fig.savefig(OUT / "sol-p2-post-fbd.png")
    plt.close(fig)


def axis_pair(ax, x, y, s=0.45, xname="x", yname="y", fs=FS - 2):
    """Small x-y axis pair in open space, away from the element."""
    for dx, dy, name, off in ((s, 0, xname, (0.06, -0.02)),
                              (0, s, yname, (-0.02, 0.06))):
        ax.add_patch(FancyArrowPatch((x, y), (x + dx, y + dy), arrowstyle="-|>",
                                     mutation_scale=10, lw=1.0, color=DIM,
                                     zorder=5))
        ax.text(x + dx + off[0], y + dy + off[1], name, color=DIM, fontsize=fs,
                ha="left" if dx else "center", va="center" if dx else "bottom")


def plane_element(ax, cx, cy, s, sx_label=None, sx_out=True, t_label=None,
                  x_face_cw=True, color=INK, fs=FS - 1):
    """Square plane-stress element of side s centered at (cx, cy).
    x_face_cw: the shear on the +x face turns the element clockwise, which is
    the +x face arrow pointing -y; the other three faces follow from moment
    equilibrium."""
    h = s / 2
    ax.add_patch(Rectangle((cx - h, cy - h), s, s, fc=FILL, ec=INK, lw=1.4,
                           zorder=4))

    def arr(tail, tip):
        ax.add_patch(FancyArrowPatch((cx + tail[0], cy + tail[1]),
                                     (cx + tip[0], cy + tip[1]),
                                     arrowstyle="-|>", mutation_scale=13,
                                     lw=1.8, color=color, shrinkA=0,
                                     shrinkB=0, zorder=6))

    a0, a1 = 0.18 * s, 0.75 * s
    if sx_label is not None:
        if sx_out:
            arr((h + a0, 0), (h + a1, 0))
            arr((-h - a0, 0), (-h - a1, 0))
        else:
            arr((h + a1, 0), (h + a0, 0))
            arr((-h - a1, 0), (-h - a0, 0))
        ax.text(cx + h + a1 + 0.08 * s, cy, sx_label, color=color, ha="left",
                va="center", fontsize=fs)
    if t_label is not None:
        g, e = h * 1.25, h * 0.75
        sgn = 1 if x_face_cw else -1
        arr((g, sgn * e), (g, -sgn * e))        # +x face
        arr((-g, -sgn * e), (-g, sgn * e))      # -x face
        arr((sgn * e, g), (-sgn * e, g))        # +y face
        arr((-sgn * e, -g), (sgn * e, -g))      # -y face
        ax.text(cx + g + 0.1 * s, cy - h - 0.05 * s, t_label, color=color,
                ha="left", va="top", fontsize=fs)


def mohr_free_surface(ax, sx, tau, x_face_cw, unit="MPa"):
    """Mohr's circle for sigma_x, sigma_y = 0, |tau_xy| = tau, clockwise shear
    plotted up, with the two dashed circles the free-surface zero adds. The
    in-plane principal stresses are labeled sigma_A and sigma_B."""
    C = sx / 2
    R = float(np.hypot(C, tau))
    tx = tau if x_face_cw else -tau         # plotted ordinate of the x face
    th = np.linspace(0, 2 * np.pi, 300)
    sA, sB = C + R, C - R
    # the two circles through the free-surface zero (dashed, gray)
    for c0, r0 in ((sA / 2, sA / 2), (sB / 2, abs(sB) / 2)):
        ax.plot(c0 + r0 * np.cos(th), r0 * np.sin(th), color=DIM, lw=1.0,
                ls=(0, (4, 3)))
    ax.plot(C + R * np.cos(th), R * np.sin(th), color=INK, lw=1.6)
    ax.axhline(0, color=DIM, lw=0.9)
    ax.axvline(0, color=DIM, lw=0.9)
    ax.plot([sx, 0], [tx, -tx], color=DIM, lw=1.0)
    ax.plot([sx], [tx], "o", color=INK, ms=5)
    ax.plot([0], [-tx], "o", color=INK, ms=5)
    ax.plot([C], [0], "o", color=INK, ms=4)
    for v in (sA, sB):
        ax.plot([v], [0], "o", color=REACT, ms=5)
    ax.plot([C], [R], "o", color=REACT, ms=5)
    x_sense = "cw" if x_face_cw else "ccw"
    y_sense = "ccw" if x_face_cw else "cw"
    f = FS - 1
    ax.text(sx + 0.06 * R, tx + (0.22 if tx > 0 else -0.22) * R,
            f"x face ({sx:.1f}, {tau:.1f} {x_sense})", ha="left", va="center",
            fontsize=f, color=INK)
    ax.text(-0.06 * R, -tx + (0.22 if -tx > 0 else -0.22) * R,
            f"y face (0, {tau:.1f} {y_sense})", ha="right", va="center",
            fontsize=f, color=INK)
    ax.text(sA + 0.24 * R, -0.12 * R, f"$σ_A$ = {sA:.1f}", ha="left",
            va="top", fontsize=f, color=REACT)
    ax.text(sB - 0.06 * R, -0.16 * R, f"$σ_B$ = {sB:.1f}".replace("-", "−"),
            ha="right", va="top", fontsize=f, color=REACT)
    ax.text(C + 0.08 * R, R + 0.08 * R, f"R = {R:.1f}", ha="left",
            va="bottom", fontsize=f, color=REACT)
    ax.text(C, -1.25 * R, f"C = {C:.1f} {unit}", ha="center", va="top",
            fontsize=f, color=INK)
    # 2 phi_p, from the x-face radius to sigma_A
    ang = float(np.degrees(np.arctan2(tx, sx - C)))
    ra = 1.15 * R
    t1, t2 = (0, ang) if ang > 0 else (ang, 0)
    ax.add_patch(Arc((C, 0), 2 * ra, 2 * ra, angle=0, theta1=t1, theta2=t2,
                     color=REACT, lw=1.5))
    tip = np.radians(0)
    tail = np.radians(4 if ang > 0 else -4)
    ax.add_patch(FancyArrowPatch(
        (C + ra * np.cos(tail), ra * np.sin(tail)),
        (C + ra * np.cos(tip), ra * np.sin(tip)),
        arrowstyle="-|>", mutation_scale=12, lw=1.5, color=REACT, zorder=6))
    sense = "cw" if ang > 0 else "ccw"
    ax.text(C + ra * np.cos(np.radians(ang / 2)) + 0.08 * R,
            ra * np.sin(np.radians(ang / 2)),
            f"$2φ_p$ = {abs(ang):.1f}° {sense}", ha="left", va="center",
            fontsize=f, color=REACT)
    ax.text(C + 2.25 * R, 0.06 * R, f"σ ({unit})", ha="right", va="bottom",
            color=INK, fontsize=f)
    ax.text(-0.06 * R, 1.5 * R, f"τ ({unit}), cw up", ha="right", va="top",
            color=INK, fontsize=f)
    ax.set_xlim(sB - 0.9 * R, C + 2.3 * R)
    ax.set_ylim(-1.55 * R, 1.55 * R)
    ax.set_aspect("equal")
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])


def element_and_circle(fname, sx, tau, x_label, x_face_cw=False):
    fig = plt.figure(figsize=(10.0, 4.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.9])
    ax1 = fig.add_subplot(gs[0])
    axm = fig.add_subplot(gs[1])
    plane_element(ax1, 0, 0, 1.0, sx_label=f"$σ_x$ = {sx:.1f} MPa",
                  t_label=f"$τ_{{xy}}$ = {tau:.1f} MPa", x_face_cw=x_face_cw)
    ax1.text(0.0, 1.05, "$σ_y$ = 0", ha="center", va="bottom", color=INK,
             fontsize=FS - 1)
    axis_pair(ax1, -1.5, -1.45, xname=x_label)
    clean(ax1, (-1.8, 2.7), (-1.9, 1.6))
    mohr_free_surface(axm, sx, tau, x_face_cw)
    fig.savefig(OUT / fname)
    plt.close(fig)


def sol_p3_element_mohr():
    # spindle top fiber: sigma_x = 32M/(pi d^3), tau = 16T/(pi d^3)
    d = 20.0
    sx = 32 * 70.2e3 / (np.pi * d ** 3)
    tau = 16 * 102e3 / (np.pi * d ** 3)
    element_and_circle("sol-p3-element-mohr.png", sx, tau, "x, spindle axis")


def sol_p4_element_mohr():
    # breaker bar point H: M = 50 N m, T = 62.5 N m, d = 16 mm
    d = 16.0
    sx = 32 * 50e3 / (np.pi * d ** 3)
    tau = 16 * 62.5e3 / (np.pi * d ** 3)
    element_and_circle("sol-p4-element-mohr.png", sx, tau, "x, shank axis")


def sol_p5_fbd():
    """The bar cut free at the wall: the wall's shear and moment on it."""
    fig, ax = plt.subplots(figsize=(7.0, 2.8))
    L, t = 3.0, 0.5                        # drawn length and depth
    ax.add_patch(Rectangle((0, -t / 2), L, t, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    ax.plot([0, 0], [-t / 2 - 0.15, t / 2 + 0.15], color=INK, lw=1.2,
            ls=(0, (4, 2)), zorder=5)
    force(ax, (L, t / 2 + 0.02), (L, t / 2 + 0.85), "F = 900 N",
          dx=0.10, dy=-0.35, ha="left", va="center")
    force(ax, (0.0, -t / 2 - 0.02), (0.0, -t / 2 - 0.70), "V = 900 N",
          color=REACT, dx=0.12, dy=0.05, ha="left", va="center")
    moment_arc(ax, 0, 0, 0.55, ccw=True, t1=100, t2=260)
    ax.text(-0.62, 0.45, "M = 270 N·m", color=REACT, ha="right", va="bottom",
            fontsize=FS - 1)
    # length dimension below; the V arrow stands in for the left extension
    yd = -1.3
    ax.plot([0, 0], [-t / 2 - 0.80, yd - 0.05], color=DIM, lw=0.8, zorder=2)
    ax.plot([L, L], [-t / 2 - 0.05, yd - 0.05], color=DIM, lw=0.8, zorder=2)
    dim_h(ax, 0, L, yd, "L = 300 mm", text_dy=-0.06)
    clean(ax, (-1.9, L + 1.3), (-1.75, 1.35))
    fig.savefig(OUT / "sol-p5-fbd.png")
    plt.close(fig)


def stress_element(ax, x0, y0, half, kind, label):
    """A differential element: uniaxial tension, or pure shear with its
    complementary pair. `kind` is "axial" or "shear". The shear sense is the
    awning bar's, with the wall to the left: the material on the wall side
    holds the element up (left face up, right face down), and moment
    equilibrium puts the top-face arrow toward the wall and the bottom-face
    arrow away from it."""
    ax.add_patch(Rectangle((x0 - half, y0 - half), 2 * half, 2 * half,
                           fc=FILL, ec=INK, lw=1.4, zorder=3))
    g = half * 0.95
    if kind == "axial":
        for sx in (-1, 1):
            ax.add_patch(FancyArrowPatch((x0 + sx * half, y0),
                                         (x0 + sx * (half + g), y0),
                                         arrowstyle="-|>", mutation_scale=11,
                                         lw=1.6, color=REACT, shrinkA=0,
                                         shrinkB=0, zorder=5))
    else:
        o = half * 0.18          # arrows sit just outside the faces
        segs = [((x0 + g, y0 + half + o), (x0 - g, y0 + half + o)),   # top: -x
                ((x0 - g, y0 - half - o), (x0 + g, y0 - half - o)),   # bottom: +x
                ((x0 + half + o, y0 + g), (x0 + half + o, y0 - g)),   # right: -y
                ((x0 - half - o, y0 - g), (x0 - half - o, y0 + g))]   # left: +y
        for tail, tip in segs:
            ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>",
                                         mutation_scale=11, lw=1.6,
                                         color=REACT, zorder=5))
    ax.text(x0, y0 - half - 0.18, label, ha="center", va="top", color=INK,
            fontsize=FS - 1)


def sol_p5_elements():
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(8.6, 5.6),
                                                 gridspec_kw={"hspace": 0.05})
    s = 0.022
    for ax in (ax1, ax2):
        ax.add_patch(Rectangle((-12.5 * s, -25 * s), 25 * s, 50 * s,
                               fc=FILL, ec=INK, lw=1.4, zorder=3))
        ax.plot([-20 * s, 20 * s], [0, 0], color=DIM, lw=0.9,
                ls=(0, (6, 3)), zorder=4)

    # left: linear bending-stress distribution, max at top/bottom fibers
    sc = 0.024
    ax1.plot([25.9 * sc, -25.9 * sc], [25 * s, -25 * s], color=REACT,
             lw=1.8, zorder=5)
    for y, v in [(25 * s, 25.9), (-25 * s, -25.9), (12.5 * s, 12.95),
                 (-12.5 * s, -12.95)]:
        ax1.add_patch(FancyArrowPatch((0, y), (v * sc, y),
                                      arrowstyle="-|>", mutation_scale=8,
                                      lw=1.1, color=REACT, shrinkA=0,
                                      shrinkB=0, zorder=5))
    ax1.text(25.9 * sc + 0.07, 25 * s, "+25.9 MPa, top fiber (tension)",
             color=REACT, ha="left", va="center", fontsize=FS - 1)
    ax1.text(-25.9 * sc - 0.07, -25 * s, "−25.9 MPa, bottom fiber",
             color=REACT, ha="right", va="center", fontsize=FS - 1)
    ax1.text(-0.50, 0.04, "σ = 0 on the\nneutral axis", color=INK, ha="right",
             va="bottom", fontsize=FS - 1)
    ax1.text(0.15, -0.72, "bending stress σ", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax1, (-2.1, 2.9), (-1.25, 0.85))

    # right: parabolic shear distribution, max at the neutral axis
    tc = 0.60  # scale so the 1.08 MPa peak is visible
    yy = np.linspace(-25 * s, 25 * s, 60)
    tau = 1.08 * (1 - (yy / (25 * s)) ** 2)
    ax2.plot(tau * tc, yy, color=REACT, lw=1.8, zorder=5)
    for y in (-15 * s, 0, 15 * s):
        v = 1.08 * (1 - (y / (25 * s)) ** 2)
        ax2.add_patch(FancyArrowPatch((0, y), (v * tc, y),
                                      arrowstyle="-|>", mutation_scale=8,
                                      lw=1.1, color=REACT, shrinkA=0,
                                      shrinkB=0, zorder=5))
    ax2.text(1.08 * tc + 0.07, 0, "1.08 MPa, neutral axis\n0 at top and bottom",
             color=REACT, ha="left", va="center", fontsize=FS - 1)
    ax2.text(0.15, -0.72, "transverse shear τ", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    clean(ax2, (-1.0, 2.6), (-1.25, 0.85))

    # bottom row: the two stress elements the problem asks students to sketch
    stress_element(ax3, 0, 0.05, 0.30, "axial", "top fiber: σ = 25.9 MPa")
    axis_pair(ax3, -1.0, -0.85, s=0.3, xname="x, away from the wall")
    clean(ax3, (-1.15, 1.25), (-1.05, 0.85))

    stress_element(ax4, 0, 0.05, 0.30, "shear", "neutral axis: τ = 1.08 MPa")
    axis_pair(ax4, -1.0, -0.85, s=0.3, xname="x, away from the wall")
    clean(ax4, (-1.15, 1.25), (-1.05, 0.85))
    fig.savefig(OUT / "sol-p5-elements.png")
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--statement", action="store_true",
                    help="also redraw the Problem 1 T-section statement figure; "
                         "the Problem 3 to 5 statement figures come from "
                         "make_figures_cad.py and are never drawn here")
    args = ap.parse_args()
    if args.statement:
        hw3_p2_tsection()
    sol_p1_centroid()
    sol_p2_post_fbd()
    sol_p3_element_mohr()
    sol_p4_element_mohr()
    sol_p5_fbd()
    sol_p5_elements()
    print("wrote figures to", OUT)
