#!/usr/bin/env python3
"""Deck-only figures for the Week 6 pre-class presentations (L14 to L16).

Writes PNG files into docs/assets/figures/, each named with its lecture first
(l14-deck-..., l15-deck-..., l16-deck-...). The worked examples' own figures
come from make_cad_figures.py and make_diagrams.py in this folder; this script
draws the symbol figures for the concept slides and the step figures that a
presentation builds up one click at a time. Every number in a label is
computed here from the inputs the lecture pages state, and the figures carry
labels only, never sentences.

A step figure is a set of frames with the same canvas, so the frames overlay
exactly in the presentation; never save them with a tight bounding box.

Run from anywhere:  python make_deck_figures.py
"""
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle  # noqa: E402

OUT = Path(__file__).resolve().parents[3] / "assets" / "figures"

INK, LOAD, REACT, HILITE = "#14203f", "#b84f32", "#166487", "#7252a6"
GRAY, LIGHT = "#8a8f9c", "#c9ced9"
PALE, PALE_V, PALE_B, PALE_A = "#d5deea", "#e9e1f5", "#dcebf3", "#f6e3dc"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 16,
                     "mathtext.fontset": "cm", "savefig.dpi": 150})

E = 207000.0                                   # MPa, steel
I25 = math.pi * 25.0 ** 4 / 64                 # mm^4, the 25 mm shafts of L14 and L15
EI25 = E * I25                                 # N mm^2
written = []


# ------------------------------------------------------------------ helpers
def canvas(xlim, ylim, width_in=9.0):
    """An axes filling the figure, equal scales, sized so nothing is padded."""
    w, h = xlim[1] - xlim[0], ylim[1] - ylim[0]
    fig = plt.figure(figsize=(width_in, width_in * h / w))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(OUT / name, dpi=150, facecolor="white")
    plt.close(fig)
    written.append(name)


def arrow(ax, p0, p1, color=LOAD, lw=3.0, ms=20, z=6, style="-|>"):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms, color=color,
                                 lw=lw, zorder=z, shrinkA=0, shrinkB=0))


def label(ax, x, y, text, color=INK, fs=16, ha="center", va="center", weight="normal", box=True, z=8):
    kw = dict(color=color, fontsize=fs, ha=ha, va=va, zorder=z, fontweight=weight)
    if box:
        kw["bbox"] = dict(fc="white", ec="none", pad=1.0, alpha=0.9)
    ax.text(x, y, text, **kw)


def dim(ax, p0, p1, color=INK, lw=1.5, ms=13):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>", mutation_scale=ms, color=color,
                                 lw=lw, zorder=5, shrinkA=0, shrinkB=0))


def pin(ax, x, y, s=24):
    ax.add_patch(Polygon([(x, y), (x - 0.7 * s, y - s), (x + 0.7 * s, y - s)], closed=True,
                         fc="white", ec=INK, lw=2.2, zorder=3))
    ax.plot([x - s, x + s], [y - s, y - s], color=INK, lw=2.2, zorder=3)


def roller(ax, x, y, s=24, color=INK, ls="-"):
    h, r = 0.72 * s, 0.15 * s
    ax.add_patch(Polygon([(x, y), (x - 0.7 * s, y - h), (x + 0.7 * s, y - h)], closed=True,
                         fc="white", ec=color, lw=2.2, ls=ls, zorder=3))
    for dx in (-0.35 * s, 0.35 * s):
        ax.add_patch(Circle((x + dx, y - h - r), r, fc="white", ec=color, lw=1.8, ls=ls, zorder=3))
    ax.plot([x - s, x + s], [y - h - 2 * r, y - h - 2 * r], color=color, lw=2.2, ls=ls, zorder=3)


def wall(ax, x, y, h=80, side=-1, color=INK):
    """A fixed wall at x; side=-1 hatches it on the left, +1 on the right."""
    ax.plot([x, x], [y - h / 2, y + h / 2], color=color, lw=4.5, zorder=4, solid_capstyle="butt")
    for i in range(7):
        yy = y - h / 2 + i * h / 6
        ax.plot([x, x + side * 16], [yy, yy - 12], color=GRAY, lw=1.6, zorder=2)


def wall_h(ax, x, y, w=90, color=INK):
    """A fixed horizontal wall at height y, hatched above."""
    ax.plot([x - w / 2, x + w / 2], [y, y], color=color, lw=4.5, zorder=4, solid_capstyle="butt")
    for i in range(7):
        xx = x - w / 2 + i * w / 6
        ax.plot([xx, xx + 12], [y, y + 16], color=GRAY, lw=1.6, zorder=2)


def bearing_v(ax, x, y, shaft_w, s=26):
    """A bearing on a vertical shaft: a crossed square on each side."""
    for side in (-1, 1):
        x0 = x + shaft_w / 2 if side > 0 else x - shaft_w / 2 - s
        ax.add_patch(Rectangle((x0, y - s / 2), s, s, fc="white", ec=INK, lw=2, zorder=4))
        ax.plot([x0, x0 + s], [y - s / 2, y + s / 2], color=INK, lw=1.2, zorder=4)
        ax.plot([x0, x0 + s], [y + s / 2, y - s / 2], color=INK, lw=1.2, zorder=4)


def torque_arc(ax, x, y, rx, ry, t1, t2, color=REACT, lw=2.6, ms=18):
    """An arc of an ellipse around a vertical shaft, arrowhead at t2 (degrees)."""
    t = np.radians(np.linspace(t1, t2, 80))
    xs, ys = x + rx * np.cos(t), y + ry * np.sin(t)
    ax.plot(xs[:-4], ys[:-4], color=color, lw=lw, zorder=6, solid_capstyle="round")
    arrow(ax, (xs[-6], ys[-6]), (xs[-1], ys[-1]), color=color, lw=lw, ms=ms)


