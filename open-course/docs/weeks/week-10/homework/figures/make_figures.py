#!/usr/bin/env python3
"""Generate the figures for Homework 9 and its solution guide.

Run from any directory:  python make_figures.py
Writes the PNG files next to this script, under the names the statement
(README.md) and the guide (homework-9-solutions.md) use. Regenerate after
any edit to the homework numbers so the figures and the text agree; every
number drawn here is computed from the constants below.

Style (the HW 1 figure conventions): black ink for geometry, gray for
dimension lines, blue for applied loads and pressures, red for results;
every arrow labeled; no titles baked into a figure.

Problem 3, the pump cylinder and its Lamé plot (hw9-p3-pump-cylinder,
sol-p3-lame), came here from the Week 11 generator when the problem moved
from Homework 10 on 2026-10-22 (issue 427). Both are drawn with italic
mathtext, the setting they were drawn with there, so they come out as they
were. The three-circle Mohr's diagram that used to be sol-p3 went to the
Week 12 generator with its problem.
"""

import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import (Circle, FancyArrowPatch, FancyBboxPatch,
                                Rectangle, Wedge)

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension and extension lines
LOAD = "#1d4ed8"     # applied loads and pressures (blue)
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

# ----------------------------------------------------------------------
# Problem data (the statement's numbers) and the answers drawn from them
# ----------------------------------------------------------------------
P1_P, P1_DI, P1_T = 1.5, 100.0, 2.0                  # MPa, mm, mm
P1_ST = P1_P * P1_DI / (2 * P1_T)                    # 37.5 MPa
P1_SL = P1_P * P1_DI / (4 * P1_T)                    # 18.75 MPa

P2_P, P2_DI = 1.0, 300.0                             # MPa, mm

P3_RI, P3_RO, P3_P = 10.0, 20.0, 40.0                # mm, mm, MPa
ITALIC_MATH = {"mathtext.default": "it"}              # Problem 3's figures

P4_SUT, P4_SY = 630.0, 530.0
P4_F, P4_D, P4_DBIG, P4_R = 50e3, 25.0, 32.0, 2.0    # N per column, mm
P4_KT, P4_Q = 1.9, 0.80
P4_KF = 1 + P4_Q * (P4_KT - 1)
P4_SIG = P4_KF * (P4_F / (math.pi * P4_D ** 2 / 4)) / 2   # sigma_a = sigma_m
P4_KA = 3.04 * P4_SUT ** -0.217
P4_SE50 = P4_KA * 1.0 * 0.85 * 0.5 * P4_SUT
P4_SE99 = 0.814 * P4_SE50

P5_SUT, P5_SE, P5_SA = 630.0, 208.0, 350.0
P5_F = 0.862
P5_A = (P5_F * P5_SUT) ** 2 / P5_SE
P5_B = -math.log10(P5_F * P5_SUT / P5_SE) / 3


def clean(ax, xlim=None, ylim=None):
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)


def arrow(ax, tail, tip, color=LOAD, lw=1.8, ms=13, z=6):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>",
                                 mutation_scale=ms, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=z))


def leader(ax, ax_xy, text_xy, text, ha="left", va="center", fs=FS - 1,
           color=INK):
    ax.annotate(text, xy=ax_xy, xytext=text_xy, color=color, ha=ha, va=va,
                fontsize=fs, zorder=7,
                arrowprops=dict(arrowstyle="-|>", color=DIM, lw=1.0,
                                mutation_scale=11))


def dim_v(ax, y0, y1, x, text, text_dx=0.08, fs=FS - 1, ha="left"):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(x + text_dx, (y0 + y1) / 2, text, color=INK, ha=ha,
            va="center", fontsize=fs, zorder=3)


def dim_h(ax, x0, x1, y, text, text_dy=-0.08, fs=FS - 1):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def pressure_arrows(ax, r0, r1, n=8, color=LOAD):
    for k in range(n):
        th = 2 * np.pi * k / n + np.pi / n
        arrow(ax, (r0 * np.cos(th), r0 * np.sin(th)),
              (r1 * np.cos(th), r1 * np.sin(th)), color=color, lw=1.3, ms=9,
              z=4)


def annulus(ax, ri, ro):
    ax.add_patch(Circle((0, 0), ro, fc=FILL, ec=INK, lw=1.6, zorder=2))
    ax.add_patch(Circle((0, 0), ri, fc="white", ec=INK, lw=1.6, zorder=3))


