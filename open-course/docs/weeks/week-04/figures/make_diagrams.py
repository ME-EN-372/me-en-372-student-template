#!/usr/bin/env python3
"""Diagrams for Week 4: where each stress peaks on a round section, stress
elements, three-circle Mohr's diagrams, and the figures in the Homework 3 key.

Run from this directory:  python make_diagrams.py
Outputs PNG files beside this script. Every value drawn is computed here from
the givens on the pages, so a figure cannot disagree with its page.

Mohr's circles follow the course convention (Shigley Section 3-6): shear that
turns the element clockwise is plotted up, so the x-face point is drawn at
(sigma_x, -tau_xy) and the y-face point at (sigma_y, +tau_xy). Black ink for
geometry, gray for construction lines, blue for applied loads, red for
results. No sentences are drawn into the images; captions live on the pages.
"""

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

OUT = Path(__file__).resolve().parent

INK = "#111827"
DIM = "#6b7280"
LOAD = "#1d4ed8"
REACT = "#b91c1c"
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


# ---------------------------------------------------------------- numbers
def principal(sx, sy, txy, sz=0.0):
    """In-plane stresses plus a third direction with no shear, whose normal
    stress sz is principal (zero at a free surface): returns C, R and the
    three principal stresses ordered s1 >= s2 >= s3."""
    C = (sx + sy) / 2
    R = math.hypot((sx - sy) / 2, txy)
    s = sorted([C + R, C - R, sz], reverse=True)
    return C, R, s


def num(v, fmt=".1f"):
    if abs(v) < 1e-12:
        return "0"
    text = format(v, fmt)
    if text in ("-0.0", "-0"):
        text = text[1:]
    return text.replace("-", "−")


# ---------------------------------------------------------------- drawing
def clean(ax, xlim=None, ylim=None):
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)


def arrow(ax, tail, tip, color=INK, lw=1.8, ms=13, z=6):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", mutation_scale=ms,
                                 lw=lw, color=color, shrinkA=0, shrinkB=0,
                                 zorder=z))


def element(ax, sx=None, sy=None, txy=None, sx_out=True, sy_out=True,
            tau_pos=True, names=("x", "y"), s=1.0):
    """Square plane-stress element centered at the origin, side s. sx, sy and
    txy are label strings (None leaves the arrow out). tau_pos follows the
    notation page: positive shear acts in +y on the +x face."""
    h = s / 2
    ax.add_patch(Polygon([(-h, -h), (h, -h), (h, h), (-h, h)], closed=True,
                         fc=FILL, ec=INK, lw=1.4, zorder=4))
    a0, a1 = 0.18 * s, 0.73 * s
    if sx is not None:
        if sx_out:
            arrow(ax, (h + a0, 0), (h + a1, 0))
            arrow(ax, (-h - a0, 0), (-h - a1, 0))
        else:
            arrow(ax, (h + a1, 0), (h + a0, 0))
            arrow(ax, (-h - a1, 0), (-h - a0, 0))
        ax.text(h + a1 + 0.08 * s, 0.12 * s, sx, ha="left", va="bottom",
                fontsize=FS - 1)
    if sy is not None:
        if sy_out:
            arrow(ax, (0, h + a0), (0, h + a1))
            arrow(ax, (0, -h - a0), (0, -h - a1))
        else:
            arrow(ax, (0, h + a1), (0, h + a0))
            arrow(ax, (0, -h - a1), (0, -h - a0))
        ax.text(0.1 * s, h + a1 + 0.02 * s, sy, ha="left", va="bottom",
                fontsize=FS - 1)
    if txy is not None:
        g, e = 1.25 * h, 0.75 * h
        sgn = 1 if tau_pos else -1
        arrow(ax, (g, -sgn * e), (g, sgn * e))
        arrow(ax, (-g, sgn * e), (-g, -sgn * e))
        arrow(ax, (-sgn * e, g), (sgn * e, g))
        arrow(ax, (sgn * e, -g), (-sgn * e, -g))
        ax.text(g + 0.06 * s, -0.55 * s, txy, ha="left", va="top",
                fontsize=FS - 1)
    # axis triad
    x0, y0 = -1.45 * s, -1.35 * s
    for dx, dy, name in ((0.42 * s, 0, names[0]), (0, 0.42 * s, names[1])):
        ax.add_patch(FancyArrowPatch((x0, y0), (x0 + dx, y0 + dy),
                                     arrowstyle="-|>", mutation_scale=10,
                                     lw=1.0, color=DIM, zorder=5))
        ax.text(x0 + dx + (0.05 * s if dx else 0), y0 + dy + (0.05 * s if dy else 0),
                name, color=DIM, fontsize=FS - 2,
                ha="left" if dx else "center", va="center" if dx else "bottom")
    clean(ax, (-1.75 * s, 2.6 * s), (-1.7 * s, 1.75 * s))