def moment_arc(ax, x, y, r, t1, t2, color=REACT, lw=2.6, ms=18):
    torque_arc(ax, x, y, r, r, t1, t2, color, lw, ms)


def spring(ax, x0, x1, y, h=16, n=7, color=INK, lw=2.2):
    """A zigzag spring along x from x0 to x1, with short straight ends."""
    end = 0.12 * (x1 - x0)
    xs = np.linspace(x0 + end, x1 - end, 2 * n + 1)
    ys = [y] + [y + (h if i % 2 else -h) for i in range(1, 2 * n)] + [y]
    ax.plot([x0] + list(xs) + [x1], [y] + ys + [y], color=color, lw=lw, zorder=4)


# ------------------------------------------------------------------ L14
def l14_mixer_fbd(numeric):
    """The vertical mixer shaft of Example 1, its reactions, and the moment and
    torque along it, in three frames: in symbols for the concept slide, and
    with the example's numbers for the worked slides."""
    F, Tq, l, a = 150.0, 60.0, 150.0, 600.0                 # N, N m, mm, mm
    RA, RB, M = F * a / l, F * (l + a) / l, F * a / 1000.0  # N, N, N m
    if numeric:
        name = "l14-deck-mixer-fbd-step{}.png"
        tF, tT, tl, ta = f"$F$ = {F:.0f} N", f"$T$ = {Tq:.0f} N·m", f"$l$ = {l:.0f} mm", f"$a$ = {a:.0f} mm"
        tRA, tRB, tM, tTv = f"$R_A$ = {RA:.0f} N", f"$R_B$ = {RB:.0f} N", f"{M:.0f} N·m", f"{Tq:.0f}"
        hM, hT = "$|M|$ (N·m)", "$T$ (N·m)"
    else:
        name = "l14-deck-fbd-symbols-step{}.png"
        tF, tT, tl, ta = "$F$", "$T$", "$l$", "$a$"
        tRA, tRB, tM, tTv = "$R_A$", "$R_B$", "$Fa$", "$T$"
        hM, hT = "$|M|$", "$T$"
    yA, yB, yP, ytop, w = l + a, a, 0.0, l + a + 80, 18
    sM = 2.6                                                # drawing units per N m
    xM, xT = 400, 820
    for step in (1, 2, 3):
        fig, ax = canvas((-390, 1150), (-120, 935))
        ax.add_patch(Rectangle((-w / 2, yP), w, ytop - yP, fc=PALE, ec=INK, lw=2, zorder=3))
        ax.add_patch(Rectangle((-62, ytop), 124, 34, fc="#c3ccd9", ec=INK, lw=2, zorder=3))
        label(ax, 0, ytop + 17, "motor", fs=13, box=False)
        bearing_v(ax, 0, yA, w)
        bearing_v(ax, 0, yB, w)
        label(ax, -60, yA - 34, "A", fs=17, weight="bold", box=False)
        label(ax, -60, yB - 34, "B", fs=17, weight="bold", box=False)
        ax.add_patch(Rectangle((-72, yP - 10), 144, 20, fc="#9aa4b5", ec=INK, lw=2, zorder=4))
        label(ax, 0, yP - 40, "paddle", fs=13, box=False)
        arrow(ax, (76, yP), (255, yP), LOAD, lw=3.4, ms=22)
        label(ax, 165, yP + 32, tF, color=LOAD, fs=16)
        torque_arc(ax, 0, yP + 95, 58, 16, 200, 340, REACT)
        label(ax, 80, yP + 100, tT, color=REACT, fs=16, ha="left")
        torque_arc(ax, 0, ytop - 22, 58, 16, 340, 200, REACT)
        label(ax, 72, ytop - 16, "$T$", color=REACT, fs=17, ha="left", box=False)
        dim(ax, (-350, yA), (-350, yB))
        dim(ax, (-350, yB), (-350, yP))
        for yy in (yA, yB, yP):
            ax.plot([-362, -95], [yy, yy], color=LIGHT, lw=1, zorder=1)
        label(ax, -336, (yA + yB) / 2, tl, fs=15, ha="left")
        label(ax, -336, (yB + yP) / 2, ta, fs=15, ha="left")
        if step >= 2:
            arrow(ax, (-225, yA), (-42, yA), REACT, lw=3.4, ms=22)
            label(ax, -175, yA + 40, tRA, color=REACT, fs=16)
            arrow(ax, (225, yB), (42, yB), REACT, lw=3.4, ms=22)
            label(ax, 150, yB + 40, tRB, color=REACT, fs=16)
        if step >= 3:
            ax.plot([xM, xM], [yP, yA], color=INK, lw=1.6, zorder=3)
            ax.add_patch(Polygon([(xM, yA), (xM + sM * M, yB), (xM, yP)], closed=True,
                                 fc=PALE_V, ec=HILITE, lw=2.6, zorder=3))
            label(ax, xM + sM * M + 12, yB, tM, color=HILITE, fs=16, ha="left",
                  weight="bold")
            label(ax, xM + 80, ytop + 62, hM, fs=16)
            ax.plot([xT, xT], [yP, ytop], color=INK, lw=1.6, zorder=3)
            ax.add_patch(Rectangle((xT, yP), sM * Tq, ytop - yP, fc=PALE_B, ec=REACT, lw=2.6, zorder=3))
            label(ax, xT + sM * Tq / 2, 300, tTv, color=REACT, fs=16, weight="bold", box=False)
            label(ax, xT + 80, ytop + 62, hT, fs=16)
            ax.plot([250, xT + sM * Tq + 20], [yB, yB], color=HILITE, lw=1.6, ls=(0, (6, 5)), zorder=2)
            label(ax, xT + sM * Tq + 28, yB, "critical\nsection", color=HILITE, fs=14, ha="left")
        save(fig, name.format(step))


