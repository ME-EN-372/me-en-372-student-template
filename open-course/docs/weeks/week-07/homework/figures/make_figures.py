#!/usr/bin/env python3
"""Generate the figures for Homework 6 (Week 7, static failure theories)
and its solution guide.

Run from this directory:  python make_figures.py
Outputs PNG files alongside this script, and nowhere else. Every number
drawn is computed here from the problem data, so rerun after any change to
the homework numbers and the figures and the text cannot disagree.

Statement figures:  hw6-p4-envelopes.png (both brittle envelopes, symbols
                    only, added 2026-10-13). The part figures are rendered
                    CAD, drawn by make_figures_cad.py since 2026-10-12; the
                    flat schematics this file used to draw were retired then.
Solution figures:   sol-p1-element-mohr.png, sol-p1-envelopes.png,
                    sol-p3-element-mohr.png, sol-p4-brittle-loci.png,
                    sol-p5-fbd.png, sol-p5-mohr.png

Style follows the course homework-figure conventions (see
canvas-weekly/Week 2/Homework/figures/make_figures.py): black ink for
geometry, gray for dimension lines, blue for applied loads, red for internal
loads and results; every arrow is text-labeled; labels stay clear of drawn
lines; no titles or caption sentences in the image (the caption is the
markdown text under it). Mohr's circles follow Shigley Section 3-6 and the
Lecture 17 presentation: clockwise (cw) shear is plotted above the sigma
axis, counterclockwise (ccw) below it.
"""

from math import atan2, cos, degrees, hypot, pi, radians, sin, sqrt
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent

INK = "#111827"      # geometry, primary text
DIM = "#6b7280"      # dimension/extension lines, axes
LOAD = "#1d4ed8"     # applied forces/torques (blue)
RES = "#b91c1c"      # internal loads and results (red)
FILL = "#e5e7eb"     # member fill
FILL2 = "#cbd5e1"    # second fill (supports)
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
# Problem data (the statement's numbers) and the results drawn from them
# ----------------------------------------------------------------------
SY = 220.0                 # AISI 1018 hot-rolled, Table A-20 (MPa)
SUT, SUC = 214.0, 752.0    # ASTM No. 30 gray cast iron, Table A-24 (MPa)

P1 = dict(sx=90.0, sy=-30.0, txy=40.0)

P3_F, P3_ARM_M, P3_ARM_T = 300.0, 200.0, 100.0          # N, mm, mm
P3_DO, P3_DI = 22.0, 18.0                               # mm

P4 = dict(sA=40.0, sB=-100.0)

P5_F, P5_SHAFT, P5_ARM, P5_D, P5_KT = 400.0, 150.0, 200.0, 20.0, 2.0


def principal(sx, sy, txy):
    c = (sx + sy) / 2
    r = hypot((sx - sy) / 2, txy)
    return c, r, c + r, c - r


def p3_stresses():
    m = P3_F * P3_ARM_M                    # N mm
    t = P3_F * P3_ARM_T
    i = pi * (P3_DO**4 - P3_DI**4) / 64    # mm^4
    c = P3_DO / 2
    return m * c / i, t * c / (2 * i)      # sigma, tau (MPa)


def p5_stresses():
    m = P5_F * P5_SHAFT
    t = P5_F * P5_ARM
    pd3 = pi * P5_D**3
    return 32 * m / pd3, 16 * t / pd3


# ----------------------------------------------------------------------
# Drawing helpers
# ----------------------------------------------------------------------

def clean(ax, xlim=None, ylim=None):
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)


def arrow(ax, tail, tip, color=LOAD, lw=2.0, ms=14, style="-|>", z=6):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle=style,
                                 mutation_scale=ms, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=z))