def mohr3(ax, sx, sy, txy, unit="MPa", show_xy=True, title=None, sz=0.0):
    """Three Mohr's circles for a point whose third direction carries no
    shear, with normal stress sz there (zero at a free surface), in the
    clockwise-up convention. The in-plane circle is solid
    black; the other two are dashed gray; the top of the largest circle is
    the absolute maximum shear, in red. The values are listed beside the
    circles."""
    C, R, (s1, s2, s3) = principal(sx, sy, txy, sz)
    big_c, big_r = (s1 + s3) / 2, (s1 - s3) / 2
    span = max(s1 - s3, 1e-9)
    th = np.linspace(0, 2 * np.pi, 400)
    for a, b in [(s1, s2), (s2, s3), (s1, s3)]:
        c, r = (a + b) / 2, (a - b) / 2
        inplane = abs(c - C) < 1e-9 and abs(r - R) < 1e-9
        if r < 1e-9:
            continue
        ax.plot(c + r * np.cos(th), r * np.sin(th),
                color=INK if inplane else DIM, lw=1.6 if inplane else 1.2,
                ls="-" if inplane else (0, (5, 3)), zorder=3)
    if R < 1e-9:
        ax.plot([C], [0], "o", color=INK, ms=8, zorder=5)
    lo, right = min(s3, 0) - 0.12 * span, max(s1, 0)
    hi = right + 0.95 * span
    ax.plot([lo, right + 0.2 * span], [0, 0], color=DIM, lw=0.9, zorder=1)
    ax.plot([0, 0], [-0.58 * span, 0.62 * span], color=DIM, lw=0.9, zorder=1)
    ax.text(right + 0.2 * span, -0.03 * span, "σ", ha="left", va="center",
            color=INK, fontsize=FS)
    ax.text(0.02 * span, 0.62 * span, "τ, cw up", ha="left", va="bottom",
            color=INK, fontsize=FS - 1)
    if show_xy and R > 1e-9:
        xp, yp = (sx, -txy), (sy, txy)
        ax.plot([xp[0], yp[0]], [xp[1], yp[1]], color=DIM, lw=1.0, zorder=2)
        for (px, py), name in ((xp, "x"), (yp, "y")):
            ax.plot(px, py, "o", color=INK, ms=4.5, zorder=5)
            left = px < C or (abs(px - C) < 1e-9 and name == "y")
            dx = -0.035 * span if left else 0.035 * span
            dy = 0.04 * span if py >= 0 else -0.04 * span
            ax.text(px + dx, py + dy, name, ha="right" if left else "left",
                    va="bottom" if py >= 0 else "top", fontsize=FS - 1,
                    color=INK, zorder=6)
    # principal points with short labels
    for v in (s1, s2, s3):
        ax.plot(v, 0, "o", color=REACT, ms=5, zorder=6)
    ax.text(s1 + 0.02 * span, -0.03 * span, "$σ_1$", ha="left", va="top",
            color=REACT, fontsize=FS - 1, zorder=7)
    ax.text(s3 - 0.02 * span, -0.03 * span, "$σ_3$", ha="right", va="top",
            color=REACT, fontsize=FS - 1, zorder=7)
    if s2 - s3 < 0.2 * span:
        ax.text(s2 + 0.02 * span, 0.03 * span, "$σ_2$", ha="left",
                va="bottom", color=REACT, fontsize=FS - 1, zorder=7)
    elif s1 - s2 < 0.2 * span:
        ax.text(s2 - 0.02 * span, 0.03 * span, "$σ_2$", ha="right",
                va="bottom", color=REACT, fontsize=FS - 1, zorder=7)
    else:
        ax.text(s2, -0.03 * span, "$σ_2$", ha="center", va="top",
                color=REACT, fontsize=FS - 1, zorder=7)
    ax.plot(big_c, big_r, "o", color=REACT, ms=5, zorder=6)
    ax.plot([big_c, big_c], [0, big_r], color=REACT, lw=0.9, ls=(0, (2, 2)),
            zorder=4)
    ax.text(big_c, big_r + 0.03 * span, "$τ_{max}$", ha="center",
            va="bottom", color=REACT, fontsize=FS - 1, zorder=7)
    lines = [f"$σ_1$ = {num(s1)}", f"$σ_2$ = {num(s2)}", f"$σ_3$ = {num(s3)}",
             f"$τ_{{max}}$ = {num(big_r)}"]
    if big_r - R > 1e-6 and R > 1e-9:
        lines.append(f"in-plane R = {num(R)}")
    ax.text(right + 0.42 * span, 0.5 * span, "\n".join(lines) + f"\n({unit})",
            ha="left", va="top", color=REACT, fontsize=FS - 1,
            linespacing=1.5)
    if title:
        ax.text((lo + hi) / 2, 0.78 * span, title, ha="center", va="bottom",
                fontsize=FS, color=INK)
    ax.set_xlim(lo, hi)
    ax.set_ylim(-0.62 * span, 0.9 * span)
    ax.set_aspect("equal")
    ax.axis("off")
    return C, R, (s1, s2, s3)