def l14_stress_element():
    """The stress element at a round shaft's critical point, in symbols."""
    fig, ax = canvas((-3.4, 3.9), (-2.75, 2.55), 7.5)
    ax.add_patch(Rectangle((-1, -1), 2, 2, fc="#eef2f8", ec=HILITE, lw=3, zorder=3))
    for s in (1, -1):
        arrow(ax, (s * 1.08, 0), (s * 2.15, 0), LOAD, lw=3.4, ms=24)
    arrow(ax, (1.2, -0.7), (1.2, 0.7), REACT, lw=3, ms=22)
    arrow(ax, (-1.2, 0.7), (-1.2, -0.7), REACT, lw=3, ms=22)
    arrow(ax, (-0.7, 1.2), (0.7, 1.2), REACT, lw=3, ms=22)
    arrow(ax, (0.7, -1.2), (-0.7, -1.2), REACT, lw=3, ms=22)
    label(ax, 2.25, 0.42, r"$\sigma_x = \sigma$", color=LOAD, fs=22, ha="left")
    label(ax, 0.0, 1.62, r"$\tau_{xy} = \tau$", color=REACT, fs=22)
    label(ax, 0.0, -1.62, r"$\sigma_y = 0$", fs=22)
    arrow(ax, (-3.0, -2.35), (-2.1, -2.35), INK, lw=2, ms=16)
    arrow(ax, (-3.0, -2.35), (-3.0, -1.45), INK, lw=2, ms=16)
    label(ax, -1.95, -2.35, "$x$, shaft axis", fs=17, ha="left", box=False)
    label(ax, -3.0, -1.25, "$y$", fs=18, box=False)
    save(fig, "l14-deck-stress-element.png")


def l14_mohr_symbols():
    """Mohr's circle for that element, in symbols, drawn to Shigley's
    convention: clockwise shear plotted up. Proportions of L14 Example 1."""
    sx, txy = 58.7, 19.6
    C, R = sx / 2, math.hypot(sx / 2, txy)
    s1, s3 = C + R, C - R
    two_phi = math.degrees(math.atan2(txy, sx / 2))
    fig, ax = canvas((-52, 118), (-55, 55), 9.0)
    arrow(ax, (-40, 0), (108, 0), INK, lw=1.8, ms=16)
    arrow(ax, (0, -48), (0, 50), INK, lw=1.8, ms=16)
    label(ax, 110, -5, r"$\sigma$", fs=22, ha="left", va="top", box=False)
    label(ax, 2.5, 49, r"$\tau^{\,\mathrm{cw}}$", fs=20, ha="left", va="top", box=False)
    label(ax, 2.5, -47, r"$\tau^{\,\mathrm{ccw}}$", fs=20, ha="left", va="bottom", box=False)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(C + R * np.cos(t), R * np.sin(t), color=INK, lw=2.8, zorder=3)
    ax.plot([sx, 0], [-txy, txy], color=INK, lw=1.6, zorder=3)
    ax.plot([C, C], [0, R], color=GRAY, lw=1.4, ls=(0, (4, 4)), zorder=2)
    for (x, y, c) in ((sx, -txy, INK), (0, txy, INK), (C, 0, INK), (s1, 0, HILITE), (s3, 0, HILITE),
                      (C, R, HILITE)):
        ax.add_patch(Circle((x, y), 1.5, color=c, zorder=6))
    label(ax, sx + 3, -txy - 3.5, r"$X\ (\sigma_x,\ \tau_{xy}^{\,\mathrm{ccw}})$", fs=19, ha="left", va="top")
    label(ax, -3, txy + 2, r"$Y\ (0,\ \tau_{xy}^{\,\mathrm{cw}})$", fs=19, ha="right", va="bottom")
    label(ax, C - 2, -4.5, "$C$", fs=19, ha="right", va="top", box=False)
    label(ax, C / 2 + 1.0, txy / 2 + 2.0, "$R$", fs=19, ha="left", va="bottom", box=False)
    label(ax, s1 + 3, 3, r"$\sigma_1 = C + R$", color=HILITE, fs=19, ha="left", va="bottom")
    label(ax, s3 - 3, -3, r"$\sigma_3 = C - R$", color=HILITE, fs=19, ha="right", va="top")
    label(ax, C + 3, R + 3, r"$\tau_{\max} = R$", color=HILITE, fs=19, ha="left", va="bottom")
    ra = 23.0
    a = np.radians(np.linspace(-two_phi, -2.0, 60))
    ax.plot(C + ra * np.cos(a[:-4]), ra * np.sin(a[:-4]), color=LOAD, lw=2.4, zorder=5)
    arrow(ax, (C + ra * np.cos(a[-6]), ra * np.sin(a[-6])), (C + ra * np.cos(a[-1]), ra * np.sin(a[-1])),
          LOAD, lw=2.4, ms=15)
    am = math.radians(-two_phi / 2)
    label(ax, C + 14 * math.cos(am), 14 * math.sin(am), r"$2\phi_p$", color=LOAD, fs=19, box=False)
    save(fig, "l14-deck-mohr-symbols.png")


def overhang_shapes(F, l, a, EI):
    """Sideways deflection d (mm, in the direction of F) of a vertical shaft in
    bearings A and B, l apart, with F at the end of an overhang a below B.
    Heights y are measured up from the paddle; A at l + a, B at a."""
    def tilt(y):
        if y >= a:                                   # span between the bearings
            s = (l + a) - y                          # down from A
            return -F * a * s * (l ** 2 - s ** 2) / (6 * EI * l)
        return F * a * l * (a - y) / (3 * EI)       # overhang turning with the tilt at B

    def cant(y):
        if y >= a:
            return 0.0
        u = a - y                                    # below B
        return F * u ** 2 * (3 * a - u) / (6 * EI)
    return tilt, cant