def moment_vector(ax, tail, tip, color=RES, lw=2.0):
    """Double-headed arrow: a moment vector by the right-hand rule."""
    arrow(ax, tail, tip, color=color, lw=lw, ms=14, style="-|>")
    # second head, set back along the shaft
    dx, dy = tip[0] - tail[0], tip[1] - tail[1]
    L = hypot(dx, dy)
    ux, uy = dx / L, dy / L
    back = (tip[0] - 0.13 * ux, tip[1] - 0.13 * uy)
    arrow(ax, tail, back, color=color, lw=lw, ms=14, style="-|>")


def into_page(ax, x, y, r, color=LOAD):
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.8, zorder=6))
    k = r * 0.62
    ax.plot([x - k, x + k], [y - k, y + k], color=color, lw=1.6, zorder=6)
    ax.plot([x - k, x + k], [y + k, y - k], color=color, lw=1.6, zorder=6)


def dim_h(ax, x0, x1, y, text, text_dy=-0.06, ext_y=None, fs=FS - 1):
    if ext_y is not None:
        for x in (x0, x1):
            ax.plot([x, x], [ext_y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text((x0 + x1) / 2, y + text_dy, text, color=INK, ha="center",
            va="top" if text_dy < 0 else "bottom", fontsize=fs, zorder=3)


def dim_v(ax, y0, y1, x, text, ha="left", text_dx=0.06, fs=FS - 1,
          ext_x=None):
    if ext_x is not None:
        for y in (y0, y1):
            ax.plot([ext_x, x], [y, y], color=DIM, lw=0.8, zorder=2)
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=10, lw=1.0, color=DIM,
                                 shrinkA=0, shrinkB=0, zorder=3))
    ax.text(x + (text_dx if ha == "left" else -text_dx), (y0 + y1) / 2,
            text, color=INK, ha=ha, va="center", fontsize=fs, zorder=3)