def ground_hatch(ax, x0, x1, y, n=8):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.6, zorder=3)
    for x in np.linspace(x0 + 0.1, x1, n):
        ax.plot([x, x - 0.18], [y, y - 0.18], color=INK, lw=1.0, zorder=3)


def plot_axes_style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)


# ----------------------------------------------------------------------
# Statement figures
# ----------------------------------------------------------------------

def hw9_p1_boiler():
    """Boiler side view with the two stress directions, and the ring
    cross-section with d_i, t and the pressure."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.4),
                                   gridspec_kw={"width_ratios": [1.25, 1]})
    ax1.add_patch(FancyBboxPatch((-1.3, -0.55), 2.6, 1.1,
                                 boxstyle="round,pad=0,rounding_size=0.28",
                                 fc=FILL, ec=INK, lw=1.6, zorder=3))
    ax1.plot([-1.55, 1.55], [0, 0], color=DIM, lw=0.8, ls=(0, (6, 3)),
             zorder=4)
    ax1.text(1.62, 0, "axis", color=DIM, ha="left", va="center",
             fontsize=FS - 2)
    arrow(ax1, (0.35, 0.80), (1.05, 0.80), color=REACT, lw=1.6, ms=12)
    ax1.text(0.70, 0.92, "$\\sigma_l$ (along the axis)", color=REACT,
             ha="center", va="bottom", fontsize=FS - 1)
    ax1.add_patch(FancyArrowPatch((-0.75, 0.64), (-0.75, 1.04),
                                  arrowstyle="-|>", mutation_scale=12,
                                  lw=1.6, color=REACT, zorder=6,
                                  connectionstyle="arc3,rad=-0.35"))
    ax1.text(-0.75, 1.14, "$\\sigma_t$\n(around the girth)", color=REACT,
             ha="center", va="bottom", fontsize=FS - 1)
    ax1.text(0, -0.80, f"p = {P1_P:g} MPa", ha="center", va="top",
             color=LOAD, fontsize=FS - 1)
    clean(ax1, (-2.1, 2.2), (-1.85, 2.0))

    ri, t = 1.0, 0.16
    annulus(ax2, ri, ri + t)
    pressure_arrows(ax2, 0.55, 0.90, n=8)
    ax2.text(0, 0.02, "p", color=LOAD, ha="center", va="center",
             fontsize=FS)
    th = np.radians(225)
    leader(ax2, (ri * np.cos(th), ri * np.sin(th)), (-1.75, -1.45),
           f"$d_i$ = {P1_DI:g} mm", ha="right")
    th = np.radians(45)
    leader(ax2, ((ri + t / 2) * np.cos(th), (ri + t / 2) * np.sin(th)),
           (1.45, 1.30), f"t = {P1_T:g} mm", ha="left")
    ax2.text(0, -1.50, "cross-section", ha="center", va="top", color=INK,
             fontsize=FS - 1)
    clean(ax2, (-2.9, 2.5), (-1.95, 1.75))
    fig.savefig(OUT / "hw9-p1-boiler.png")
    plt.close(fig)


def _tank(ax, x0, y0, w, h, lw=1.6):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h,
                                boxstyle=f"round,pad=0,rounding_size={h / 2}",
                                fc=FILL, ec=INK, lw=lw, zorder=3))


def hw9_p2_air_tank():
    """Tank side view with d_i, p and the unknown t; a second panel names
    the long seam and the two girth seams for part (d)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 3.4),
                                   gridspec_kw={"width_ratios": [1.5, 1]})
    # outer and inner outlines of the tank wall
    ax1.add_patch(FancyBboxPatch((-1.6, -0.55), 3.2, 1.1,
                                 boxstyle="round,pad=0,rounding_size=0.55",
                                 fc=FILL, ec=INK, lw=1.8, zorder=2))
    ax1.add_patch(FancyBboxPatch((-1.54, -0.49), 3.08, 0.98,
                                 boxstyle="round,pad=0,rounding_size=0.49",
                                 fc="white", ec=INK, lw=1.0, zorder=3))
    for x in (-1.2, -0.3):
        arrow(ax1, (x, 0.12), (x, 0.44), lw=1.6, ms=11)
        arrow(ax1, (x, -0.12), (x, -0.44), lw=1.6, ms=11)
    ax1.text(-0.75, 0, f"p = {P2_P:.1f} MPa", color=LOAD, ha="center",
             va="center", fontsize=FS - 1)
    ax1.add_patch(FancyArrowPatch((0.2, -0.49), (0.2, 0.49),
                                  arrowstyle="<|-|>", mutation_scale=10,
                                  lw=1.0, color=DIM, shrinkA=0, shrinkB=0,
                                  zorder=4))
    ax1.text(0.28, 0, f"$d_i$ = {P2_DI:g} mm", color=INK, ha="left",
             va="center", fontsize=FS - 1)
    leader(ax1, (-0.75, 0.53), (-1.1, 1.05), "wall thickness t (find)",
           ha="center", va="bottom")
    leader(ax1, (1.42, -0.35), (1.1, -1.05), "hemispherical end caps",
           ha="center", va="top")
    clean(ax1, (-2.1, 2.1), (-1.6, 1.45))

    # seams: one long seam along the shell, a girth seam at each cap
    _tank(ax2, -1.2, -0.35, 2.4, 0.7)
    ax2.plot([-0.85, 0.85], [0.18, 0.18], color=INK, lw=2.2,
             ls=(0, (4, 2.5)), zorder=5)
    for x in (-0.85, 0.85):
        ax2.plot([x, x], [-0.35, 0.35], color=INK, lw=2.2, ls=(0, (4, 2.5)),
                 zorder=5)
    leader(ax2, (0.1, 0.20), (0.1, 0.85), "long seam",
           ha="center", va="bottom")
    leader(ax2, (-0.85, -0.30), (-0.85, -0.85), "girth seam", ha="center",
           va="top")
    leader(ax2, (0.85, -0.30), (0.85, -0.85), "girth seam", ha="center",
           va="top")
    clean(ax2, (-1.6, 1.6), (-1.6, 1.45))
    fig.savefig(OUT / "hw9-p2-air-tank.png")
    plt.close(fig)


