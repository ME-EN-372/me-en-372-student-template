#!/usr/bin/env python3
"""Generate the figures for Homework 5 (Week 6) and its solution guide.

Run from this directory:  python make_figures.py
Writes PNG files next to this script and nowhere else. Regenerate after any
edit to the homework numbers so the figures and the text never disagree; the
numbers drawn here are computed from the constants at the top of each
function, not typed.

Style follows the course homework-figure conventions (see
canvas-weekly/Week 3/Homework/figures/make_figures.py): black ink for
geometry, gray for dimension lines, blue for applied loads, red for
reactions and results. Every arrow is text-labeled, no text touches drawn
lines, and no sentence is drawn into the pixels: a label is a value or a
name, and the explanation lives in the markdown under the image.

Notation follows the Week 6 presentations and Shigley Table A-9: span l,
point load F, deflection y positive upward, and for the propped cantilever
the wall reactions R_1, M_1 and the prop force R_2.

Mohr's circle convention (Shigley section 3-6, the course convention): a
shear stress that turns the element clockwise plots above the sigma axis.
"""

from math import pi, sqrt
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension/extension lines
LOAD = "#1d4ed8"     # applied forces/torques (blue)
REACT = "#b91c1c"    # reactions and results (red)
FILL = "#e5e7eb"     # member fill
FILL2 = "#cbd5e1"    # second part fill
OIL = "#fde68a"      # hydraulic oil
FS = 11              # base font size

plt.rcParams.update({
    "font.size": FS,
    "font.family": "DejaVu Sans",
    "mathtext.default": "regular",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})


def fmt(v, nd=1):
    """Number with a true minus sign."""
    s = f"{v:.{nd}f}"
    return s.replace("-", "−")


# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------

def clean(ax, xlim=None, ylim=None):
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)


def arrow(ax, tail, tip, color=LOAD, lw=2.2, ms=16):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>",
                                 mutation_scale=ms, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=6))


def dim_h(ax, x0, x1, y, text, text_dy=-0.06, ext_y=None, fs=FS - 1):
    if ext_y is not None:
        for x in (x0, x1):
            ax.plot([x, x], [ext_y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def dim_v(ax, y0, y1, x, text, ha="right", text_dx=-0.06, fs=FS - 1,
          ext_x=None):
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


def wall_hatch(ax, x, y0, y1, side="left", n=7):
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


def udl(ax, x0, x1, y_beam, h, label, n=9, fs=FS - 1, label_dy=0.06,
        color=LOAD):
    ax.plot([x0, x1], [y_beam + h, y_beam + h], color=color, lw=1.4, zorder=5)
    s = (x1 - x0) / (n - 1)
    for i in range(n):
        x = x0 + i * s
        ax.add_patch(FancyArrowPatch((x, y_beam + h), (x, y_beam + 0.01),
                                     arrowstyle="-|>", mutation_scale=9,
                                     lw=1.1, color=color, shrinkA=0,
                                     shrinkB=0, zorder=5))
    if label:
        ax.text((x0 + x1) / 2, y_beam + h + label_dy, label, color=color,
                ha="center", va="bottom", fontsize=fs, zorder=6)


def torque_arc(ax, cx, cy, r, color=LOAD, t1=110, t2=250, cw=True, lw=1.8):
    ax.add_patch(Arc((cx, cy), 2 * r, 2 * r, angle=0, theta1=t1, theta2=t2,
                     color=color, lw=lw, zorder=6))
    a, b = (t2, t2 - 10) if cw else (t1, t1 + 10)
    tip = (cx + r * np.cos(np.radians(a)), cy + r * np.sin(np.radians(a)))
    tail = (cx + r * np.cos(np.radians(b)), cy + r * np.sin(np.radians(b)))
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", mutation_scale=12,
                                 lw=lw, color=color, zorder=6))


def diagram_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)


# ----------------------------------------------------------------------
# Problem 1: basement jack column (axially loaded, fixed at both ends)
# ----------------------------------------------------------------------

P1_F = 12.0          # kN
P1_A_UP = 0.8        # m, top plate to collar
P1_B_LO = 1.6        # m, collar to base plate
P1_OD, P1_T = 50.0, 4.0