def stress_element(ax, sx, sy, txy, labels, half=0.5):
    """Square element centered at the origin, x to the right, y up.

    Normal arrows point outward for tension, inward for compression, and
    start beyond the shear arrows so the two never cross. Shear follows the
    sign of txy: on the +x face it acts in +y when txy > 0, and the other
    three faces follow from moment equilibrium.
    """
    h = half
    ax.add_patch(Rectangle((-h, -h), 2 * h, 2 * h, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    gap, ln = 0.10, 0.42
    # x faces
    for sgn in (1, -1):
        base = sgn * (h + gap)
        if sx > 0:
            arrow(ax, (base, 0), (base + sgn * ln, 0), color=LOAD)
        elif sx < 0:
            arrow(ax, (base + sgn * ln, 0), (base, 0), color=LOAD)
    # y faces
    for sgn in (1, -1):
        base = sgn * (h + gap)
        if sy > 0:
            arrow(ax, (0, base), (0, base + sgn * ln), color=LOAD)
        elif sy < 0:
            arrow(ax, (0, base + sgn * ln), (0, base), color=LOAD)
    # shear, drawn just outside each face
    s = 1 if txy > 0 else -1
    off, L = 0.05, 0.62 * h
    if txy != 0:
        arrow(ax, (h + off, -s * L), (h + off, s * L), color=LOAD, lw=1.6)
        arrow(ax, (-h - off, s * L), (-h - off, -s * L), color=LOAD, lw=1.6)
        arrow(ax, (-s * L, h + off), (s * L, h + off), color=LOAD, lw=1.6)
        arrow(ax, (s * L, -h - off), (-s * L, -h - off), color=LOAD, lw=1.6)
    for (x, y, text, ha, va) in labels:
        ax.text(x, y, text, color=LOAD, ha=ha, va=va, fontsize=FS - 1)


def mohr_axes(ax, xmin, xmax, rmax):
    ax.axhline(0, color=DIM, lw=0.9, zorder=1)
    ax.axvline(0, color=DIM, lw=0.9, zorder=1)
    ax.text(xmax, -0.06 * rmax, "σ (MPa)", ha="right", va="top", color=INK,
            fontsize=FS - 1)
    ax.text(0.02 * (xmax - xmin), 1.18 * rmax, "τ cw (MPa)", ha="left",
            va="center", color=INK, fontsize=FS - 1)
    ax.text(0.02 * (xmax - xmin), -1.18 * rmax, "τ ccw", ha="left",
            va="center", color=INK, fontsize=FS - 1)


def mohr_circle(ax, c, r, color=INK, lw=1.7, ls="-"):
    th = np.linspace(0, 2 * pi, 361)
    ax.plot(c + r * np.cos(th), r * np.sin(th), color=color, lw=lw, ls=ls,
            zorder=3)


# ----------------------------------------------------------------------
# Solution figures
# ----------------------------------------------------------------------

def sol_p1_element_mohr():
    sx, sy, txy = P1["sx"], P1["sy"], P1["txy"]
    c, r, sA, sB = principal(sx, sy, txy)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.2),
                                   gridspec_kw={"width_ratios": [1, 1.45]})
    stress_element(ax1, sx, sy, txy, [
        (1.02, -0.08, f"{sx:.0f} MPa", "right", "top"),
        (0.08, 1.02, f"{-sy:.0f} MPa\n(compression)", "left", "top"),
        (0.62, 0.52, f"{txy:.0f} MPa", "left", "bottom"),
    ])
    ax1.text(-1.05, -1.05, "x →", color=INK, fontsize=FS - 1, ha="left")
    ax1.text(-1.05, -0.85, "y ↑", color=INK, fontsize=FS - 1, ha="left")
    clean(ax1, (-1.15, 1.25), (-1.15, 1.15))

    # Mohr: the x face carries ccw shear (plotted below), the y face cw
    mohr_axes(ax2, -60, 185, r)
    mohr_circle(ax2, c, r)
    X, Y = (sx, -txy), (sy, txy)
    ax2.plot([X[0], Y[0]], [X[1], Y[1]], color=DIM, lw=1.0, zorder=2)
    for (p, lab, ha, dx, dy) in [(X, f"x ({sx:.0f}, {txy:.0f} ccw)", "left",
                                  4, -6),
                                 (Y, f"y (−{-sy:.0f}, {txy:.0f} cw)",
                                  "right", -4, 6)]:
        ax2.plot(*p, "o", color=INK, ms=5, zorder=5)
        ax2.text(p[0] + dx, p[1] + dy, lab, color=INK, ha=ha,
                 va="top" if dy < 0 else "bottom", fontsize=FS - 1)
    ax2.plot([c], [0], "o", color=INK, ms=4, zorder=5)
    ax2.text(c, -5, f"C = {c:.0f}", color=INK, ha="center", va="top",
             fontsize=FS - 1)
    for v, lab, ha, dx in [(sA, f"$σ_A$ = {sA:.1f}", "left", 3),
                           (sB, f"$σ_B$ = −{-sB:.1f}", "right", -3)]:
        ax2.plot([v], [0], "o", color=RES, ms=5, zorder=6)
        ax2.text(v + dx, 4, lab, color=RES, ha=ha, va="bottom",
                 fontsize=FS - 1)
    ax2.text(c + 0.72 * r, 0.80 * r, f"R = {r:.1f}", color=INK, ha="left",
             va="bottom", fontsize=FS - 1)
    ax2.set_xlim(-60, 185)
    ax2.set_ylim(-1.3 * r, 1.3 * r)
    ax2.set_aspect("equal")
    ax2.axis("off")
    fig.savefig(OUT / "sol-p1-element-mohr.png")
    plt.close(fig)