def element_and_mohr(name, sx, sy, txy, labels, names=("x", "y"),
                     sx_out=True, sy_out=True, tau_pos=True, title=None,
                     size=(10.5, 4.0)):
    fig = plt.figure(figsize=size)
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.9])
    ax1, ax2 = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
    element(ax1, *labels, sx_out=sx_out, sy_out=sy_out, tau_pos=tau_pos,
            names=names)
    mohr3(ax2, sx, sy, txy, title=title)
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)
    print("wrote", name)


def two_mohr(name, cases, size=(12.5, 4.0)):
    fig, axs = plt.subplots(1, 2, figsize=size)
    for ax, (sx, sy, txy, title) in zip(axs, cases):
        mohr3(ax, sx, sy, txy, title=title)
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)
    print("wrote", name)


# ---------------------------------------------------------------- L8
def section_map():
    """Where each stress peaks on a solid round section carrying M (bending
    about the horizontal axis, bottom in tension), T and V (vertical)."""
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.9))
    titles = ["bending, M", "torsion, T", "transverse shear, V"]
    for ax, t in zip(axs, titles):
        ax.add_patch(Circle((0, 0), 1.0, fc=FILL, ec=INK, lw=1.4, zorder=2))
        ax.plot([-1.25, 1.25], [0, 0], color=DIM, lw=0.9, ls=(0, (5, 3)),
                zorder=3)
        ax.plot(0, -1.0, "o", color=REACT, ms=6, zorder=6)
        ax.plot(1.0, 0, "o", color=REACT, ms=6, zorder=6)
        ax.text(0.08, -1.1, "A", color=REACT, ha="left", va="top", fontsize=FS)
        ax.text(1.08, 0.08, "B", color=REACT, ha="left", va="bottom",
                fontsize=FS)
        ax.text(0.2, 1.55, t, ha="center", va="bottom", fontsize=FS)
    # bending: linear profile to the right, tension at the bottom
    ax = axs[0]
    x0 = 1.75
    ax.plot([x0, x0], [-1, 1], color=INK, lw=1.0)
    for z in np.linspace(-1, 1, 9):
        L = -0.75 * z
        if abs(L) > 0.02:
            arrow(ax, (x0, z), (x0 + L, z), color=INK, lw=1.2, ms=8)
    ax.plot([x0 + 0.75, x0 - 0.75], [-1, 1], color=INK, lw=1.0)
    ax.text(x0 + 0.8, -1.0, "tension", ha="left", va="center", fontsize=FS - 1)
    ax.text(x0 - 0.8, 1.0, "compression", ha="right", va="center",
            fontsize=FS - 2)
    clean(ax, (-1.4, 3.3), (-1.6, 1.9))
    # torsion: tangential arrows around the surface, constant magnitude
    ax = axs[1]
    for k in range(8):
        a = np.radians(22.5 + 45 * k)
        p = np.array([np.cos(a), np.sin(a)])
        tvec = np.array([-np.sin(a), np.cos(a)])
        arrow(ax, tuple(p * 1.12 - 0.28 * tvec), tuple(p * 1.12 + 0.28 * tvec),
              color=INK, lw=1.2, ms=8)
    clean(ax, (-1.6, 2.0), (-1.6, 1.9))
    # transverse shear: parabola, largest on the neutral axis
    ax = axs[2]
    x0 = 1.75
    ax.plot([x0, x0], [-1, 1], color=INK, lw=1.0)
    zz = np.linspace(-1, 1, 60)
    ax.plot(x0 + 0.75 * (1 - zz ** 2), zz, color=INK, lw=1.0)
    for z in np.linspace(-0.75, 0.75, 7):
        L = 0.75 * (1 - z ** 2)
        arrow(ax, (x0, z), (x0 + L, z), color=INK, lw=1.2, ms=8)
    ax.text(x0 + 0.8, 0.12, "largest", ha="left", va="bottom", fontsize=FS - 1)
    ax.text(x0 + 0.1, -1.08, "zero", ha="left", va="top", fontsize=FS - 1)
    clean(ax, (-1.4, 3.3), (-1.6, 1.9))
    fig.savefig(OUT / "l8-section-map.png")
    plt.close(fig)
    print("wrote l8-section-map")