def hw9_p3_pump_cylinder():
    """Cross-section of the pressure-washer pump cylinder, 10 mm bore and
    20 mm outside radius, with the internal pressure on the bore."""
    with plt.rc_context(ITALIC_MATH):
        fig, ax = plt.subplots(figsize=(5.0, 3.8))
        ri, ro = 0.5, 1.0
        ax.add_patch(Circle((0, 0), ro, fc=FILL, ec=INK, lw=1.6, zorder=2))
        ax.add_patch(Circle((0, 0), ri, fc="white", ec=INK, lw=1.6, zorder=3))
        pressure_arrows(ax, 0.22, 0.44, n=8)
        ax.text(0, 0.0, "$p$", color=LOAD, ha="center", va="center",
                fontsize=FS)
        th = np.radians(45)
        leader(ax, (ri * np.cos(th), ri * np.sin(th)), (1.30, 1.10),
               "$r_i$ = 10 mm (bore)")
        th = np.radians(205)
        leader(ax, (ro * np.cos(th), ro * np.sin(th)), (-1.40, -0.95),
               "$r_o$ = 20 mm", ha="right")
        ax.text(1.30, -0.55, "$p$ = 40 MPa", color=LOAD,
                ha="left", va="center", fontsize=FS - 1)
        clean(ax, (-2.7, 2.9), (-1.35, 1.45))
        fig.savefig(OUT / "hw9-p3-pump-cylinder.png")
        plt.close(fig)