def sol_p1_envelopes():
    """Fourth quadrant of the sigma_A, sigma_B plane: the maximum shear
    stress hexagon, the distortion energy ellipse, and the load line."""
    sx, sy, txy = P1["sx"], P1["sy"], P1["txy"]
    _, _, sA, sB = principal(sx, sy, txy)
    svm = sqrt(sA**2 - sA * sB + sB**2)
    n_mss, n_de = SY / (sA - sB), SY / svm
    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    ax.plot([-30, 300], [0, 0], color=DIM, lw=0.9, zorder=1)
    ax.plot([0, 0], [-265, 40], color=DIM, lw=0.9, zorder=1)
    # the hexagon edges that reach this quadrant
    ax.plot([SY, SY, 0, -30], [40, 0, -SY, -SY], color=INK, lw=1.7,
            zorder=3)
    t = np.linspace(0, 2 * pi, 1441)
    u, v = sqrt(2) * SY * np.cos(t), sqrt(2 / 3) * SY * np.sin(t)
    ea, eb = (u + v) / sqrt(2), (u - v) / sqrt(2)
    keep = (ea > -30) & (eb < 40) & (eb > -265)
    ax.plot(np.where(keep, ea, np.nan), np.where(keep, eb, np.nan),
            color=INK, lw=1.7, ls=(0, (5, 3)), zorder=3)
    k = 1.15 * n_de
    ax.plot([0, k * sA], [0, k * sB], color=RES, lw=1.5, zorder=4)
    ax.plot([sA], [sB], "o", color=RES, ms=6, zorder=6)
    ax.plot([n_mss * sA], [n_mss * sB], "s", color=RES, ms=5, zorder=6)
    ax.plot([n_de * sA], [n_de * sB], "s", color=RES, ms=5, zorder=6)
    xl = 330
    for (px, py, ly, text) in [
            (sA, sB, -95, f"stress state ({sA:.1f}, −{-sB:.1f})"),
            (n_mss * sA, n_mss * sB, -140,
             f"hexagon: n = {n_mss:.2f}"),
            (n_de * sA, n_de * sB, -185,
             f"ellipse: n = {n_de:.2f}")]:
        ax.plot([px + 4, xl - 6], [py, ly], color=DIM, lw=0.8, zorder=2)
        ax.text(xl, ly, text, color=RES, ha="left", va="center",
                fontsize=FS - 1)
    ax.plot([SY + 2, xl - 6], [28, 28], color=DIM, lw=0.8, zorder=2)
    ax.text(xl, 28, "maximum shear stress", color=INK,
            ha="left", va="center", fontsize=FS - 1)
    # leader to the ellipse where it runs below the hexagon's slanted side
    i = int(np.nanargmin(np.where(keep, (ea - 60) ** 2 + (eb + 215) ** 2,
                                  np.nan)))
    ax.plot([ea[i] + 3, xl - 6], [eb[i], -240], color=DIM, lw=0.8,
            zorder=2)
    ax.text(xl, -240, "distortion energy", color=INK,
            ha="left", va="center", fontsize=FS - 1)
    ax.text(SY - 4, 6, "$S_y$", color=INK, ha="right", va="bottom",
            fontsize=FS - 1)
    ax.text(-6, -SY + 6, "$-S_y$", color=INK, ha="right", va="bottom",
            fontsize=FS - 1)
    ax.text(300, -6, "$σ_A$ (MPa)", ha="right", va="top", color=INK,
            fontsize=FS - 1)
    ax.text(6, 38, "$σ_B$ (MPa)", ha="left", va="top", color=INK,
            fontsize=FS - 1)
    ax.set_xlim(-60, 600)
    ax.set_ylim(-270, 45)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "sol-p1-envelopes.png")
    plt.close(fig)