def gokart():
    d, M, T = 25.0, 150e3, 100e3
    sx = 32 * M / (math.pi * d ** 3)
    t = 16 * T / (math.pi * d ** 3)
    element_and_mohr("l8-ex1-gokart-mohr", sx, 0.0, t,
                     (f"$σ_x$ = {num(sx)} MPa", None, f"$τ_{{xy}}$ = {num(t)} MPa"),
                     title="point A")


def tank():
    p, r, t = 1.2, 150.0, 1.8
    hoop, axial = p * r / t, p * r / (2 * t)
    # G2's rosette is turned 30 degrees from the tank's axis: the same state
    # in turned axes (stress transformation, Shigley Section 3-6).
    c2, s2 = math.cos(math.radians(60)), math.sin(math.radians(60))
    g2 = ((axial + hoop) / 2 + (axial - hoop) / 2 * c2,
          (axial + hoop) / 2 - (axial - hoop) / 2 * c2,
          -(axial - hoop) / 2 * s2)
    two_mohr("l8-ex2-tank-mohr", [(axial, hoop, 0.0, "gauge G1"),
                                  (*g2, "gauge G2, turned 30°")])


# ---------------------------------------------------------------- L9
def washer():
    m, g, a, d, P, n = 40.0, 9.81, 180.0, 25.0, 400.0, 50.0
    T = P / (2 * math.pi * n / 60) * 1e3          # N mm
    M = m * g * a                                  # N mm
    sx = 32 * M / (math.pi * d ** 3)
    t = 16 * T / (math.pi * d ** 3)
    element_and_mohr("l9-ex1-washer-mohr", sx, 0.0, t,
                     (f"$σ_x$ = {num(sx)} MPa", None, f"$τ_{{xy}}$ = {num(t)} MPa"),
                     title="point A")


def pump():
    d, Fa, Fr, s, T = 20.0, 2500.0, 500.0, 60.0, 25e3
    A = math.pi * d ** 2 / 4
    sb = 32 * Fr * s / (math.pi * d ** 3)
    t = 16 * T / (math.pi * d ** 3)
    two_mohr("l9-ex2-pump-mohr", [(Fa / A + sb, 0.0, t, "top"),
                                  (Fa / A - sb, 0.0, t, "bottom")])


# ---------------------------------------------------------------- L10
def actuator():
    """Bore of the rotary actuator's barrel: x along the barrel, y around it,
    z normal to the bore surface (toward the axis), where the oil pressure
    gives sigma_z = -p with no shear."""
    p, T, do, di = 21.0, 4.0e6, 105.0, 85.0
    ro, ri = do / 2, di / 2
    sy = p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)
    sx = p * ri ** 2 / (ro ** 2 - ri ** 2)
    t = T * ri / (math.pi / 32 * (do ** 4 - di ** 4))
    fig = plt.figure(figsize=(10.5, 4.0))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.9])
    ax1, ax2 = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
    element(ax1, f"$σ_x$ = {num(sx)} MPa", f"$σ_y$ = {num(sy)} MPa",
            f"$τ_{{xy}}$ = {num(t)} MPa")
    ax1.plot(0, 0, "o", ms=15, mfc="white", mec=INK, mew=1.3, zorder=6)
    ax1.plot(0, 0, "x", ms=8, mec=INK, mew=1.5, zorder=7)
    ax1.plot([-0.09, -0.78], [0.09, 0.98], color=INK, lw=0.9, zorder=5)
    ax1.text(-0.8, 1.0, f"$σ_z$ = {num(-p)} MPa", ha="right", va="bottom",
             fontsize=FS - 1, zorder=7)
    mohr3(ax2, sx, sy, t, sz=-p, title="point A, on the bore")
    fig.savefig(OUT / "l10-ex1-actuator-mohr.png")
    plt.close(fig)
    print("wrote l10-ex1-actuator-mohr")