def hw9_p4_press_column():
    """Left: four-column press, front view (two columns visible). Right:
    the lower end of one column, stepping from D to d at a shoulder fillet
    above its threaded end."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 4.4),
                                   gridspec_kw={"width_ratios": [1.2, 1]})
    # base and crown
    ax1.add_patch(Rectangle((-2.15, -0.3), 4.3, 0.3, fc=FILL, ec=INK, lw=1.5,
                            zorder=3))
    ax1.add_patch(Rectangle((-2.15, 2.3), 4.3, 0.35, fc=FILL, ec=INK, lw=1.5,
                            zorder=3))
    for x in (-1.9, 1.9):
        ax1.add_patch(Rectangle((x - 0.07, 0.0), 0.14, 2.3, fc=FILL, ec=INK,
                                lw=1.3, zorder=3))
    # cylinder, ram and workpiece
    ax1.add_patch(Rectangle((-0.3, 2.65), 0.6, 0.5, fc=FILL, ec=INK, lw=1.3,
                            zorder=3))
    ax1.add_patch(Rectangle((-0.12, 1.3), 0.24, 1.0, fc=FILL, ec=INK, lw=1.3,
                            zorder=3))
    ax1.add_patch(Rectangle((-0.5, 1.1), 1.0, 0.2, fc=FILL, ec=INK, lw=1.3,
                            zorder=3))
    ax1.add_patch(Rectangle((-0.35, 0.0), 0.7, 0.45, fc="white", ec=INK,
                            lw=1.1, hatch="///", zorder=3))
    arrow(ax1, (0.3, 2.1), (0.3, 1.5), lw=2.0)
    ax1.text(0.4, 1.8, "0 to 200 kN",
             color=LOAD, ha="left", va="center", fontsize=FS - 2)
    ax1.text(0.45, 0.22, "workpiece", color=INK, ha="left", va="center",
             fontsize=FS - 1)
    leader(ax1, (-1.9, 1.6), (-2.8, 2.0), "column\n(1 of 4)", ha="center",
           va="bottom")
    ax1.text(0, -0.45, "front view",
             color=INK, ha="center", va="top", fontsize=FS - 1)
    clean(ax1, (-3.4, 2.3), (-0.9, 3.4))

    # column detail: body D, fillet, neck d, thread, base plate, nut
    Dh, dh, r = P4_DBIG / 2 / 25, P4_D / 2 / 25, P4_R / 25   # scaled
    ybody0 = 1.2
    ax2.add_patch(Rectangle((-Dh, ybody0), 2 * Dh, 1.3, fc=FILL, ec="none",
                            zorder=2))
    ax2.plot([-Dh, -Dh], [ybody0, 2.5], color=INK, lw=1.5, zorder=4)
    ax2.plot([Dh, Dh], [ybody0, 2.5], color=INK, lw=1.5, zorder=4)
    # shoulder with fillet
    th = np.linspace(np.pi / 2, np.pi, 20)
    for s in (-1, 1):
        cx, cy = s * (dh + r), ybody0 - r
        xs = cx + s * r * np.cos(th)
        ys = cy + r * np.sin(th)
        ax2.plot([s * Dh, s * (dh + r)], [ybody0, ybody0], color=INK, lw=1.5,
                 zorder=4)
        ax2.plot(xs, ys, color=INK, lw=1.5, zorder=4)
    ax2.add_patch(Rectangle((-dh, -0.3), 2 * dh, ybody0 - r + 0.3, fc=FILL,
                            ec="none", zorder=2))
    ax2.add_patch(Rectangle((-(dh + r), ybody0 - r), 2 * (dh + r), r,
                            fc=FILL, ec="none", zorder=2))
    for s in (-1, 1):
        ax2.add_patch(Wedge((s * (dh + r), ybody0 - r), r, 0, 360,
                            fc="white", ec="none", zorder=3))
    ax2.plot([-dh, -dh], [0.35, ybody0 - r], color=INK, lw=1.5, zorder=4)
    ax2.plot([dh, dh], [0.35, ybody0 - r], color=INK, lw=1.5, zorder=4)
    # threaded end as a zigzag
    yz = np.linspace(-0.3, 0.35, 12)
    for s in (-1, 1):
        xz = s * (dh - 0.03 * (np.arange(12) % 2))
        ax2.plot(xz, yz, color=INK, lw=1.2, zorder=4)
    # base plate and nut
    ax2.add_patch(Rectangle((-1.3, 0.05), 1.3 - dh - 0.02, 0.3, fc=FILL,
                            ec=INK, lw=1.3, zorder=3))
    ax2.add_patch(Rectangle((dh + 0.02, 0.05), 1.3 - dh - 0.02, 0.3,
                            fc=FILL, ec=INK, lw=1.3, zorder=3))
    ax2.add_patch(Rectangle((-0.9, -0.28), 1.8, 0.3, fc=FILL, ec=INK,
                            lw=1.3, zorder=3))
    ax2.text(-1.25, 0.2, "base", color=INK, ha="left", va="center",
             fontsize=FS - 2)
    ax2.text(0, -0.36, "nut", color=INK, ha="center", va="top",
             fontsize=FS - 2)
    # load at the top of the body
    arrow(ax2, (0, 2.55), (0, 3.05), lw=2.0)
    ax2.text(0.1, 3.0, "0 to 50 kN",
             color=LOAD, ha="left", va="center", fontsize=FS - 1)
    # dimensions
    ax2.add_patch(FancyArrowPatch((-Dh, 2.3), (Dh, 2.3), arrowstyle="<|-|>",
                                  mutation_scale=9, lw=1.0, color=DIM,
                                  shrinkA=0, shrinkB=0, zorder=5))
    ax2.text(Dh + 0.08, 2.3, f"D = {P4_DBIG:g} mm", color=INK, ha="left",
             va="center", fontsize=FS - 1)
    ax2.add_patch(FancyArrowPatch((-dh, 0.6), (dh, 0.6), arrowstyle="<|-|>",
                                  mutation_scale=9, lw=1.0, color=DIM,
                                  shrinkA=0, shrinkB=0, zorder=5))
    ax2.text(dh + 0.08, 0.6, f"d = {P4_D:g} mm", color=INK, ha="left",
             va="center", fontsize=FS - 1)
    leader(ax2, (dh + r * 0.3, ybody0 - r * 0.3), (0.95, 1.5),
           f"fillet r = {P4_R:g} mm", ha="left",
           va="bottom")
    clean(ax2, (-2.0, 2.4), (-0.9, 3.4))
    fig.savefig(OUT / "hw9-p4-press-column.png")
    plt.close(fig)


# ----------------------------------------------------------------------
# Solution-guide figures
# ----------------------------------------------------------------------

def sol_p1_wall_element():
    """Element on the boiler wall: sigma_t around the girth, sigma_l along
    the axis, no shear; the crack runs along the axis."""
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    s = 0.6
    ax.add_patch(Rectangle((-s, -s), 2 * s, 2 * s, fc=FILL, ec=INK, lw=1.6,
                           zorder=3))
    # sigma_l on the left and right faces (along the axis, x)
    arrow(ax, (s + 0.05, 0), (s + 0.55, 0), color=REACT, lw=1.6)
    arrow(ax, (-s - 0.05, 0), (-s - 0.55, 0), color=REACT, lw=1.6)
    ax.text(s + 0.62, 0, f"$\\sigma_l$ = {P1_SL:.2f} MPa", color=REACT,
            ha="left", va="center", fontsize=FS - 1)
    # sigma_t on the top and bottom faces (around the girth), longer arrows
    arrow(ax, (0, s + 0.05), (0, s + 0.95), color=REACT, lw=1.9)
    arrow(ax, (0, -s - 0.05), (0, -s - 0.95), color=REACT, lw=1.9)
    ax.text(0.1, s + 0.95, f"$\\sigma_t$ = {P1_ST:.1f} MPa", color=REACT,
            ha="left", va="center", fontsize=FS - 1)
    # crack along the axis
    ax.plot([-s + 0.08, s - 0.08], [0.02, -0.02], color=INK, lw=2.4,
            zorder=5)
    ax.text(0, -0.14, "crack", color=INK, ha="center", va="top",
            fontsize=FS - 2, zorder=5)
    arrow(ax, (-2.3, -1.25), (-1.5, -1.25), color=DIM, lw=1.0, ms=10)
    ax.text(-1.45, -1.25, "axis of the boiler", color=DIM, ha="left",
            va="center", fontsize=FS - 2)
    clean(ax, (-2.5, 2.9), (-1.7, 1.75))
    fig.savefig(OUT / "sol-p1-wall-element.png")
    plt.close(fig)


def sol_p2_free_bodies():
    """Left: half of the cylinder cut along a length l. Right: a
    hemispherical cap cut across."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.4))
    # half-cylinder: end view of the lower half ring
    ro, ri = 1.0, 0.9
    ax1.add_patch(Wedge((0, 0), ro, 180, 360, width=ro - ri, fc=FILL, ec=INK,
                        lw=1.5, zorder=3))
    for x in np.linspace(-0.6, 0.6, 5):
        arrow(ax1, (x, -0.05), (x, -0.55), lw=1.4, ms=10)
    ax1.text(0, 0.12, "$p\\,d_i\\,l$", color=LOAD,
             ha="center", va="bottom", fontsize=FS - 1)
    for s in (-1, 1):
        arrow(ax1, (s * 0.95, 0.0), (s * 0.95, 0.55), color=REACT, lw=1.8)
    ax1.text(-0.95, 0.62, "$\\sigma_t\\,t\\,l$", color=REACT, ha="center",
             va="bottom", fontsize=FS - 1)
    ax1.text(0.95, 0.62, "$\\sigma_t\\,t\\,l$", color=REACT, ha="center",
             va="bottom", fontsize=FS - 1)
    ax1.text(0, -1.25, "$p\\,d_i\\,l = 2\\,\\sigma_t\\,t\\,l$", color=INK, ha="center",
             va="top", fontsize=FS - 1)
    clean(ax1, (-1.7, 1.7), (-2.0, 1.1))

    # hemisphere: side view of a cap cut across its rim
    ax2.add_patch(Wedge((0, 0), ro, 90, 270, width=ro - ri, fc=FILL, ec=INK,
                        lw=1.5, zorder=3))
    for y in np.linspace(-0.6, 0.6, 5):
        arrow(ax2, (0.05, y), (-0.45, y), lw=1.4, ms=10)
    ax2.text(0.12, 0.0, "$p\\,\\pi r^2$", color=LOAD, ha="left",
             va="center", fontsize=FS - 1)
    for s in (-1, 1):
        arrow(ax2, (0.0, s * 0.95), (0.55, s * 0.95), color=REACT, lw=1.8)
    for s in (-1, 1):
        ax2.text(0.62, s * 0.95, "$\\sigma\\,t$ (per length)",
                 color=REACT, ha="left", va="center", fontsize=FS - 1)
    ax2.text(-0.2, -1.25, "$p\\,\\pi\\,r^2 = \\sigma\\,(2\\pi\\,r\\,t)$", color=INK,
             ha="center", va="top", fontsize=FS - 1)
    clean(ax2, (-1.7, 1.9), (-2.0, 1.2))
    fig.savefig(OUT / "sol-p2-free-bodies.png")
    plt.close(fig)