def sol_p3_element_mohr():
    s, t = p3_stresses()
    c, r, sA, sB = principal(s, 0.0, t)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.2),
                                   gridspec_kw={"width_ratios": [1.3, 1.45]})
    stress_element(ax1, s, 0.0, t, [
        (1.08, 0.0, f"σ = {s:.1f} MPa", "left", "center"),
        (0.62, 0.52, f"τ = {t:.1f} MPa", "left", "bottom"),
    ])
    ax1.text(-1.05, -1.05, "x: along the bar", color=INK, fontsize=FS - 1,
             ha="left")
    clean(ax1, (-1.15, 2.1), (-1.15, 1.15))

    mohr_axes(ax2, -30, 165, r)
    # three-circle picture with sigma_3 = 0 between sigma_A and sigma_B
    mohr_circle(ax2, c, r)
    mohr_circle(ax2, sA / 2, sA / 2, color=DIM, lw=1.0, ls=(0, (4, 3)))
    mohr_circle(ax2, sB / 2, -sB / 2, color=DIM, lw=1.0, ls=(0, (4, 3)))
    X, Y = (s, -t), (0.0, t)
    ax2.plot([X[0], Y[0]], [X[1], Y[1]], color=DIM, lw=1.0, zorder=2)
    ax2.plot(*X, "o", color=INK, ms=5, zorder=5)
    ax2.text(X[0] + 4, X[1] - 4, f"x ({s:.0f}, {t:.0f} ccw)", color=INK,
             ha="left", va="top", fontsize=FS - 1)
    ax2.plot(*Y, "o", color=INK, ms=5, zorder=5)
    ax2.text(Y[0] - 4, Y[1] + 6, f"y (0, {t:.0f} cw)", color=INK,
             ha="right", va="bottom", fontsize=FS - 1)
    ax2.plot([c], [0], "o", color=INK, ms=4, zorder=5)
    ax2.text(c, -4, f"C = {c:.0f}", color=INK, ha="center", va="top",
             fontsize=FS - 1)
    ax2.plot([sA], [0], "o", color=RES, ms=5, zorder=6)
    ax2.text(sA + 3, 3, f"$σ_1$ = {sA:.1f}", color=RES, ha="left",
             va="bottom", fontsize=FS - 1)
    ax2.plot([sB], [0], "o", color=RES, ms=5, zorder=6)
    ax2.plot([sB, -24], [0, -22], color=DIM, lw=0.8, zorder=2)
    ax2.text(-25, -23, f"$σ_3$ = −{-sB:.1f}", color=RES, ha="right",
             va="top", fontsize=FS - 1)
    ax2.plot([0], [0], "o", color=RES, ms=4, zorder=6)
    ax2.plot([0, -24], [0, 22], color=DIM, lw=0.8, zorder=2)
    ax2.text(-25, 23, "$σ_2$ = 0", color=RES, ha="right", va="bottom",
             fontsize=FS - 1)
    ax2.plot([c], [r], "o", color=RES, ms=5, zorder=6)
    ax2.text(c + 3, r + 3, f"$τ_{{max}}$ = {r:.1f}", color=RES, ha="left",
             va="bottom", fontsize=FS - 1)
    ax2.set_xlim(-60, 168)
    ax2.set_ylim(-1.3 * r, 1.3 * r)
    ax2.set_aspect("equal")
    ax2.axis("off")
    fig.savefig(OUT / "sol-p3-element-mohr.png")
    plt.close(fig)