def sprocket():
    d, F, rp, s = 25.0, 6000.0, 35.0, 15.0
    A = math.pi * d ** 2 / 4
    sb = 32 * F * s / (math.pi * d ** 3)
    tT = 16 * F * rp / (math.pi * d ** 3)
    tV = 4 * F / (3 * A)
    two_mohr("l10-ex2-sprocket-mohr", [(sb, 0.0, tT, "point A"),
                                       (0.0, 0.0, tT + tV, "point B")])


# ---------------------------------------------------------------- key
def key_p1():
    d, Tn, a, s = 18.0, 140e3, 200.0, 200.0
    F = Tn / a
    sx = 32 * F * s / (math.pi * d ** 3)
    t = 16 * Tn / (math.pi * d ** 3)
    two_mohr("key-p1-mohr", [(sx, 0.0, t, "one hand, top of the stem"),
                             (0.0, 0.0, t, "two hands")])


def key_p2():
    do, di, T, Fa = 40.0, 32.0, 300e3, 4000.0
    A = math.pi * (do ** 2 - di ** 2) / 4
    J = math.pi * (do ** 4 - di ** 4) / 32
    sx, t = Fa / A, T * (do / 2) / J
    C, R, _ = principal(sx, 0.0, t)
    sA, sB = C + R, C - R
    phi = math.degrees(0.5 * math.atan2(2 * t, sx))
    th = np.linspace(0, 360, 721)
    sth = (sA + sB) - 2 * (sA - sB) * np.cos(np.radians(2 * th))
    fig, ax = plt.subplots(figsize=(8.2, 3.8))
    ax.plot(th, sth, color=INK, lw=1.8)
    ax.axhline(0, color=DIM, lw=0.8)
    ax.axhline(sA, color=DIM, lw=0.9, ls=(0, (5, 3)))
    ax.text(362, sA, f"$σ_A$ = {num(sA)}", ha="left", va="center",
            fontsize=FS - 1, color=DIM)
    pk, mn = 3 * sA - sB, 3 * sB - sA
    for x in (90, 270):
        ax.plot(x, pk, "o", color=REACT, ms=6)
    ax.text(90, pk + 8, f"{num(pk)}", ha="center", va="bottom", color=REACT,
            fontsize=FS - 1)
    ax.text(270, pk + 8, f"{num(pk)}", ha="center", va="bottom", color=REACT,
            fontsize=FS - 1)
    for x in (0, 180, 360):
        ax.plot(x, mn, "o", color=INK, ms=5)
    ax.text(180, mn - 8, f"{num(mn)}", ha="center", va="top", color=INK,
            fontsize=FS - 1)
    ax.set_xlim(0, 360)
    ax.set_ylim(mn - 45, pk + 40)
    ax.set_xticks([0, 90, 180, 270, 360])
    ax.set_xlabel(f"angle around the hole from the $σ_A$ direction (degrees)")
    ax.set_ylabel("tangential stress at the edge (MPa)")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    fig.savefig(OUT / "key-p2-hole.png")
    plt.close(fig)
    print("wrote key-p2-hole", round(phi, 2))