def l14_overhang(numeric):
    """Superposition for the overhang: the shaft tilting in its bearings, plus
    the overhang bending as a cantilever from B, equals the whole deflection."""
    F, l, a = 150.0, 150.0, 600.0
    tilt, cant = overhang_shapes(F, l, a, EI25)
    y_tilt, y_cant = tilt(0.0), cant(0.0)
    y_tot = y_tilt + y_cant
    k = 56.0                                         # drawing units per mm of deflection
    yA, yB = l + a, a
    x0s = {"tilt": 0.0, "cant": 360.0, "total": 760.0}
    fig, ax = canvas((-175, 1130), (-175, 830), 9.0)
    ys = np.linspace(0, yA, 400)
    for kind, x0 in x0s.items():
        top = yA + 40 if kind != "cant" else yB
        ax.plot([x0, x0], [-10, top], color=GRAY, lw=1.3, ls=(0, (5, 4)), zorder=1)
        if kind == "cant":
            yy = ys[ys <= yB]
            d = np.array([cant(v) for v in yy])
            wall_h(ax, x0, yB, 100)
        else:
            yy = ys
            d = np.array([tilt(v) + (cant(v) if kind == "total" else 0.0) for v in yy])
            bearing_v(ax, x0, yA, 14, 22)
            bearing_v(ax, x0, yB, 14, 22)
        ax.plot(x0 + k * d, yy, color=INK, lw=5, zorder=3, solid_capstyle="round")
        tip = x0 + k * d[0]
        arrow(ax, (tip - 120, 0), (tip - 9, 0), LOAD, lw=3, ms=20)
        label(ax, tip - 95, 30, "$F$", color=LOAD, fs=18, box=False)
        label(ax, tip + 36, 22, "C", fs=16, weight="bold", box=False)
        dim(ax, (x0, -48), (tip, -48), HILITE if kind == "total" else INK)
    label(ax, x0s["tilt"] - 46, yA, "A", fs=16, weight="bold", box=False)
    label(ax, x0s["tilt"] - 46, yB, "B", fs=16, weight="bold", box=False)
    label(ax, x0s["cant"] - 66, yB - 6, "B", fs=16, weight="bold", box=False)
    label(ax, 250, 640, "+", fs=38, color=GRAY, box=False)
    label(ax, 640, 640, "=", fs=38, color=GRAY, box=False)
    if numeric:
        texts = {"tilt": f"{y_tilt:.2f} mm", "cant": f"{y_cant:.2f} mm", "total": f"{y_tot:.2f} mm"}
        fs_t = 16
        x_wall = x0s["total"] + 5.0 * k
        ax.plot([x_wall, x_wall], [-95, 230], color=REACT, lw=2.6, ls=(0, (7, 4)), zorder=2)
        dim(ax, (x0s["total"], -112), (x_wall, -112), REACT)
        label(ax, (x0s["total"] + x_wall) / 2, -150, "5 mm clearance", color=REACT, fs=15)
    else:
        texts = {"tilt": r"$\frac{F a^2 l}{3EI}$", "cant": r"$\frac{F a^3}{3EI}$",
                 "total": r"$\frac{F a^2 (l + a)}{3EI}$"}
        fs_t = 24
    y_text = -84 if numeric else -106
    for kind, x0 in x0s.items():
        tip = x0 + k * (y_tot if kind == "total" else (y_tilt if kind == "tilt" else y_cant))
        label(ax, (x0 + tip) / 2 if kind != "tilt" else x0 + 10, y_text, texts[kind],
              color=HILITE if kind == "total" else INK, fs=fs_t, va="center",
              ha="center" if kind != "tilt" else "left")
    save(fig, "l14-deck-mixer-deflection.png" if numeric else "l14-deck-overhang-symbols.png")


def ss_deflection(x, a, b, l, F, EI):
    """Table A-9, simple supports, intermediate load: F at a from the left
    support and b from the right. Returns y, negative downward."""
    if x <= a:
        return F * b * x * (x ** 2 + b ** 2 - l ** 2) / (6 * EI * l)
    return F * a * (l - x) * (x ** 2 + a ** 2 - 2 * l * x) / (6 * EI * l)