def sol_p4_brittle_loci():
    sA, sB = P4["sA"], P4["sB"]
    n_cm = 1 / (sA / SUT - sB / SUC)
    n_mm = 1 / ((SUC - SUT) * sA / (SUC * SUT) - sB / SUC)
    fig, ax = plt.subplots(figsize=(7.6, 5.6))
    ax.axhline(0, color=DIM, lw=0.9)
    ax.axvline(0, color=DIM, lw=0.9)
    ax.plot([SUT, 0], [0, -SUC], color=INK, lw=1.8)
    ax.plot([SUT, SUT], [0, -SUT], color=INK, lw=1.8, ls=(0, (5, 3)))
    ax.plot([SUT, 0], [-SUT, -SUC], color=INK, lw=1.8, ls=(0, (5, 3)))
    ax.plot([0, 300], [0, -300], color=DIM, lw=0.9, ls=(0, (1, 3)))
    ax.plot([n_cm * sA * 1.25, 0.9 * n_mm * sA * 1.6],
            [n_cm * sB * 1.25, n_mm * sB * 1.6], alpha=0)
    ax.plot([0, 1.12 * n_mm * sA], [0, 1.12 * n_mm * sB], color=RES,
            lw=1.6)
    ax.plot([sA], [sB], "o", color=RES, ms=6, zorder=6)
    ax.plot([n_cm * sA], [n_cm * sB], "s", color=RES, ms=5, zorder=6)
    ax.plot([n_mm * sA], [n_mm * sB], "s", color=RES, ms=5, zorder=6)
    ax.plot([SUT], [0], "o", color=INK, ms=4)
    ax.plot([0], [-SUC], "o", color=INK, ms=4)
    ax.plot([0], [-SUT], "o", color=INK, ms=4)
    ax.plot([SUT], [-SUT], "o", color=INK, ms=4)
    xl = 330
    for (px, py, ly, text, col) in [
            (sA, sB, -100, f"stress state ({sA:.0f}, −{-sB:.0f})", RES),
            (n_cm * sA, n_cm * sB, -330,
             f"Coulomb-Mohr: n = {n_cm:.2f}", RES),
            (n_mm * sA, n_mm * sB, -410,
             f"modified Mohr: n = {n_mm:.2f}", RES),
            (SUT, -SUT, -230, "pure torsion, $σ_B = -σ_A$", INK),
            (0.6 * SUT, -SUC + 0.6 * (SUC - SUT) - 40, -560,
             "modified Mohr", INK),
            (0.25 * SUT, -0.75 * SUC, -650, "Coulomb-Mohr", INK)]:
        ax.plot([px + 4, xl - 6], [py, ly], color=DIM, lw=0.8, zorder=2)
        ax.text(xl, ly, text, color=col, ha="left", va="center",
                fontsize=FS - 1)
    ax.text(SUT, 22, f"$S_{{ut}}$ = {SUT:.0f}", color=INK, fontsize=FS - 1,
            ha="center", va="bottom")
    ax.text(-12, -SUC, f"$-S_{{uc}}$ = −{SUC:.0f}", color=INK,
            fontsize=FS - 1, ha="right", va="center")
    ax.text(-12, -SUT, f"$-S_{{ut}}$ = −{SUT:.0f}", color=INK,
            fontsize=FS - 1, ha="right", va="center")
    ax.text(630, -12, "$σ_A$ (MPa)", ha="right", va="top", color=INK,
            fontsize=FS - 1)
    ax.text(-12, 66, "$σ_B$ (MPa)", ha="right", va="top", color=INK,
            fontsize=FS - 1)
    ax.set_xlim(-190, 640)
    ax.set_ylim(-830, 70)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "sol-p4-brittle-loci.png")
    plt.close(fig)