def key_p3_section():
    """Base section of the sign post seen from above: wind along +y, the
    windward face W in tension, the leeward face L, the sides S."""
    do, di, h, e, F = 60.0, 52.0, 2.5, 1.2, 450.0
    A = math.pi * (do ** 2 - di ** 2) / 4
    I = math.pi * (do ** 4 - di ** 4) / 64
    J = 2 * I
    M, T = F * h * 1e3, F * e * 1e3
    sx = M * (do / 2) / I
    tT = T * (do / 2) / J
    fig = plt.figure(figsize=(11.5, 4.3))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.7])
    ax, axm = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
    ax.add_patch(Circle((0, 0), 1.0, fc=FILL, ec=INK, lw=1.4, zorder=2))
    ax.add_patch(Circle((0, 0), 52 / 60, fc="white", ec=INK, lw=1.2, zorder=3))
    for k in range(3):
        arrow(ax, (-0.55 + 0.55 * k, -2.05), (-0.55 + 0.55 * k, -1.45),
              color=LOAD, lw=1.6, ms=11)
    ax.text(0.85, -1.85, "wind", color=LOAD, ha="left", va="center",
            fontsize=FS - 1)
    for (px, py, lab, ha, va) in ((0, -1, "W", "left", "top"),
                                  (0, 1, "L", "left", "bottom"),
                                  (1, 0, "S", "left", "bottom"),
                                  (-1, 0, "S", "right", "bottom")):
        ax.plot(px, py, "o", color=REACT, ms=6, zorder=6)
        ax.text(px + (0.08 if ha == "left" else -0.08), py + (0.06 if va == "bottom" else -0.06),
                lab, color=REACT, ha=ha, va=va, fontsize=FS)
    ax.plot([-1.3, 1.3], [0, 0], color=DIM, lw=0.9, ls=(0, (5, 3)))
    # axis triad: x along the arm, y downwind
    for dx, dy, nm in ((0.45, 0, "x"), (0, 0.45, "y")):
        ax.add_patch(FancyArrowPatch((-1.55, 1.2), (-1.55 + dx, 1.2 + dy),
                                     arrowstyle="-|>", mutation_scale=10,
                                     lw=1.0, color=DIM))
        ax.text(-1.55 + dx + (0.05 if dx else 0), 1.2 + dy + (0.04 if dy else 0),
                nm, color=DIM, fontsize=FS - 2,
                ha="left" if dx else "center", va="center" if dx else "bottom")
    clean(ax, (-1.8, 1.8), (-2.2, 1.85))
    mohr3(axm, sx, 0.0, tT, title="windward face W at the base")
    fig.savefig(OUT / "key-p3-section-mohr.png")
    plt.close(fig)
    print("wrote key-p3-section-mohr")


def key_p3_fbd():
    """Free-body diagram of post, arm and sign, cut just above the base."""
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
    fig = plt.figure(figsize=(6.2, 6.6))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_proj_type("ortho")
    H, Ha, e, h = 2.95, 2.86, 1.2, 2.5
    ax.plot([0, 0], [0, 0], [0, H], color=INK, lw=3)
    ax.plot([0, 1.56], [0, 0], [Ha, Ha], color=INK, lw=2.4)
    sx0, sx1, sz0, sz1 = 0.9, 1.5, 2.2, 2.8
    ax.plot([sx0, sx1, sx1, sx0, sx0], [0, 0, 0, 0, 0], [sz0, sz0, sz1, sz1, sz0],
            color=INK, lw=1.6)
    ax.plot([1.015, 1.015], [0, 0], [sz1, Ha], color=INK, lw=1.0)
    ax.plot([1.385, 1.385], [0, 0], [sz1, Ha], color=INK, lw=1.0)
    ax.quiver(e, -0.9, h, 0, 0.9, 0, color=LOAD, lw=2.2, arrow_length_ratio=0.18)
    ax.text(e, -0.95, h + 0.08, "F = 450 N", color=LOAD, ha="right",
            va="bottom", fontsize=FS)
    # reactions at the cut (z = 0): V opposite F, M about -x, T about z
    ax.quiver(0, 0.0, 0, 0, -0.7, 0, color=REACT, lw=2.0, arrow_length_ratio=0.2)
    ax.text(0, -0.75, 0.05, "V", color=REACT, ha="right", va="bottom",
            fontsize=FS)
    for frac in (0.68, 0.92):
        ax.quiver(0, 0, 0, frac * 0.8, 0, 0, color=REACT, lw=2.0,
                  arrow_length_ratio=0.16)
    ax.text(0.85, 0, -0.08, "M", color=REACT, ha="left", va="top", fontsize=FS)
    for frac in (0.68, 0.92):
        ax.quiver(0, 0, 0, 0, 0, -frac * 0.8, color=REACT, lw=2.0,
                  arrow_length_ratio=0.16)
    ax.text(0.06, 0, -0.75, "T", color=REACT, ha="left", va="center",
            fontsize=FS)
    ax.text(0.06, 0.0, 1.4, "post", color=INK, ha="left", va="center",
            fontsize=FS - 1)
    ax.plot([-0.25, -0.25], [0, 0], [0, h], color=DIM, lw=0.9)
    ax.text(-0.3, 0, h / 2, "2.5 m", color=DIM, ha="right", va="center",
            fontsize=FS - 1)
    ax.plot([0, e], [0, 0], [3.1, 3.1], color=DIM, lw=0.9)
    ax.text(e / 2, 0, 3.15, "1.2 m", color=DIM, ha="center", va="bottom",
            fontsize=FS - 1)
    ax.set_xlim(-0.6, 1.7)
    ax.set_ylim(-1.0, 0.6)
    ax.set_zlim(-0.9, 3.3)
    ax.set_box_aspect((2.3, 1.6, 4.2))
    ax.view_init(elev=16, azim=-58)
    ax.set_axis_off()
    fig.savefig(OUT / "key-p3-fbd.png")
    plt.close(fig)
    print("wrote key-p3-fbd")