def l14_span(numeric, step):
    """A simple span with one off-center force: the lathe bar between centers
    (numeric, three frames) or the same case in symbols."""
    l, b, F = 400.0, 100.0, 300.0
    a = l - b
    x_low = math.sqrt((l ** 2 - b ** 2) / 3)
    y_tool = ss_deflection(a, a, b, l, F, EI25)
    y_low = ss_deflection(x_low, a, b, l, F, EI25)
    k = 62.0 / abs(y_low)
    fig, ax = canvas((-95, 505), (-228, 132), 9.0)
    ax.plot([0, l], [0, 0], color=INK, lw=7, zorder=4, solid_capstyle="butt")
    pin(ax, 0, -4)
    roller(ax, l, -4)
    arrow(ax, (a, 98), (a, 7), LOAD, lw=3.4, ms=22)
    label(ax, a + 9, 86, f"$F$ = {F:.0f} N" if numeric else "$F$", color=LOAD, fs=17, ha="left")
    if numeric:
        label(ax, 0, 42, "headstock\ncenter", fs=14)
        label(ax, l, 42, "tailstock\ncenter", fs=14)
    dim(ax, (0, -160), (a, -160))
    dim(ax, (a, -160), (l, -160))
    dim(ax, (0, -203), (l, -203))
    for xx in (0, a, l):
        ax.plot([xx, xx], [-212, -40], color=LIGHT, lw=1, zorder=1)
    label(ax, a / 2, -160, f"$a$ = {a:.0f} mm" if numeric else "$a$", fs=15)
    label(ax, (a + l) / 2, -160, f"$b$ = {b:.0f} mm" if numeric else "$b$", fs=15)
    label(ax, l / 2, -203, f"$l$ = {l:.0f} mm" if numeric else "$l$", fs=15)
    show_curve = (not numeric) or step >= 2
    show_low = (not numeric) or step >= 3
    if show_curve:
        xs = np.linspace(0, l, 400)
        ys = np.array([ss_deflection(x, a, b, l, F, EI25) for x in xs]) * k
        ax.plot(xs, ys, color=REACT, lw=3.4, zorder=5)
        dim(ax, (a, -1), (a, y_tool * k), REACT)
        label(ax, a + 7, y_tool * k - 14, f"{abs(y_tool):.4f} mm" if numeric else "$y$",
              color=REACT, fs=16 if numeric else 19, ha="left", va="top")
    if show_low:
        ax.add_patch(Circle((x_low, y_low * k), 5.5, color=HILITE, zorder=7))
        dim(ax, (x_low, -1), (x_low, y_low * k), HILITE)
        label(ax, x_low - 8, y_low * k - 6, f"{abs(y_low):.4f} mm" if numeric else r"$y_{\max}$",
              color=HILITE, fs=16 if numeric else 19, ha="right", va="top")
        dim(ax, (0, -110), (x_low, -110), HILITE)
        label(ax, x_low / 2, -110, f"{x_low:.1f} mm" if numeric else r"$\sqrt{(l^2 - b^2)/3}$",
              color=HILITE, fs=15 if numeric else 17)
    if numeric:
        save(fig, f"l14-deck-lathe-model-step{step}.png")
    else:
        save(fig, "l14-deck-offcenter-symbols.png")


# ------------------------------------------------------------------ L15
def l15_unknowns():
    """Four members and their unknown reactions; frame 2 adds the counts."""
    for step in (1, 2):
        fig, ax = canvas((0, 1300), (0, 880), 9.0)
        cells = {"a": (325, 690), "b": (975, 690), "c": (325, 255), "d": (975, 255)}
        names = {"a": "two bearings", "b": "three bearings", "c": "fixed at both ends",
                 "d": "built in and propped"}
        counts = {"a": "2 unknowns, 2 equations", "b": "3 unknowns, 2 equations",
                  "c": "2 unknowns, 1 equation", "d": "3 unknowns, 2 equations"}
        L = 420
        for key, (cx, cy) in cells.items():
            x0, x1 = cx - L / 2, cx + L / 2
            if key == "c":
                wall(ax, x0, cy, 110, -1)
                wall(ax, x1, cy, 110, +1)
                ax.add_patch(Rectangle((x0, cy - 15), L, 30, fc=PALE, ec=INK, lw=2, zorder=3))
                arrow(ax, (x0 + 4, cy), (x0 + 95, cy), REACT, lw=3.2, ms=20, z=7)
                arrow(ax, (x1 - 4, cy), (x1 - 95, cy), REACT, lw=3.2, ms=20, z=7)
                label(ax, cx, cy + 42, r"$\Delta T$", color=LOAD, fs=19, box=False)
            else:
                ax.plot([x0, x1], [cy, cy], color=INK, lw=7, zorder=4, solid_capstyle="butt")
            if key == "a":
                pin(ax, x0, cy - 4)
                roller(ax, x1, cy - 4)
                arrow(ax, (cx, cy + 105), (cx, cy + 7), LOAD, lw=3.2, ms=20)
                for xx in (x0, x1):
                    arrow(ax, (xx, cy - 135), (xx, cy - 45), REACT, lw=3.2, ms=20)
            if key == "b":
                pin(ax, x0, cy - 4)
                roller(ax, cx, cy - 4)
                roller(ax, x1, cy - 4)
                for xx in (cx - 105, cx + 105):
                    arrow(ax, (xx, cy + 105), (xx, cy + 7), LOAD, lw=3.2, ms=20)
                for xx in (x0, cx, x1):
                    arrow(ax, (xx, cy - 135), (xx, cy - 45), REACT, lw=3.2, ms=20)
            if key == "d":
                wall(ax, x0, cy, 110, -1)
                roller(ax, x1, cy - 4)
                arrow(ax, (cx, cy + 105), (cx, cy + 7), LOAD, lw=3.2, ms=20)
                arrow(ax, (x0 + 34, cy - 135), (x0 + 34, cy - 8), REACT, lw=3.2, ms=20)
                moment_arc(ax, x0, cy, 66, 8, 82, REACT)
                arrow(ax, (x1, cy - 135), (x1, cy - 45), REACT, lw=3.2, ms=20)
            label(ax, cx, cy - 172, names[key], fs=17, box=False)
            if step == 2:
                label(ax, cx, cy - 212, counts[key], color=INK if key == "a" else HILITE, fs=18,
                      weight="bold", box=False)
        save(fig, f"l15-deck-unknowns-step{step}.png")