def column_body(ax, w=0.09, collar=True):
    """Pipe between two bolted base plates, top and bottom."""
    L = P1_A_UP + P1_B_LO
    ground_hatch(ax, -0.55, 0.55, L + 0.06, below=False, n=7)
    ground_hatch(ax, -0.55, 0.55, -0.06, below=True, n=7)
    for y0 in (L, -0.06):
        ax.add_patch(Rectangle((-0.24, y0), 0.48, 0.06, fc=FILL2, ec=INK,
                               lw=1.2, zorder=4))
        for bx in (-0.17, 0.17):
            ax.plot([bx, bx], [y0 - 0.05, y0 + 0.11], color=INK, lw=2.0,
                    zorder=5)
    ax.add_patch(Rectangle((-w / 2, 0), w, L, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    yc = P1_B_LO
    if collar:
        ax.add_patch(Rectangle((-w / 2 - 0.04, yc - 0.05), w + 0.08, 0.10,
                               fc=FILL2, ec=INK, lw=1.2, zorder=5))
    return L, yc


def hw5_p1_jack_column():
    fig, ax = plt.subplots(figsize=(4.8, 5.8))
    L, yc = column_body(ax)
    ax.text(0, L + 0.30, "overhead beam", ha="center", color=INK,
            fontsize=FS - 1)
    ax.text(0, -0.36, "shop floor slab", ha="center", va="top", color=INK,
            fontsize=FS - 1)
    ax.text(0.30, L - 0.02, "bolted plate", ha="left", va="top", color=INK,
            fontsize=FS - 2)
    ax.text(0.30, 0.10, "bolted plate", ha="left", va="bottom", color=INK,
            fontsize=FS - 2)
    # load at the collar, along the axis
    arrow(ax, (0.13, yc - 0.05), (0.13, yc - 0.55), color=LOAD)
    ax.text(0.21, yc - 0.30, f"F = {P1_F:g} kN", color=LOAD,
            ha="left", va="center", fontsize=FS - 1)
    dim_v(ax, yc, L, -0.40, f"{P1_A_UP:g} m", ext_x=-0.07)
    dim_v(ax, 0.0, yc, -0.40, f"{P1_B_LO:g} m", ext_x=-0.07)
    ax.plot([-0.08, -0.40], [yc, yc], color=DIM, lw=0.8, zorder=2)
    ax.text(0.12, 0.92, "steel pipe", color=INK, ha="left", va="center",
            fontsize=FS - 1)
    ax.text(0.12, 0.80, f"{P1_OD:g} mm outer\ndiameter",
            color=INK, ha="left", va="top", fontsize=FS - 1)
    ax.text(0.12, 0.52, f"{P1_T:g} mm wall",
            color=INK, ha="left", va="top", fontsize=FS - 1)
    clean(ax, (-1.05, 1.25), (-0.60, 2.85))
    fig.savefig(OUT / "hw5-p1-jack-column.png")
    plt.close(fig)


def sol_p1_column():
    L = P1_A_UP + P1_B_LO
    R1 = P1_F * P1_B_LO / L        # top, tension in the upper segment
    R2 = P1_F * P1_A_UP / L        # bottom, compression in the lower segment
    fig, (ax, axn) = plt.subplots(1, 2, figsize=(8.4, 5.4),
                                  gridspec_kw={"width_ratios": [1.2, 1]})
    w = 0.09
    ax.add_patch(Rectangle((-w / 2, 0), w, L, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    yc = P1_B_LO
    arrow(ax, (0.12, yc), (0.12, yc - 0.5), color=LOAD)
    ax.text(0.20, yc - 0.28, f"F = {P1_F:g} kN", color=LOAD, ha="left",
            va="center", fontsize=FS - 1)
    arrow(ax, (0, L + 0.05), (0, L + 0.55), color=REACT)
    ax.text(0.08, L + 0.36, f"$R_1$ = {R1:.1f} kN", color=REACT, ha="left",
            va="center", fontsize=FS - 1)
    arrow(ax, (0, -0.55), (0, -0.05), color=REACT)
    ax.text(0.08, -0.32, f"$R_2$ = {R2:.1f} kN", color=REACT, ha="left",
            va="center", fontsize=FS - 1)
    dim_v(ax, yc, L, -0.30, "a = 0.8 m", ext_x=-0.07)
    dim_v(ax, 0.0, yc, -0.30, "b = 1.6 m", ext_x=-0.07)
    clean(ax, (-1.15, 1.10), (-0.75, 3.1))

    # axial force along the height, tension positive
    ys = [0, yc, yc, L]
    ns = [-R2, -R2, R1, R1]
    axn.plot(ns, ys, color=INK, lw=2.0)
    axn.fill_betweenx([yc, L], 0, R1, color=REACT, alpha=0.12, lw=0)
    axn.fill_betweenx([0, yc], -R2, 0, color=LOAD, alpha=0.12, lw=0)
    axn.axvline(0, color=DIM, lw=0.9)
    axn.text(R1 + 0.3, (yc + L) / 2, f"$N_1$ = {R1:+.0f} kN\ntension",
             ha="left", va="center", color=REACT, fontsize=FS - 1)
    axn.text(-R2 - 0.3, yc / 2, f"$N_2$ = {fmt(-R2, 0)} kN\ncompression",
             ha="right", va="center", color=LOAD, fontsize=FS - 1)
    axn.set_xlabel("axial force N (kN)")
    axn.set_ylabel("height above the slab (m)")
    axn.set_xlim(-11, 14)
    axn.set_ylim(-0.1, L + 0.1)
    axn.set_xticks([-R2, 0, R1])
    axn.set_yticks([0, yc, L])
    diagram_axes(axn)
    fig.savefig(OUT / "sol-p1-column.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Problem 2: conveyor jackshaft, overhung chain sprocket
# ----------------------------------------------------------------------

P2_F = 2.5           # kN, tight-side chain tension
P2_D = 120.0         # mm, sprocket pitch diameter
P2_AB = 150.0        # mm, bearing spacing
P2_OV = 50.0         # mm, bearing B to the chain line
P2_d = 25.0          # mm, shaft diameter


def p2_stresses():
    T = P2_F * 1e3 * P2_D / 2 / 1e3              # N m
    M = P2_F * 1e3 * P2_OV / 1e3                 # N m
    d = P2_d / 1e3
    sx = 32 * M / (pi * d ** 3) / 1e6
    txy = 16 * T / (pi * d ** 3) / 1e6
    return T, M, sx, txy


def pillow_block(ax, x, y, name):
    ax.add_patch(Rectangle((x - 0.13, y - 0.42), 0.26, 0.84, fc=FILL2, ec=INK,
                           lw=1.2, zorder=4))
    ax.add_patch(Rectangle((x - 0.30, y - 0.56), 0.60, 0.14, fc=FILL2, ec=INK,
                           lw=1.2, zorder=4))
    ground_hatch(ax, x - 0.40, x + 0.40, y - 0.56, n=5)
    ax.text(x, y + 0.52, name, ha="center", va="bottom", color=INK,
            fontsize=FS, fontweight="bold")


def hw5_p2_jackshaft():
    fig, (ax, axe) = plt.subplots(1, 2, figsize=(9.6, 3.9),
                                  gridspec_kw={"width_ratios": [2.3, 1]})
    s = 0.01          # drawing units per mm
    r = P2_d / 2 * s
    xA, xB = 0.0, P2_AB * s
    xS = xB + P2_OV * s
    ax.add_patch(Rectangle((-0.55, -r), xS + 0.12 + 0.55, 2 * r, fc=FILL,
                           ec=INK, lw=1.4, zorder=3))
    pillow_block(ax, xA, 0, "A")
    pillow_block(ax, xB, 0, "B")
    # coupling at the left end
    ax.add_patch(Rectangle((-0.80, -0.24), 0.25, 0.48, fc=FILL2, ec=INK,
                           lw=1.2, zorder=4))
    ax.text(-0.68, 0.34, "coupling", ha="center", va="bottom", color=INK,
            fontsize=FS - 2)
    ax.text(-0.68, -0.34, "from the\ngearmotor", ha="center", va="top",
            color=INK, fontsize=FS - 2)
    # sprocket
    Rs = P2_D / 2 * s
    ax.add_patch(Rectangle((xS - 0.05, -Rs), 0.10, 2 * Rs, fc=FILL2, ec=INK,
                           lw=1.2, zorder=4))
    ax.text(xS + 0.12, Rs + 0.04, "sprocket", ha="left", va="bottom",
            color=INK, fontsize=FS - 1)
    arrow(ax, (xS, -Rs - 0.02), (xS, -Rs - 0.62), color=LOAD)
    ax.text(xS + 0.08, -Rs - 0.36, f"F = {P2_F:g} kN\n(chain)", color=LOAD,
            ha="left", va="center", fontsize=FS - 1)
    dim_h(ax, xA, xB, -1.45, f"{P2_AB:g} mm", ext_y=-0.62)
    dim_h(ax, xB, xS, -1.45, f"{P2_OV:g} mm", ext_y=-0.62)
    ax.plot([xS, xS], [-1.45, -Rs - 0.66], color=DIM, lw=0.8, zorder=2)
    ax.text(0.75, 0.30, f"d = {P2_d:g} mm", ha="center", va="bottom",
            color=INK, fontsize=FS - 1)
    clean(ax, (-1.0, 3.0), (-1.85, 1.05))

    # end view of the sprocket: tight span on the right, slack on the left
    R = 1.0
    axe.add_patch(Circle((0, 0), R, fc="white", ec=INK, lw=1.4, ls=(0, (5, 3))))
    axe.add_patch(Circle((0, 0), 0.21, fc=FILL, ec=INK, lw=1.2))
    axe.plot([R, R], [0, -1.35], color=INK, lw=2.4)
    axe.plot([-R, -R], [0, -1.35], color=DIM, lw=1.6, ls=(0, (4, 3)))
    arrow(axe, (R, -0.05), (R, -1.25), color=LOAD, lw=2.0)
    axe.text(R + 0.22, -0.45, f"F = {P2_F:g} kN", color=LOAD,
             ha="left", va="center", fontsize=FS - 1)
    axe.text(R + 0.22, -1.00, "tight span", color=LOAD,
             ha="left", va="center", fontsize=FS - 1)
    axe.text(-R - 0.18, -0.80, "slack span", color=DIM, ha="right",
             va="center", fontsize=FS - 1)
    dim_h(axe, -R, R, 1.25, f"pitch diameter {P2_D:g} mm", text_dy=0.07,
          ext_y=0.05)
    axe.text(0, -1.75, "end view", ha="center", va="top", color=DIM,
             fontsize=FS - 1)
    clean(axe, (-2.4, 2.5), (-2.0, 1.7))
    fig.savefig(OUT / "hw5-p2-jackshaft.png")
    plt.close(fig)


def sol_p2_overhang():
    T, M, _, _ = p2_stresses()
    fig, ax = plt.subplots(figsize=(7.0, 3.6))
    s = 0.02          # drawing units per mm
    r = P2_d / 2 * s
    L = P2_OV * s
    ax.add_patch(Rectangle((0, -r), L + 0.2, 2 * r, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    ax.text(0.06, r + 0.10, "section at B", ha="left", va="bottom", color=INK,
            fontsize=FS - 2)
    arrow(ax, (L, -r - 0.02), (L, -r - 0.85), color=LOAD)
    ax.text(L + 0.10, -r - 0.55, f"F = {P2_F:g} kN", color=LOAD, ha="left",
            va="center", fontsize=FS - 1)
    arrow(ax, (0.10, -r - 0.85), (0.10, -r - 0.02), color=REACT)
    ax.text(0.0, -r - 0.62, f"V = {P2_F:g} kN", color=REACT, ha="right",
            va="center", fontsize=FS - 1)
    # bending moment on the cut face: counterclockwise, balancing F about B
    torque_arc(ax, 0.0, 0.0, 0.45, color=REACT, t1=105, t2=255, cw=True)
    ax.text(-0.42, 0.50, f"$M_B$ = {M:.0f} N·m", color=REACT, ha="right",
            va="bottom", fontsize=FS - 1)
    # torque as a double-headed vector along the shaft axis
    for tip in (-1.55, -1.40):
        ax.add_patch(FancyArrowPatch((-0.62, 0), (tip, 0), arrowstyle="-|>",
                                     mutation_scale=14, lw=1.8, color=REACT,
                                     zorder=6))
    ax.text(-1.08, -0.14, f"T = {T:.0f} N·m", color=REACT, ha="center",
            va="top", fontsize=FS - 1)
    dim_h(ax, 0, L, 0.95, f"{P2_OV:g} mm", text_dy=0.06, ext_y=0.32)
    clean(ax, (-2.0, 2.3), (-1.45, 1.35))
    fig.savefig(OUT / "sol-p2-overhang.png")
    plt.close(fig)


def stress_element_cw(ax, cx, cy, s, sx_label, t_label):
    """Plane-stress element with tension sigma_x and a shear that turns the
    element clockwise on the x faces (right face arrow down)."""
    h = s / 2
    ax.add_patch(Rectangle((cx - h, cy - h), s, s, fc=FILL, ec=INK, lw=1.4,
                           zorder=4))
    a0, a1 = s * 0.18, s * 0.73

    def arr(t, p):
        ax.add_patch(FancyArrowPatch((cx + t[0], cy + t[1]),
                                     (cx + p[0], cy + p[1]), arrowstyle="-|>",
                                     mutation_scale=13, lw=1.8, color=INK,
                                     shrinkA=0, shrinkB=0, zorder=6))
    arr((h + a0, 0), (h + a1, 0))
    arr((-h - a0, 0), (-h - a1, 0))
    ax.text(cx + h + a1 + 0.08, cy, sx_label, ha="left", va="center",
            color=INK, fontsize=FS - 1)
    g, e = h * 1.25, h * 0.75
    arr((g, e), (g, -e))
    arr((-g, -e), (-g, e))
    arr((e, g), (-e, g))
    arr((-e, -g), (e, -g))
    ax.text(cx + g + 0.08, cy - e - 0.10, t_label, ha="left", va="top",
            color=INK, fontsize=FS - 1)


def mohr_axes(ax, C, R, unit="MPa"):
    ax.axhline(0, color=DIM, lw=0.9)
    ax.axvline(0, color=DIM, lw=0.9)
    ax.set_aspect("equal")
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])


def sol_p2_element_mohr():
    T, M, sx, txy = p2_stresses()
    C = sx / 2
    R = sqrt(C ** 2 + txy ** 2)
    s1, s2 = C + R, C - R
    fig = plt.figure(figsize=(10.0, 4.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.9])
    ax1 = fig.add_subplot(gs[0])
    axm = fig.add_subplot(gs[1])
    stress_element_cw(ax1, 0, 0, 1.0, f"$σ_x$ = {sx:.1f} MPa",
                      f"$τ_{{xy}}$ = {txy:.1f} MPa")
    ax1.text(0.0, 0.98, "$σ_y$ = 0", ha="center", va="bottom", color=INK,
             fontsize=FS - 1)
    ax1.text(0.2, -1.55, "top surface at B", ha="center", va="top",
             color=INK, fontsize=FS - 1)
    ax1.text(0.2, -1.85, "x along the shaft", ha="center", va="top",
             color=DIM, fontsize=FS - 2)
    clean(ax1, (-1.7, 2.8), (-2.3, 1.6))

    th = np.linspace(0, 2 * np.pi, 300)
    axm.plot(C + R * np.cos(th), R * np.sin(th), color=INK, lw=1.6)
    mohr_axes(axm, C, R)
    axm.plot([sx, 0], [txy, -txy], color=DIM, lw=1.0)
    axm.plot([sx], [txy], "o", color=INK, ms=5)
    axm.plot([0], [-txy], "o", color=INK, ms=5)
    axm.plot([C], [0], "o", color=INK, ms=4)
    for x in (s1, s2):
        axm.plot([x], [0], "o", color=REACT, ms=5)
    axm.text(sx + 4, txy + 10, f"X ({sx:.1f}, {txy:.1f} cw)", ha="left",
             va="center", color=INK, fontsize=FS - 1)
    axm.text(-4, -txy - 12, f"Y (0, {txy:.1f} ccw)", ha="right", va="center",
             color=INK, fontsize=FS - 1)
    axm.text(s1 + 5, -9, f"$σ_A$ = {s1:.1f}", ha="left", va="center",
             color=REACT, fontsize=FS - 1)
    axm.text(s2 - 5, -9, f"$σ_B$ = {fmt(s2)}", ha="right", va="center",
             color=REACT, fontsize=FS - 1)
    axm.text(-5, -R - 16, f"C = {C:.1f} MPa",
             ha="right", va="center", color=INK, fontsize=FS - 1)
    axm.text(C + 0.1 * R, -R - 16, f"R = {R:.1f} MPa",
             ha="left", va="center", color=INK, fontsize=FS - 1)
    axm.text(C + 2.25 * R, 3, "σ (MPa)", ha="right", va="bottom", color=INK)
    axm.text(-4, 1.5 * R, "τ (MPa), cw up", ha="right", va="top", color=INK)
    axm.set_xlim(C - 1.9 * R, C + 2.3 * R)
    axm.set_ylim(-1.55 * R, 1.55 * R)
    fig.savefig(OUT / "sol-p2-element-mohr.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Problem 3: closet rod with a center bracket
# ----------------------------------------------------------------------

P3_w = 100.0         # N/m
P3_l = 1.2           # m


def hw5_p3_closet_rod():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.0),
                                   gridspec_kw={"width_ratios": [2.5, 1]})
    t = 0.05
    ax1.add_patch(Rectangle((0, -t), P3_l, t, fc=FILL, ec=INK, lw=1.4,
                            zorder=3))
    pin_support(ax1, 0, -t, 0.11)
    roller_support(ax1, P3_l / 2, -t, 0.11)
    roller_support(ax1, P3_l, -t, 0.11)
    for x, name in ((0, "A"), (P3_l / 2, "B"), (P3_l, "C")):
        ax1.text(x, -0.25, name, ha="center", va="top", color=INK,
                 fontsize=FS, fontweight="bold")
    udl(ax1, 0.0, P3_l, 0, 0.16, f"coats:  w = {P3_w:g} N/m", n=13)
    dim_h(ax1, 0, P3_l / 2, -0.52, "0.6 m", text_dy=-0.045, ext_y=-0.40)
    dim_h(ax1, P3_l / 2, P3_l, -0.52, "0.6 m", text_dy=-0.045, ext_y=-0.40)
    clean(ax1, (-0.20, 1.40), (-0.78, 0.40))

    ax2.add_patch(Circle((0, 0), 0.5, fc=FILL, ec=INK, lw=1.4))
    ax2.add_patch(Circle((0, 0), 0.44, fc="white", ec=INK, lw=1.2))
    dim_h(ax2, -0.5, 0.5, 0.72, "25 mm outer diameter", text_dy=0.06, ext_y=0.06)
    ax2.plot([0.47, 0.80], [-0.30, -0.62], color=DIM, lw=0.8)
    ax2.text(0.82, -0.66, "1.5 mm wall", color=INK, ha="left", va="top",
             fontsize=FS - 1)
    clean(ax2, (-0.9, 1.9), (-1.2, 1.05))
    fig.savefig(OUT / "hw5-p3-closet-rod.png")
    plt.close(fig)


def released_simple(ax, l, which, t=0.05):
    ax.add_patch(Rectangle((0, -t), l, t, fc=FILL, ec=INK, lw=1.4, zorder=3))
    pin_support(ax, 0, -t, 0.09)
    roller_support(ax, l, -t, 0.09)
    xs = np.linspace(0, l, 100)
    if which == "w":
        udl(ax, 0, l, 0, 0.14, "w", n=11)
        u = xs / l
        shape = u * (1 - 2 * u ** 2 + u ** 3) / 0.3125
        ax.plot(xs, -t - 0.02 - 0.16 * shape, color=LOAD, lw=1.2,
                ls=(0, (4, 3)))
        ax.text(l / 2, -0.52, "$y_w = -\\dfrac{5wl^4}{384EI}$", ha="center",
                va="top", color=LOAD, fontsize=FS)
    else:
        arrow(ax, (l / 2, -0.42), (l / 2, -t - 0.01), color=REACT)
        ax.text(l / 2 + 0.04, -0.36, "$R_B$", ha="left", va="center",
                color=REACT, fontsize=FS)
        u = np.minimum(xs, l - xs) / l
        shape = u * (3 - 4 * u ** 2)
        ax.plot(xs, 0.02 + 0.16 * shape, color=REACT, lw=1.2, ls=(0, (4, 3)))
        ax.text(l / 2, -0.52, "$y_R = +\\dfrac{R_B l^3}{48EI}$", ha="center",
                va="top", color=REACT, fontsize=FS)
    clean(ax, (-0.15, l + 0.15), (-0.85, 0.40))


def sol_p3_release_moment():
    w, l = P3_w, P3_l
    RB = 5 * w * l / 8
    RA = (w * l - RB) / 2
    fig = plt.figure(figsize=(8.2, 6.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.3], hspace=0.15,
                          wspace=0.15)
    released_simple(fig.add_subplot(gs[0, 0]), l, "w")
    released_simple(fig.add_subplot(gs[0, 1]), l, "R")
    axm = fig.add_subplot(gs[1, :])

    x = np.linspace(0, l, 400)
    xl = np.minimum(x, l - x)
    Mnew = RA * xl - w * xl ** 2 / 2
    Mold = w * l * x / 2 - w * x ** 2 / 2
    Mold_max = w * l ** 2 / 8
    MB = RA * l / 2 - w * (l / 2) ** 2 / 2
    xpk = RA / w
    Mpk = RA * xpk - w * xpk ** 2 / 2
    axm.plot(x, Mold, color=DIM, lw=1.4, ls=(0, (5, 3)))
    axm.plot(x, Mnew, color=INK, lw=2.0)
    axm.fill_between(x, Mnew, color=LOAD, alpha=0.12, lw=0)
    axm.axhline(0, color=DIM, lw=0.9)
    axm.plot([l / 2], [MB], "o", color=REACT, ms=5)
    axm.text(l / 2 + 0.03, MB - 1.0, f"$M_B$ = {fmt(MB)} N·m", ha="left",
             va="top", color=REACT, fontsize=FS - 1)
    axm.plot([xpk, l - xpk], [Mpk, Mpk], "o", color=INK, ms=4)
    axm.text(xpk, Mpk + 1.0, f"+{Mpk:.2f}", ha="center", va="bottom",
             color=INK, fontsize=FS - 2)
    axm.text(l - xpk, Mpk + 1.0, f"+{Mpk:.2f}", ha="center", va="bottom",
             color=INK, fontsize=FS - 2)
    axm.text(l / 2, Mold_max + 0.8, f"without bracket: {Mold_max:+.0f} N·m",
             ha="center", va="bottom", color=DIM, fontsize=FS - 1)
    axm.set_ylabel("M (N·m)")
    axm.set_xlabel("x from A (m)")
    axm.set_xlim(-0.02, l + 0.02)
    axm.set_ylim(-9, 23)
    axm.set_yticks([MB, 0, Mold_max])
    axm.set_xticks([0, xpk, l / 2, l - xpk, l])
    axm.set_xticklabels(["0", f"{xpk:.3f}", "0.6", f"{l - xpk:.3f}", "1.2"])
    diagram_axes(axm)
    fig.savefig(OUT / "sol-p3-release-moment.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Problem 4: hydraulic cylinder bore, three principal stresses
# ----------------------------------------------------------------------

P4 = (100.0, 40.0, -20.0)   # hoop, axial, radial (MPa)


def hw5_p4_cylinder_bore():
    fig, (ax, axe) = plt.subplots(1, 2, figsize=(8.6, 3.9),
                                  gridspec_kw={"width_ratios": [1, 1.25]})
    ri, ro = 1.0, sqrt(1.5)
    ax.add_patch(Circle((0, 0), ro, fc=FILL, ec=INK, lw=1.4))
    ax.add_patch(Circle((0, 0), ri, fc=OIL, ec=INK, lw=1.2))
    ax.text(0, 0.12, "oil", ha="center", va="center", color=INK, fontsize=FS)
    ax.text(0, -0.18, "p = 20 MPa", ha="center", va="center", color=INK,
            fontsize=FS - 1)
    ax.add_patch(Rectangle((ri, -0.07), 0.14, 0.14, fc="white", ec=REACT,
                           lw=1.4, zorder=5))
    ax.plot([ri + 0.16, 1.62], [0.07, 0.62], color=DIM, lw=0.8)
    ax.text(1.64, 0.66, "point on\nthe bore", ha="left", va="bottom",
            color=INK, fontsize=FS - 2)
    ax.text(0, -ro - 0.12, "barrel cross-section", ha="center",
            va="top", color=DIM, fontsize=FS - 2)
    clean(ax, (-1.5, 2.6), (-2.1, 1.5))

    s = 1.0
    h = s / 2
    axe.add_patch(Rectangle((-h, -h), s, s, fc=FILL, ec=INK, lw=1.4,
                            zorder=4))
    a0, a1 = 0.10, 0.60

    def arr(t, p, color=INK):
        axe.add_patch(FancyArrowPatch(t, p, arrowstyle="-|>", mutation_scale=13,
                                      lw=1.8, color=color, shrinkA=0,
                                      shrinkB=0, zorder=6))
    # hoop (vertical here), tension: outward
    arr((0, h + a0), (0, h + a1))
    arr((0, -h - a0), (0, -h - a1))
    axe.text(0.08, h + a1, f"hoop: {P4[0]:g} MPa", ha="left", va="center",
             color=INK, fontsize=FS - 1)
    # radial (horizontal), compression: arrows point at the faces
    arr((h + a1, 0), (h + a0, 0))
    arr((-h - a1, 0), (-h - a0, 0))
    axe.text(h + a1 + 0.06, 0.0, f"radial: {fmt(P4[2], 0)} MPa", ha="left",
             va="center", color=INK, fontsize=FS - 1)
    # axial, out of the page
    axe.add_patch(Circle((0, 0), 0.10, fc="white", ec=INK, lw=1.4, zorder=6))
    axe.plot([0], [0], "o", color=INK, ms=3, zorder=7)
    # the axial label sits off the hoop arrow's line, with a leader to the
    # out-of-page symbol, so it cannot be read as labeling that arrow
    axe.plot([0.07, h + 0.30], [-0.07, -h - 0.38], color=DIM, lw=0.8,
             zorder=8)
    axe.text(h + 0.33, -h - 0.38, f"axial: {P4[1]:g} MPa",
             ha="left", va="center", color=INK, fontsize=FS - 1)
    axe.text(h + 0.33, -h - 0.64, "(out of the page)",
             ha="left", va="center", color=INK, fontsize=FS - 2)
    axe.text(-h - a1 - 0.05, -0.42, "oil side", ha="right", va="center",
             color=DIM, fontsize=FS - 2)
    clean(axe, (-1.9, 2.6), (-1.6, 1.4))
    fig.savefig(OUT / "hw5-p4-cylinder-bore.png")
    plt.close(fig)


def sol_p4_circles():
    s1, s2, s3 = sorted(P4, reverse=True)
    avg = (s1 + s2 + s3) / 3
    fig, ax = plt.subplots(figsize=(8.6, 3.8))
    th = np.linspace(0, np.pi, 200)

    def circles(a, b, c, color, ls, lw):
        for lo, hi in ((c, b), (b, a), (c, a)):
            C, R = (lo + hi) / 2, (hi - lo) / 2
            ax.plot(C + R * np.cos(th), R * np.sin(th), color=color, lw=lw,
                    ls=ls)
    circles(s1 - avg, s2 - avg, s3 - avg, DIM, (0, (4, 3)), 1.2)
    circles(s1, s2, s3, INK, "-", 1.8)
    ax.axhline(0, color=DIM, lw=0.9)
    ax.axvline(0, color=DIM, lw=0.9)
    for v in (s1, s2, s3):
        ax.plot([v], [0], "o", color=REACT, ms=5)
    ax.text(s1, -7, f"$σ_1$ = {s1:g}", ha="center", va="top", color=REACT,
            fontsize=FS - 1)
    ax.text(s2, -7, f"$σ_2$ = {s2:g} = $σ_{{av}}$", ha="center", va="top",
            color=REACT, fontsize=FS - 1)
    ax.text(s3, -7, f"$σ_3$ = {fmt(s3, 0)}", ha="center", va="top",
            color=REACT, fontsize=FS - 1)
    Rbig = (s1 - s3) / 2
    ax.text((s1 + s3) / 2, Rbig + 4, f"R = {Rbig:g}", ha="center",
            va="bottom", color=INK, fontsize=FS - 1)
    ax.text(-74, 78, "dashed: $σ_{av}$ removed",
            ha="left", va="top", color=DIM, fontsize=FS - 2)
    ax.text(128, 3, "σ (MPa)", ha="right", va="bottom", color=INK)
    ax.text(3, 78, "τ (MPa)", ha="left", va="top", color=INK)
    ax.set_xlim(-75, 130)
    ax.set_ylim(-22, 80)
    ax.set_aspect("equal")
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    fig.savefig(OUT / "sol-p4-circles.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Problem 5: propped treehouse joist
# ----------------------------------------------------------------------

P5_F = 800.0         # N
P5_l = 1.6           # m


def hw5_p5_treehouse_joist():
    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    t = 0.07
    wall_hatch(ax, 0, -0.75, 0.45, side="left")
    ax.text(-0.05, 0.52, "trunk bracket (fixed), 1", ha="left", va="bottom",
            color=INK, fontsize=FS - 1)
    ax.add_patch(Rectangle((0, -t), P5_l, t, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    arrow(ax, (P5_l / 2, 0.42), (P5_l / 2, 0.01), color=LOAD)
    ax.text(P5_l / 2 + 0.06, 0.30, f"F = {P5_F:g} N (person)", color=LOAD,
            ha="left", va="center", fontsize=FS - 1)
    ax.add_patch(Rectangle((P5_l - 0.025, -0.62), 0.05, 0.55, fc=FILL2,
                           ec=INK, lw=1.2, zorder=3))
    ground_hatch(ax, 1.42, 1.78, -0.62, below=True, n=5)
    ax.text(1.68, -0.32, "knee-post prop, 2",
            color=INK, ha="left", va="center", fontsize=FS - 1)
    dim_h(ax, 0, 0.8, -0.90, "0.8 m", text_dy=-0.045, ext_y=-0.72)
    dim_h(ax, 0.8, 1.6, -0.90, "0.8 m", text_dy=-0.045, ext_y=-0.72)
    ax.plot([0.8, 0.8], [-0.72, -0.12], color=DIM, lw=0.8, ls=(0, (4, 3)),
            zorder=2)
    clean(ax, (-0.30, 2.55), (-1.12, 0.68))
    fig.savefig(OUT / "hw5-p5-treehouse-joist.png")
    plt.close(fig)


def released_cantilever(ax, l, which, t=0.05):
    wall_hatch(ax, 0, -0.30, 0.30, side="left")
    ax.add_patch(Rectangle((0, -t / 2), l, t, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    xs = np.linspace(0, l, 100)
    if which == "F":
        arrow(ax, (l / 2, 0.40), (l / 2, t / 2 + 0.01), color=LOAD)
        ax.text(l / 2 + 0.05, 0.32, "F", ha="left", va="center", color=LOAD,
                fontsize=FS)
        a = l / 2
        y = np.where(xs <= a, xs ** 2 * (3 * a - xs), a ** 2 * (3 * xs - a))
        ax.plot(xs, -t / 2 - 0.30 * y / y.max(), color=LOAD, lw=1.2,
                ls=(0, (4, 3)))
        ax.text(l / 2, -0.50, "tip: $y_F = -\\dfrac{5Fl^3}{48EI}$",
                ha="center", va="top", color=LOAD, fontsize=FS)
    else:
        arrow(ax, (l, -0.40), (l, -t / 2 - 0.01), color=REACT)
        ax.text(l - 0.05, -0.33, "$R_2$", ha="right", va="center",
                color=REACT, fontsize=FS)
        y = xs ** 2 * (3 * l - xs)
        ax.plot(xs, t / 2 + 0.30 * y / y.max(), color=REACT, lw=1.2,
                ls=(0, (4, 3)))
        ax.text(l / 2, -0.50, "tip: $y_R = +\\dfrac{R_2\\,l^3}{3EI}$",
                ha="center", va="top", color=REACT, fontsize=FS)
    clean(ax, (-0.25, l + 0.20), (-0.85, 0.50))


def sol_p5_release_moment():
    F, l = P5_F, P5_l
    R2 = 5 * F / 16
    R1 = F - R2
    M1 = F * l / 2 - R2 * l
    MC = R2 * l / 2
    x0 = M1 / R1
    fig = plt.figure(figsize=(8.2, 6.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.3], hspace=0.15,
                          wspace=0.15)
    released_cantilever(fig.add_subplot(gs[0, 0]), l, "F")
    released_cantilever(fig.add_subplot(gs[0, 1]), l, "R")
    axm = fig.add_subplot(gs[1, :])

    x = np.array([0, l / 2, l])
    m = np.array([-M1, MC, 0])
    axm.plot(x, m, color=INK, lw=2.0)
    axm.fill_between(x, m, color=LOAD, alpha=0.12, lw=0)
    axm.axhline(0, color=DIM, lw=0.9)
    axm.plot([0], [-M1], "o", color=REACT, ms=5)
    axm.text(0.04, -M1 - 10, f"$M_1$ = {fmt(-M1, 0)} N·m (wall)", ha="left",
             va="top", color=REACT, fontsize=FS - 1)
    axm.plot([l / 2], [MC], "o", color=INK, ms=5)
    axm.text(l / 2, MC + 12, f"+{MC:.0f} N·m under F", ha="center",
             va="bottom", color=INK, fontsize=FS - 1)
    axm.plot([x0], [0], "o", color=DIM, ms=4)
    axm.text(x0 + 0.03, -22, f"zero at {x0:.3f} m", ha="left", va="top",
             color=DIM, fontsize=FS - 2)
    axm.set_ylabel("M (N·m)")
    axm.set_xlabel("x from the trunk bracket (m)")
    axm.set_xlim(-0.02, l + 0.02)
    axm.set_ylim(-330, 290)
    axm.set_yticks([-M1, 0, MC])
    axm.set_xticks([0, x0, l / 2, l])
    axm.set_xticklabels(["0", f"{x0:.3f}", "0.8", "1.6"])
    diagram_axes(axm)
    fig.savefig(OUT / "sol-p5-release-moment.png")
    plt.close(fig)


if __name__ == "__main__":
    hw5_p1_jack_column()
    sol_p1_column()
    hw5_p2_jackshaft()
    sol_p2_overhang()
    sol_p2_element_mohr()
    hw5_p3_closet_rod()
    sol_p3_release_moment()
    hw5_p4_cylinder_bore()
    sol_p4_circles()
    hw5_p5_treehouse_joist()
    sol_p5_release_moment()
    print("wrote figures to", OUT)