def key_p4():
    """Three Mohr's circles for a point inside a part: all three principal
    stresses are the eigenvalues of the full stress tensor, none is zero."""
    S = np.array([[120.0, 50.0, 30.0], [50.0, -40.0, 30.0], [30.0, 30.0, 40.0]])
    s1, s2, s3 = sorted(np.linalg.eigvalsh(S), reverse=True)
    span = s1 - s3
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    th = np.linspace(0, 2 * np.pi, 400)
    for a, b in [(s1, s2), (s2, s3), (s1, s3)]:
        c, r = (a + b) / 2, (a - b) / 2
        big = abs(r - span / 2) < 1e-9
        ax.plot(c + r * np.cos(th), r * np.sin(th), color=INK if big else DIM,
                lw=1.6 if big else 1.2, ls="-" if big else (0, (5, 3)), zorder=3)
    lo, right = s3 - 0.12 * span, s1
    ax.plot([lo, right + 0.2 * span], [0, 0], color=DIM, lw=0.9, zorder=1)
    ax.plot([0, 0], [-0.58 * span, 0.62 * span], color=DIM, lw=0.9, zorder=1)
    ax.text(right + 0.2 * span, -0.03 * span, "σ", ha="left", va="center",
            color=INK, fontsize=FS)
    ax.text(0.02 * span, 0.62 * span, "τ", ha="left", va="bottom",
            color=INK, fontsize=FS - 1)
    for v, name, ha in ((s1, "$σ_1$", "left"), (s2, "$σ_2$", "left"),
                        (s3, "$σ_3$", "right")):
        ax.plot(v, 0, "o", color=REACT, ms=5, zorder=6)
        ax.text(v + (0.02 if ha == "left" else -0.02) * span, -0.03 * span,
                name, ha=ha, va="top", color=REACT, fontsize=FS - 1, zorder=7)
    c, r = (s1 + s3) / 2, span / 2
    ax.plot(c, r, "o", color=REACT, ms=5, zorder=6)
    ax.plot([c, c], [0, r], color=REACT, lw=0.9, ls=(0, (2, 2)), zorder=4)
    ax.text(c, r + 0.03 * span, "$τ_{max}$", ha="center", va="bottom",
            color=REACT, fontsize=FS - 1, zorder=7)
    lines = [f"$σ_1$ = {num(s1)}", f"$σ_2$ = {num(s2)}", f"$σ_3$ = {num(s3)}",
             f"$τ_{{max}}$ = {num(r)}", "(MPa)"]
    ax.text(right + 0.42 * span, 0.5 * span, "\n".join(lines), ha="left",
            va="top", color=REACT, fontsize=FS - 1, linespacing=1.5)
    ax.set_xlim(lo, right + 0.95 * span)
    ax.set_ylim(-0.62 * span, 0.75 * span)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "key-p4-mohr.png")
    plt.close(fig)
    print("wrote key-p4-mohr")


if __name__ == "__main__":
    import sys
    jobs = [section_map, gokart, tank, washer, pump, actuator, sprocket,
            key_p1, key_p2, key_p3_section, key_p3_fbd, key_p4]
    names = sys.argv[1:]
    for job in jobs:
        if not names or job.__name__ in names:
            job()