def l15_chuck_release():
    """The bar in a chuck and a tailstock, released at the tailstock: the free
    end moves under F, and R moves it back. Three frames, in symbols."""
    l, a, F = 400.0, 200.0, 300.0
    R = 5 * F / 16
    k = 72.0 / (F * a ** 2 * (3 * l - a) / (6 * EI25))

    def y_F(x):
        return -F * x ** 2 * (3 * a - x) / (6 * EI25) if x <= a else -F * a ** 2 * (3 * x - a) / (6 * EI25)

    def y_R(x):
        return R * x ** 2 * (3 * l - x) / (6 * EI25)

    rows = {1: 640, 2: 385, 3: 125}
    xs = np.linspace(0, l, 300)
    for step in (1, 2, 3):
        fig, ax = canvas((-70, 700), (-10, 790), 8.0)
        cy = rows[1]
        wall(ax, 0, cy, 100, -1)
        ax.plot([0, l], [cy, cy], color=INK, lw=7, zorder=4, solid_capstyle="butt")
        roller(ax, l, cy - 4)
        arrow(ax, (a, cy + 88), (a, cy + 7), LOAD, lw=3.2, ms=20)
        label(ax, a + 10, cy + 72, "$F$", color=LOAD, fs=19, ha="left", box=False)
        arrow(ax, (l, cy - 130), (l, cy - 45), REACT, lw=3.2, ms=20)
        label(ax, l + 14, cy - 100, "$R_B$", color=REACT, fs=19, ha="left", box=False)
        label(ax, -40, cy + 62, "A", fs=16, weight="bold", box=False)
        label(ax, l + 30, cy + 34, "B", fs=16, weight="bold", box=False)
        dim(ax, (0, cy + 50), (a - 8, cy + 50))
        label(ax, a / 2, cy + 50, "$a$", fs=17)
        dim(ax, (0, cy + 112), (l, cy + 112))
        label(ax, l / 2, cy + 112, "$l$", fs=17)
        if step >= 2:
            cy = rows[2]
            wall(ax, 0, cy, 100, -1)
            ax.plot([0, l], [cy, cy], color=GRAY, lw=1.3, ls=(0, (5, 4)), zorder=2)
            roller(ax, l, cy - 4, color=LIGHT, ls="--")
            yy = np.array([y_F(x) for x in xs]) * k
            ax.plot(xs, cy + yy, color=INK, lw=6, zorder=4)
            arrow(ax, (a, cy + 85), (a, cy + y_F(a) * k + 6), LOAD, lw=3.2, ms=20)
            label(ax, a + 10, cy + 70, "$F$", color=LOAD, fs=19, ha="left", box=False)
            dim(ax, (l + 28, cy), (l + 28, cy + yy[-1]), LOAD)
            label(ax, l + 44, cy + yy[-1] / 2, r"$\frac{F a^2 (3l - a)}{6EI}$", color=LOAD, fs=24,
                  ha="left")
        if step >= 3:
            cy = rows[3]
            wall(ax, 0, cy, 100, -1)
            ax.plot([0, l], [cy, cy], color=GRAY, lw=1.3, ls=(0, (5, 4)), zorder=2)
            yy = np.array([y_R(x) for x in xs]) * k
            ax.plot(xs, cy + yy, color=INK, lw=6, zorder=4)
            arrow(ax, (l, cy - 95), (l, cy + yy[-1] - 6), REACT, lw=3.2, ms=20)
            label(ax, l - 14, cy - 80, "$R_B$", color=REACT, fs=19, ha="right", box=False)
            dim(ax, (l + 28, cy), (l + 28, cy + yy[-1]), REACT)
            label(ax, l + 44, cy + yy[-1] / 2, r"$\frac{R_B\,l^3}{3EI}$", color=REACT, fs=24, ha="left")
        save(fig, f"l15-deck-chuck-release-step{step}.png")


def l15_growth():
    """A shaft warmed between two supports: held rigidly (frames 1 to 3), and
    with a housing that gives (frame 4). In symbols, not to scale."""
    L, d_free = 400.0, 90.0
    e = 0.62 * d_free                                # housing's share, drawn
    rows = {1: 680, 2: 500, 3: 320, 4: 125}
    h = 34
    for step in (1, 2, 3, 4):
        fig, ax = canvas((-70, 640), (-30, 760), 8.0)
        cy = rows[1]
        wall(ax, 0, cy, 80, -1)
        wall(ax, L, cy, 80, +1)
        ax.add_patch(Rectangle((0, cy - h / 2), L, h, fc=PALE, ec=INK, lw=2, zorder=3))
        dim(ax, (0, cy - 52), (L, cy - 52))
        label(ax, L / 2, cy - 52, "$l$", fs=18)
        if step >= 2:
            cy = rows[2]
            wall(ax, 0, cy, 80, -1)
            ax.add_patch(Rectangle((0, cy - h / 2), L, h, fc=PALE, ec=INK, lw=2, zorder=3))
            ax.add_patch(Rectangle((L, cy - h / 2), d_free, h, fc=PALE_A, ec=LOAD, lw=2, ls="--", zorder=3))
            dim(ax, (L, cy + 42), (L + d_free, cy + 42), LOAD)
            label(ax, L + d_free + 12, cy + 42, r"$\delta = \alpha\,\Delta T\,l$", color=LOAD, fs=19,
                  ha="left")
        if step >= 3:
            cy = rows[3]
            wall(ax, 0, cy, 80, -1)
            wall(ax, L, cy, 80, +1)
            ax.add_patch(Rectangle((0, cy - h / 2), L, h, fc=PALE, ec=INK, lw=2, zorder=3))
            arrow(ax, (4, cy), (92, cy), REACT, lw=3.2, ms=20, z=7)
            arrow(ax, (L - 4, cy), (L - 92, cy), REACT, lw=3.2, ms=20, z=7)
            label(ax, 48, cy + 36, "$F$", color=REACT, fs=19, box=False)
            label(ax, L - 48, cy + 36, "$F$", color=REACT, fs=19, box=False)
        if step >= 4:
            cy = rows[4]
            x_wall = L + d_free + 90
            wall(ax, 0, cy, 80, -1)
            wall(ax, x_wall, cy, 80, +1)
            ax.add_patch(Rectangle((0, cy - h / 2), L + e, h, fc=PALE, ec=INK, lw=2, zorder=3))
            spring(ax, L + e, x_wall, cy, h=15, n=6)
            label(ax, (L + e + x_wall) / 2, cy + 40, "$k_h$", fs=20, box=False)
            label(ax, L / 2, cy + 40, "$k_s = AE/l$", fs=19, box=False)
            for xx, c in ((L, GRAY), (L + d_free, LOAD)):
                ax.plot([xx, xx], [cy - 110, cy - h / 2 - 4], color=c, lw=1.4, ls=(0, (4, 3)), zorder=2)
            dim(ax, (L, cy - 62), (L + e, cy - 62), INK)
            dim(ax, (L + e, cy - 100), (L + d_free, cy - 100), INK)
            label(ax, L - 6, cy - 62, "$F/k_h$", fs=18, ha="right")
            label(ax, L + d_free + 8, cy - 100, "$F/k_s$", fs=18, ha="left")
        save(fig, f"l15-deck-growth-step{step}.png")