def hw6_p4_envelopes():
    """Statement figure for Problem 4: both brittle envelopes, symbols only.

    Drawn at gray iron's own strength ratio (S_uc/S_ut = 752/214) so the
    shape is the one the problem uses, but labeled with symbols and no
    numbers, no stress state and no load line: those are the student's to
    add in part (d). The torsion line marks where modified Mohr changes
    branch, which is what part (c) asks the student to check.
    """
    ut, uc = 1.0, SUC / SUT
    cm_col, mm_col = "#6b4fa0", "#b4533a"   # the L19 flowchart's colors
    fig, ax = plt.subplots(figsize=(7.4, 6.4))
    ax.plot([-uc - 0.3, 1.7], [0, 0], color=DIM, lw=0.9, zorder=1)
    ax.plot([0, 0], [-uc - 0.3, 1.7], color=DIM, lw=0.9, zorder=1)
    # pure torsion, sigma_B = -sigma_A, across quadrants 2 and 4
    t = 1.45
    ax.plot([-t, t], [t, -t], color=DIM, lw=1.0, ls=(0, (2, 3)), zorder=2)
    # Coulomb-Mohr: square corners in quadrants 1 and 3, straight lines
    # between the strengths in quadrants 2 and 4
    cm = [(ut, 0), (ut, ut), (0, ut), (-uc, 0), (-uc, -uc), (0, -uc),
          (ut, 0)]
    ax.plot(*zip(*cm), color=cm_col, lw=2.2, zorder=4)
    # modified Mohr: holds sigma_A = S_ut out to the torsion line, then
    # slopes to -S_uc (and the mirror image in quadrant 2)
    mm = [(ut, 0), (ut, -ut), (0, -uc)]
    ax.plot(*zip(*mm), color=mm_col, lw=2.4, ls=(0, (6, 3)), zorder=5)
    mm2 = [(0, ut), (-ut, ut), (-uc, 0)]
    ax.plot(*zip(*mm2), color=mm_col, lw=2.4, ls=(0, (6, 3)), zorder=5)
    ax.plot([ut], [-ut], "o", color=mm_col, ms=6, zorder=6)
    # strengths on the axes
    ax.text(ut + 0.05, 0.07, "$S_{ut}$", color=INK, ha="left", va="bottom",
            fontsize=FS + 1)
    ax.text(0.07, ut + 0.05, "$S_{ut}$", color=INK, ha="left", va="bottom",
            fontsize=FS + 1)
    ax.text(-uc - 0.06, 0.08, "$-S_{uc}$", color=INK, ha="right",
            va="bottom", fontsize=FS + 1)
    ax.text(0.08, -uc - 0.05, "$-S_{uc}$", color=INK, ha="left", va="top",
            fontsize=FS + 1)
    ax.text(1.76, 0, "$\\sigma_A$", color=INK, ha="left", va="center",
            fontsize=FS + 3)
    ax.text(-0.08, 1.75, "$\\sigma_B$", color=INK, ha="right", va="top",
            fontsize=FS + 3)
    # labels with plain leader lines, off to the right of quadrant 4
    xl = 2.15
    leaders = [
        ((ut, -0.5 * ut), -0.55,
         "modified Mohr, vertical branch:\n$n = S_{ut}/\\sigma_A$ while $|\\sigma_B/\\sigma_A| \\leq 1$",
         mm_col),
        ((0.5 * ut, -0.5 * (ut + uc)), -1.75,
         "modified Mohr, sloped branch:\nwhile $|\\sigma_B/\\sigma_A| > 1$", mm_col),
        ((0.3 * ut, -0.7 * uc), -2.75, "Coulomb-Mohr", cm_col),
        ((1.25, -1.25), -1.12, "pure torsion, $\\sigma_B = -\\sigma_A$",
         DIM),
    ]
    for (px, py), ly, text, col in leaders:
        ax.plot([px + 0.03, xl - 0.06], [py, ly], color=DIM, lw=0.8,
                zorder=3)
        ax.text(xl, ly, text, color=col, ha="left", va="center",
                fontsize=FS, linespacing=1.4)
    ax.set_xlim(-uc - 0.75, 4.55)
    ax.set_ylim(-uc - 0.4, 1.9)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "hw6-p4-envelopes.png")
    plt.close(fig)