def sol_p3_lame():
    """Lamé tangential and radial stress across the pump-cylinder wall."""
    ri, ro, p = P3_RI, P3_RO, P3_P
    r = np.linspace(ri, ro, 200)
    k = p * ri**2 / (ro**2 - ri**2)
    st = k * (1 + ro**2 / r**2)
    sr = k * (1 - ro**2 / r**2)
    with plt.rc_context(ITALIC_MATH):
        fig, ax = plt.subplots(figsize=(6.4, 4.0))
        ax.plot(r, st, color=REACT, lw=2.0)
        ax.plot(r, sr, color=LOAD, lw=2.0)
        ax.axhline(0, color=DIM, lw=0.9)
        ax.text(14.2, 45, r"$\sigma_t$, tangential", color=REACT,
                fontsize=FS - 1)
        ax.text(14.2, -20, r"$\sigma_r$, radial", color=LOAD, fontsize=FS - 1)
        for x, y, lab, dx, dy, ha in [
                (ri, st[0], f"{st[0]:.1f} MPa", 0.25, 1, "left"),
                (ro, st[-1], f"{st[-1]:.1f} MPa", 0.0, 5, "right"),
                (ri, sr[0], f"−{abs(sr[0]):.0f} MPa ($= -p$)", 0.35, -4, "left"),
                (ro, sr[-1], "0 (free surface)", -0.05, -10, "right")]:
            ax.plot([x], [y], "o", color=INK, ms=5, zorder=6)
            ax.annotate(lab, (x, y), (x + dx, y + dy), color=INK,
                        fontsize=FS - 1, ha=ha)
        ax.set_xlabel("radius $r$ (mm), bore to outside")
        ax.set_ylabel("stress (MPa)")
        ax.set_xlim(9, 21)
        ax.set_ylim(-52, 78)
        ax.set_xticks([10, 15, 20])
        ax.set_yticks([-40, 0, 26.7, 66.7])
        ax.set_yticklabels(["−40", "0", "26.7", "66.7"])
        plot_axes_style(ax)
        fig.savefig(OUT / "sol-p3-lame.png")
        plt.close(fig)