# ------------------------------------------------------------------ L16
def l16_volume_shape():
    """Equal pressure on every face changes the size; what remains changes the shape."""
    fig, ax = canvas((-3.3, 10.0), (-3.4, 2.9), 9.0)
    s0 = 2.4
    for cx in (0.0, 6.6):
        ax.add_patch(Rectangle((cx - s0 / 2, -s0 / 2), s0, s0, fc="none", ec=GRAY, lw=1.6, ls="--", zorder=2))
    s1 = 1.95
    ax.add_patch(Rectangle((-s1 / 2, -s1 / 2), s1, s1, fc=PALE, ec=INK, lw=2.6, zorder=3))
    for ang in (0, 90, 180, 270):
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        arrow(ax, (2.05 * c, 2.05 * s), (1.12 * c, 1.12 * s), LOAD, lw=3.2, ms=22)
    wR, hR, cx = 3.0, 1.92, 6.6
    ax.add_patch(Rectangle((cx - wR / 2, -hR / 2), wR, hR, fc=PALE, ec=INK, lw=2.6, zorder=3))
    for sgn in (1, -1):
        arrow(ax, (cx + sgn * (wR / 2 + 0.08), 0), (cx + sgn * (wR / 2 + 1.0), 0), LOAD, lw=3.2, ms=22)
        arrow(ax, (cx, sgn * (hR / 2 + 1.05)), (cx, sgn * (hR / 2 + 0.1)), LOAD, lw=3.2, ms=22)
    label(ax, 0, -2.55, "hydrostatic part", fs=18, weight="bold", box=False)
    label(ax, 0, -3.05, "volume changes", fs=16, color=GRAY, box=False)
    label(ax, cx, -2.55, "what remains", fs=18, weight="bold", box=False)
    label(ax, cx, -3.05, "shape changes", fs=16, color=GRAY, box=False)
    save(fig, "l16-deck-volume-shape.png")


def l16_bore_element():
    """A thick-walled cylinder under internal pressure, and the element at its
    bore with its tangential, radial and longitudinal stresses."""
    ri, ro = 1.0, 1.25
    fig, ax = canvas((-1.75, 5.2), (-1.75, 1.95), 9.0)
    t = np.linspace(0, 2 * np.pi, 300)
    ring = np.concatenate([np.c_[ro * np.cos(t), ro * np.sin(t)], np.c_[ri * np.cos(t[::-1]), ri * np.sin(t[::-1])]])
    ax.add_patch(Polygon(ring, closed=True, fc=PALE, ec="none", zorder=3))
    for r in (ri, ro):
        ax.add_patch(Circle((0, 0), r, fill=False, ec=INK, lw=2.2, zorder=4))
    for ang in (15, 60, 105, 150, 290, 335):
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        arrow(ax, (0.5 * c, 0.5 * s), (0.95 * c, 0.95 * s), LOAD, lw=2.4, ms=16)
    label(ax, 0.2, 0.12, "$p$", color=LOAD, fs=22, box=False)
    arrow(ax, (0, 0), (ri * math.cos(math.radians(200)), ri * math.sin(math.radians(200))), INK, lw=1.6, ms=13)
    label(ax, -0.55, -0.02, "$r_i$", fs=19, box=False)
    arrow(ax, (0, 0), (ro * math.cos(math.radians(245)), ro * math.sin(math.radians(245))), INK, lw=1.6, ms=13)
    label(ax, -0.12, -0.72, "$r_o$", fs=19, box=False)
    ax.add_patch(Rectangle((-0.07, ri), 0.14, 0.12, fc=HILITE, ec=HILITE, lw=1, zorder=4))
    cx, cy, s = 3.4, 0.05, 1.3
    ax.plot([0.07, cx - s / 2], [ri + 0.12, cy + s / 2], color=HILITE, lw=1.4, ls=(0, (4, 3)), zorder=2)
    ax.add_patch(Rectangle((cx - s / 2, cy - s / 2), s, s, fc="#eef2f8", ec=HILITE, lw=3, zorder=3))
    for sgn in (1, -1):
        arrow(ax, (cx + sgn * (s / 2 + 0.06), cy), (cx + sgn * (s / 2 + 0.75), cy), LOAD, lw=3.2, ms=22)
    arrow(ax, (cx, cy - s / 2 - 0.7), (cx, cy - s / 2 - 0.06), REACT, lw=3.2, ms=22)
    arrow(ax, (cx, cy + s / 2 + 0.7), (cx, cy + s / 2 + 0.06), REACT, lw=3.2, ms=22)
    ax.add_patch(Circle((cx, cy), 0.13, fc="white", ec=INK, lw=2, zorder=5))
    ax.add_patch(Circle((cx, cy), 0.035, color=INK, zorder=6))
    label(ax, cx + s / 2 + 0.8, cy + 0.25, r"$\sigma_t$", color=LOAD, fs=22, ha="left", box=False)
    label(ax, cx + 0.12, cy - s / 2 - 0.55, r"$\sigma_r = -p$", color=REACT, fs=20, ha="left", box=False)
    label(ax, cx + 0.2, cy + 0.22, r"$\sigma_l$", fs=21, ha="left", box=False)
    label(ax, cx - 0.5, cy - s / 2 - 0.25, "bore", fs=14, color=GRAY, ha="right", box=False)
    save(fig, "l16-deck-bore-element.png")