def sol_p5_fbd():
    """The crank cut at the boss: the pedal force, and the internal bending
    moment, torque and shear force at the cut, as vectors in the plan view."""
    M = P5_F * P5_SHAFT / 1000
    T = P5_F * P5_ARM / 1000
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    w = 0.10
    ax.add_patch(Rectangle((0, -w / 2), 1.5, w, fc=FILL, ec=INK, lw=1.4,
                           zorder=3))
    ax.add_patch(Rectangle((1.5 - w / 2, -w / 2), w, 2.0 + w / 2, fc=FILL,
                           ec=INK, lw=1.4, zorder=3))
    ax.plot([0, 0], [-0.16, 0.16], color=INK, lw=1.2, ls=(0, (3, 2)),
            zorder=4)
    ax.text(0.10, -0.12, "cut at the boss", color=INK, ha="left", va="top",
            fontsize=FS - 1)
    into_page(ax, 1.5, 2.0, 0.14)
    ax.text(1.5, 2.2, f"F = {P5_F:.0f} N", color=LOAD, ha="center",
            va="bottom", fontsize=FS - 1)
    # internal loads on the cut face (the crank side), right-hand rule
    moment_vector(ax, (-0.95, 0), (-0.08, 0))
    ax.text(-0.95, 0.12, f"T = {T:.0f} N·m",
            color=RES, ha="left", va="bottom", fontsize=FS - 1)
    moment_vector(ax, (0, 0), (0, -0.95))
    ax.text(-0.08, -0.95, f"M = {M:.0f} N·m", color=RES,
            ha="right", va="center", fontsize=FS - 1)
    ax.add_patch(Circle((-0.55, -0.40), 0.09, fc="white", ec=RES, lw=1.6,
                        zorder=6))
    ax.plot([-0.55], [-0.40], "o", color=RES, ms=3, zorder=7)
    ax.text(-0.69, -0.40, f"V = {P5_F:.0f} N",
            color=RES, ha="right", va="center", fontsize=FS - 1)
    dim_h(ax, 0, 1.5, -1.35, "150 mm (bending arm)",
          text_dy=-0.06, ext_y=-0.12)
    dim_v(ax, 0, 2.0, 2.2, "200 mm\n(torsion arm)",
          ext_x=1.62)
    for i, lab in enumerate(("x: along the shaft", "y: along the arm",
                             "z: out of the page")):
        ax.text(-1.55, 2.0 - 0.17 * i, lab, color=INK, ha="left", va="top",
                fontsize=FS - 1)
    clean(ax, (-1.9, 3.6), (-1.85, 2.45))
    fig.savefig(OUT / "sol-p5-fbd.png")
    plt.close(fig)


def sol_p5_mohr():
    s, t = p5_stresses()
    c0, r0, a0, b0 = principal(s, 0.0, t)
    c1, r1, a1, b1 = principal(P5_KT * s, 0.0, P5_KT * t)
    fig, ax = plt.subplots(figsize=(8.4, 5.0))
    mohr_axes(ax, -80, 260, r1)
    mohr_circle(ax, c0, r0, color=INK)
    mohr_circle(ax, c1, r1, color=RES, ls=(0, (5, 3)))
    for (v, lab, col, ha, dy) in [
            (a0, f"{a0:.1f}", INK, "left", -6),
            (a1, f"{a1:.1f}", RES, "left", 6),
            (b1, f"−{-b1:.1f}", RES, "right", 6)]:
        ax.plot([v], [0], "o", color=col, ms=5, zorder=6)
        ax.text(v + (3 if ha == "left" else -3), dy, lab, color=col, ha=ha,
                va="top" if dy < 0 else "bottom", fontsize=FS - 1)
    ax.plot([b0], [0], "o", color=INK, ms=5, zorder=6)
    ax.plot([b0, -68], [0, -62], color=DIM, lw=0.8, zorder=2)
    ax.text(-70, -64, f"−{-b0:.1f}", color=INK, ha="right", va="top",
            fontsize=FS - 1)
    xl = 250
    for (px, py, ly, text, col) in [
            (c0 + r0 * cos(radians(40)), r0 * sin(radians(40)), 95,
             "nominal (steel)", INK),
            (c1 + r1 * cos(radians(25)), r1 * sin(radians(25)), 40,
             f"× $K_t$ = {P5_KT:.1f} (gray iron)", RES)]:
        ax.plot([px + 2, xl - 4], [py, ly], color=DIM, lw=0.8, zorder=2)
        ax.text(xl, ly, text, color=col, ha="left", va="center",
                fontsize=FS - 1)
    ax.set_xlim(-110, 470)
    ax.set_ylim(-1.3 * r1, 1.3 * r1)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "sol-p5-mohr.png")
    plt.close(fig)


if __name__ == "__main__":
    hw6_p4_envelopes()
    sol_p1_element_mohr()
    sol_p1_envelopes()
    sol_p3_element_mohr()
    sol_p4_brittle_loci()
    sol_p5_fbd()
    sol_p5_mohr()
    print("wrote figures to", OUT)