def sol_p4_goodman():
    """Modified Goodman lines at 50 and 99 percent reliability, the
    first-cycle yield line, and the load line through the operating
    point (sigma_m = sigma_a, both with K_f)."""
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    ax.plot([0, P4_SUT], [P4_SE50, 0], color=INK, lw=2.0,
            label=f"Goodman, 50% reliability ($S_e$ = {P4_SE50:.0f} MPa)")
    ax.plot([0, P4_SUT], [P4_SE99, 0], color=INK, lw=1.6, ls=(0, (6, 3)),
            label=f"Goodman, 99% reliability ($S_e$ = {P4_SE99:.1f} MPa)")
    ax.plot([0, P4_SY], [P4_SY, 0], color=DIM, lw=1.4, ls=(0, (2, 2)),
            label=f"first-cycle yield ($S_y$ = {P4_SY:.0f} MPa)")
    ax.plot([0, 260], [0, 260], color=REACT, lw=1.2, ls=(0, (5, 3)),
            label="load line through the origin (slope 1)")
    ax.plot([P4_SIG], [P4_SIG], "o", color=REACT, ms=7, zorder=6)
    ax.annotate(f"({P4_SIG:.1f}, {P4_SIG:.1f}) MPa",
                xy=(P4_SIG + 6, P4_SIG - 4), xytext=(215, 8), color=REACT,
                fontsize=FS - 1, va="bottom",
                arrowprops=dict(arrowstyle="-", color=REACT, lw=0.9))
    for se in (P4_SE50, P4_SE99):
        s = 1 / (1 / se + 1 / P4_SUT)
        ax.plot([s], [s], "o", color=INK, ms=4, zorder=6)
    ax.set_xlabel("midrange stress $\\sigma_m$ (MPa)")
    ax.set_ylabel("alternating stress $\\sigma_a$ (MPa)")
    ax.set_xlim(0, 700)
    ax.set_ylim(0, 560)
    ax.set_xticks([0, 200, 400, 530, 630])
    ax.set_yticks([0, round(P4_SE99), round(P4_SE50), 530])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)
    ax.legend(loc="upper right", fontsize=FS - 2, frameon=False)
    fig.savefig(OUT / "sol-p4-goodman.png")
    plt.close(fig)