def l16_cylinder_split():
    """L16 Example 2: the bore's principal stresses split into the hydrostatic
    part and what remains. Three frames."""
    p, ri, ro = 25.0, 40.0, 50.0
    st = p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)
    sr, sl = -p, p * ri ** 2 / (ro ** 2 - ri ** 2)
    s = [st, sl, sr]                                 # sigma_1, sigma_2, sigma_3
    av = sum(s) / 3
    groups = [(0, s, LOAD, "at the bore"), (4, [av] * 3, REACT, "hydrostatic part"),
              (8, [v - av for v in s], HILITE, "what remains")]
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(9.0, 5.4))
        ax = fig.add_axes([0.13, 0.06, 0.86, 0.88])
        ax.set_xlim(-0.7, 10.7)
        ax.set_ylim(-122, 178)
        ax.axhline(0, color=INK, lw=1.4)
        for side in ("top", "right", "bottom"):
            ax.spines[side].set_visible(False)
        ax.set_xticks([])
        ax.set_ylabel("stress (MPa)", fontsize=16)
        ax.tick_params(labelsize=14)
        for gi, (x0, vals, color, title) in enumerate(groups):
            if gi >= step:
                continue
            for j, v in enumerate(vals):
                x = x0 + j
                ax.bar(x, v, 0.68, color=color, alpha=0.85, zorder=3)
                txt = f"{v:+.1f}".replace("+", "") if abs(v) > 0.05 else "0"
                ax.text(x, v + (5 if v >= 0 else -5), txt.replace("-", "−"), ha="center",
                        va="bottom" if v >= 0 else "top", fontsize=15, color=color, fontweight="bold")
                ax.text(x, -100, [r"$\sigma_1$", r"$\sigma_2$", r"$\sigma_3$"][j], ha="center", va="top",
                        fontsize=17, color=INK)
            ax.text(x0 + 1, 172, title, ha="center", va="top", fontsize=16, color=color, fontweight="bold")
            if gi >= 1:
                ax.text(x0 - 1, 40, "=" if gi == 1 else "+", ha="center", va="center", fontsize=34, color=GRAY)
        fig.savefig(OUT / f"l16-deck-cylinder-split-step{step}.png", dpi=150, facecolor="white")
        plt.close(fig)
        written.append(f"l16-deck-cylinder-split-step{step}.png")


def l16_ball():
    """L16 check-yourself 1: a steel ball under equal water pressure on every
    side, and its stress state on Mohr's axes, where all three circles are one
    point. Two frames."""
    rho, g, h = 1025.0, 9.81, 11000.0
    p = rho * g * h / 1e6                            # MPa
    sc = 0.0205                                      # drawing units per MPa
    x_tau = 4.75                                     # where sigma = 0 sits on the plot
    for step in (1, 2):
        fig, ax = canvas((-1.75, 5.75), (-1.75, 1.75), 9.0)
        ax.add_patch(Circle((0, 0), 1.0, fc="#c3ccd9", ec=INK, lw=2.4, zorder=3))
        ax.add_patch(Circle((-0.3, 0.32), 0.22, fc="white", ec="none", alpha=0.5, zorder=4))
        for ang in range(0, 360, 30):
            c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            arrow(ax, (1.55 * c, 1.55 * s), (1.07 * c, 1.07 * s), REACT, lw=2.6, ms=18)
        label(ax, 1.42, 1.18, "$p$", color=REACT, fs=22, box=False)
        if step == 2:
            arrow(ax, (x_tau - 140 * sc, 0), (x_tau + 40 * sc, 0), INK, lw=1.8, ms=15)
            arrow(ax, (x_tau, -1.3), (x_tau, 1.35), INK, lw=1.8, ms=15)
            label(ax, x_tau + 40 * sc + 0.05, -0.12, r"$\sigma$ (MPa)", fs=17, ha="right", va="top", box=False)
            label(ax, x_tau + 0.08, 1.3, r"$\tau$", fs=19, ha="left", va="top", box=False)
            label(ax, x_tau - 0.08, -0.08, "0", fs=15, ha="right", va="top", box=False)
            xd = x_tau - p * sc
            ax.add_patch(Circle((xd, 0), 0.075, color=LOAD, zorder=6))
            label(ax, xd - 0.1, 0.62, r"$\sigma_1 = \sigma_2 = \sigma_3$", color=LOAD, fs=19, ha="left")
            label(ax, xd - 0.1, 0.3, f"= −{p:.1f} MPa", color=LOAD, fs=17, ha="left")
        save(fig, f"l16-deck-ball-step{step}.png")


def main():
    l14_mixer_fbd(numeric=False)
    l14_mixer_fbd(numeric=True)
    l14_stress_element()
    l14_mohr_symbols()
    l14_overhang(numeric=False)
    l14_overhang(numeric=True)
    l14_span(numeric=False, step=0)
    for step in (1, 2, 3):
        l14_span(numeric=True, step=step)
    l15_unknowns()
    l15_chuck_release()
    l15_growth()
    l16_volume_shape()
    l16_bore_element()
    l16_cylinder_split()
    l16_ball()
    for name in written:
        print("wrote", (OUT / name).relative_to(OUT.parents[1]))


if __name__ == "__main__":
    main()