def sol_p5_sn_line():
    """S-N line from (10^3, f S_ut) to (10^6, S_e), flat beyond, with the
    operating amplitude and its life."""
    a, b = P5_A, P5_B
    s3 = P5_F * P5_SUT
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    N = np.logspace(3, 6, 50)
    ax.plot(N, a * N ** b, color=INK, lw=2.0)
    ax.plot([1e6, 3e7], [P5_SE, P5_SE], color=INK, lw=2.0)
    ax.plot([1e3], [s3], "o", color=INK, ms=5)
    ax.plot([1e6], [P5_SE], "o", color=INK, ms=5)
    ax.text(1.25e3, s3 * 1.04, f"$f\\,S_{{ut}}$ = {s3:.0f} MPa",
            color=INK, fontsize=FS - 1, va="bottom")
    ax.text(1.1e6, P5_SE * 0.92, f"$S_e$ = {P5_SE:.0f} MPa", color=INK, fontsize=FS - 1, va="top")
    Nf = (P5_SA / a) ** (1 / b)
    ax.plot([2e2, Nf], [P5_SA, P5_SA], color=REACT, lw=1.2, ls=(0, (5, 3)))
    ax.plot([Nf, Nf], [P5_SA, 120], color=REACT, lw=1.2, ls=(0, (5, 3)))
    ax.plot([Nf], [P5_SA], "o", color=REACT, ms=6)
    ax.text(3.2e2, P5_SA * 0.94, f"$\\sigma_a$ = {P5_SA:.0f} MPa",
            color=REACT, fontsize=FS - 1, va="top")
    mant, ex = f"{Nf:.1e}".split("e")
    ax.text(Nf * 1.15, 128, f"N = {mant} × $10^{int(ex)}$",
            color=REACT, fontsize=FS - 1, va="bottom", ha="left")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(2e2, 3e7)
    ax.set_ylim(110, 900)
    ticks = [150, round(P5_SE), round(P5_SA), round(s3)]
    ax.set_yticks(ticks)
    ax.yaxis.set_minor_formatter(plt.NullFormatter())
    ax.yaxis.set_major_formatter(plt.FixedFormatter([str(t) for t in ticks]))
    ax.set_xlabel("N (cycles)")
    ax.set_ylabel("fatigue strength $S_f$ (MPa)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=FS - 2)
    fig.savefig(OUT / "sol-p5-sn-line.png")
    plt.close(fig)


if __name__ == "__main__":
    hw9_p1_boiler()
    hw9_p2_air_tank()
    hw9_p3_pump_cylinder()
    hw9_p4_press_column()
    sol_p1_wall_element()
    sol_p2_free_bodies()
    sol_p3_lame()
    sol_p4_goodman()
    sol_p5_sn_line()
    print("wrote figures to", OUT)
