"""Figures for the Week 7 pre-class presentations (L17, L18, L19), matplotlib only.

Two jobs:

1. Draw the deck-only figures: schematic diagrams that carry labels and no
   sentences. Figures shown one frame at a time (file names ending -step1,
   -step2, ...) are drawn on one fixed canvas, so the frames line up when the
   presentation stacks them. No figure carries a number unless the lecture page
   or the slide beside it states the same number; the stress-strain and
   Charpy curves are sketches with no scale.
2. Copy the worked-example figures from this folder to the presentation names
   in docs/assets/figures/, the only place the presentations link figures
   from. A figure that has not been rendered yet is reported and skipped.

Run:  python make_deck_figures.py
"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import (Circle, Ellipse, FancyArrowPatch,
                                FancyBboxPatch, Polygon, Rectangle)

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets" / "figures"

INK, BLUE, AMBER, VIOLET = "#14203f", "#166487", "#b84f32", "#7252a6"
GREEN, GOLD, GRAY = "#24784c", "#c98f00", "#8a8a8a"
PALE_BLUE, PALE_AMBER, PALE_VIOLET = "#edf7fb", "#fff4ee", "#f5f1fb"
PART, END, FLAKE = "#e9ecf2", "#d5d9e2", "#333a48"
plt.rcParams.update({"font.size": 14, "font.family": "DejaVu Sans",
                     "mathtext.fontset": "cm", "savefig.facecolor": "white"})

S_UT, S_UC = 214.0, 752.0              # class 30 gray iron, MPa (L18 page)

COPIES = {
    "l17-ex1-receiver.png": "l17-deck-receiver-cad.png",
    "l17-ex1-mohr.png": "l17-deck-receiver-mohr.png",
    "l17-ex2-torsion-bar.png": "l17-deck-torsion-bar-cad.png",
    "l17-ex2-envelopes.png": "l17-deck-envelopes.png",
    "l18-ex1-coupling.png": "l18-deck-coupling-cad.png",
    "l18-ex1-envelopes.png": "l18-deck-coupling-envelopes.png",
    "l18-ex2-press.png": "l18-deck-press-cad.png",
    "l18-ex2-section.png": "l18-deck-press-section.png",
    "l19-ex1-tie-bar.png": "l19-deck-tie-bar-cad.png",
    "l19-ex1-factors.png": "l19-deck-tie-bar-factors.png",
    "l19-ex2-winch.png": "l19-deck-winch-cad.png",
    "l19-ex2-sizing.png": "l19-deck-winch-sizing.png",
}


# ----------------------------------------------------------------- helpers
def canvas(w, h):
    """A figure w by h inches whose data units are inches, origin at the
    bottom left, with no axes drawn. Every frame of a build uses one call."""
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(ASSETS / name, dpi=200)
    print("wrote", name)


def arrow(ax, tail, tip, color=INK, lw=2.0, ms=16, style="-|>"):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle=style, color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0,
                                 shrinkB=0))


def pointer(ax, text, xy, xytext, color=INK, ha="center", va="center",
            fs=14):
    ax.annotate(text, xy=xy, xytext=xytext, color=color, ha=ha, va=va,
                fontsize=fs, arrowprops=dict(arrowstyle="-", color=color,
                                             lw=1.0, shrinkA=3, shrinkB=2))


def plot_axes(ax, x0, y0, x1, y1, xlabel, ylabel):
    """Arrowed axes from (x0, y0) for a sketched curve with no scale."""
    arrow(ax, (x0, y0), (x1, y0), INK, lw=1.4, ms=12)
    arrow(ax, (x0, y0), (x0, y1), INK, lw=1.4, ms=12)
    ax.text(x1, y0 - 0.12, xlabel, ha="right", va="top", color=INK)
    ax.text(x0 + 0.1, y1, ylabel, ha="left", va="top", color=INK)


def mark_x(ax, x, y, color=INK, s=0.07):
    ax.plot([x - s, x + s], [y - s, y + s], color=color, lw=2.4)
    ax.plot([x - s, x + s], [y + s, y - s], color=color, lw=2.4)


# ------------------------------------------------- L17: the coat hanger
E_Y, E_U, E_F = 0.012, 0.15, 0.25      # sketch strains: yield, peak, fracture
SY, SU, SF = 0.62, 1.0, 0.86           # sketch stresses in units of S_ut


def ductile_curve(eps):
    """Sketch of a ductile stress-strain curve: elastic to S_y, hardening to
    S_ut, then necking to fracture. Returns the stress and the slope of the
    elastic line."""
    eps = np.asarray(eps, dtype=float)
    out = SY * eps / E_Y
    hard = (eps > E_Y) & (eps <= E_U)
    out = np.where(hard, SY + (SU - SY) * (1 - ((E_U - eps) / (E_U - E_Y)) ** 2), out)
    out = np.where(eps > E_U, SU - (SU - SF) * ((eps - E_U) / (E_F - E_U)) ** 2, out)
    return out, SY / E_Y


def coat_hanger():
    fig, ax = canvas(6.4, 4.4)
    x0, y0, sx, sy = 0.75, 0.55, 20.0, 3.0
    X = lambda e: x0 + sx * e
    Y = lambda s: y0 + sy * s
    eps = np.linspace(0, E_F, 600)
    sig, E = ductile_curve(eps)
    plot_axes(ax, x0, y0, 6.1, 4.05, r"strain $\varepsilon$", r"stress $\sigma$")
    ax.plot(X(eps), Y(sig), color=INK, lw=3)
    for level, name, e_at in ((SY, r"$S_y$", E_Y), (SU, r"$S_{ut}$", E_U)):
        ax.plot([x0, X(e_at)], [Y(level)] * 2, color=GRAY, lw=1.3, ls="--")
        ax.text(x0 - 0.1, Y(level), name, ha="right", va="center", fontsize=18)
    mark_x(ax, X(E_F), Y(sig[-1]), AMBER)
    ax.text(X(E_F), Y(sig[-1]) - 0.2, "fracture", ha="center", va="top",
            color=AMBER)
    save(fig, "l17-deck-coat-hanger-step1.png")
    # Frame 2: bent past first yield, then let go along a line parallel to
    # the elastic one; the strain left over is the permanent set.
    e_c = 0.05
    s_c = float(ductile_curve([e_c])[0][0])
    e_p = e_c - s_c / E
    ax.plot([X(e_c), X(e_p)], [Y(s_c), Y(0)], color=BLUE, lw=2.2, ls="--")
    ax.add_patch(Circle((X(e_c), Y(s_c)), 0.08, color=BLUE, zorder=5))
    pointer(ax, "bent coat hanger", (X(e_c) + 0.05, Y(s_c) + 0.05),
            (X(e_c) + 1.25, Y(s_c) + 0.9), BLUE)
    ax.plot([X(0), X(e_p)], [y0 + 0.18] * 2, color=BLUE, lw=1.6)
    for e in (0, e_p):
        ax.plot([X(e)] * 2, [y0 + 0.1, y0 + 0.26], color=BLUE, lw=1.6)
    pointer(ax, "permanent set", (X(e_p / 2), y0 + 0.2),
            (X(e_p / 2) + 1.65, y0 + 0.85), BLUE)
    save(fig, "l17-deck-coat-hanger-step2.png")
    plt.close(fig)


# ---------------------------------------- L17: chalk and a Tootsie Roll
def torque_arrow(ax, x, y, r, sense):
    """A curled arrow around the end of a bar; sense +1 or -1."""
    t = np.linspace(np.radians(-120), np.radians(150), 60)
    xs, ys = x + 0.13 * np.cos(t), y + 1.75 * r * np.sin(t)
    if sense < 0:
        xs, ys = xs[::-1], ys[::-1]
    ax.plot(xs[:-3], ys[:-3], color=INK, lw=1.8)
    arrow(ax, (xs[-4], ys[-4]), (xs[-1], ys[-1]), INK, lw=1.8, ms=13)


def twist(broken):
    fig, ax = canvas(6.4, 4.0)
    r, xs0, xs1 = 0.3, 1.05, 5.75
    xm = (xs0 + xs1) / 2
    rows = ((2.85, "chalk", "brittle"), (1.05, "Tootsie Roll", "ductile"))
    for y, name, kind in rows:
        gap = 0.07 if (broken and kind == "ductile") else 0.0
        if gap:
            ax.add_patch(Rectangle((xs0, y - r), xm - gap - xs0, 2 * r,
                                   fc=PART, ec=INK, lw=1.8))
            ax.add_patch(Rectangle((xm + gap, y - r), xs1 - xm - gap, 2 * r,
                                   fc=PART, ec=INK, lw=1.8))
        else:
            ax.add_patch(Rectangle((xs0, y - r), xs1 - xs0, 2 * r, fc=PART,
                                   ec=INK, lw=1.8))
        ax.add_patch(Ellipse((xs0, y), 0.16, 2 * r, fc=END, ec=INK, lw=1.8,
                             zorder=3))
        torque_arrow(ax, xs0 - 0.35, y, r, +1)
        torque_arrow(ax, xs1 + 0.3, y, r, -1)
        ax.text(xs0 - 0.6, y + 0.62, name, ha="left", va="bottom", fontsize=15)
        ax.text(xs1 + 0.45, y + 0.62, kind, ha="right", va="bottom",
                fontsize=15, color=GRAY)
    if broken:
        # Chalk: a 45 degree helix. On a bar of radius r, the helix
        # x = r*theta, y = r*sin(theta) seen from the side has slope 1 where
        # it crosses the axis: 45 degrees. Its back half is dotted.
        y = rows[0][0]
        th = np.linspace(-np.pi / 2, np.pi / 2, 80)
        ax.plot(xm + r * th, y + r * np.sin(th), color=AMBER, lw=3)
        th = np.linspace(np.pi / 2, 3 * np.pi / 2, 80)
        ax.plot(xm + r * th, y + r * np.sin(th), color=AMBER, lw=1.6, ls=":")
        ax.text(xm + 0.55, y + 0.36, "45° helix", color=AMBER, ha="left",
                va="bottom", fontsize=15)
        y = rows[1][0]
        ax.text(xm, y - r - 0.15, "flat break, across the axis", color=AMBER,
                ha="center", va="top", fontsize=15)
    save(fig, f"l17-deck-twist-step{2 if broken else 1}.png")
    plt.close(fig)


# ---------------------------------------------------- L17: include the zero
def include_zero():
    fig, ax = canvas(6.6, 4.4)
    k, ox, oy = 0.028, 0.8, 2.2               # inches per MPa, origin
    P = lambda s, t: (ox + k * s, oy + k * t)
    ax.plot([ox - 0.5, 6.15], [oy, oy], color=INK, lw=1.4)
    ax.plot([ox, ox], [oy - k * 60, oy + k * 60], color=INK, lw=1.4)
    ax.text(6.2, oy, r"$\sigma$", ha="left", va="center", fontsize=21)
    ax.text(ox - 0.12, oy + k * 60, r"$\tau^{\mathrm{cw}}$", ha="right",
            va="top", fontsize=21)
    ax.add_patch(Circle(P(100, 0), 0.08, color=AMBER, zorder=5))
    ax.text(*P(104, 5), r"$\sigma_A = \sigma_B = 100$ MPa", color=AMBER,
            ha="left", va="bottom", fontsize=17)
    save(fig, "l17-deck-zero-step1.png")
    ax.add_patch(Circle(P(50, 0), k * 50, fill=False, ec=VIOLET, lw=3.5))
    ax.add_patch(Circle(P(0, 0), 0.08, color=VIOLET, zorder=5))
    ax.text(*P(-4, -6), r"$\sigma_3 = 0$", color=VIOLET, ha="right", va="top",
            fontsize=17)
    arrow(ax, P(50, 0), P(50, 50), INK, lw=1.8, ms=14, style="<|-|>")
    ax.text(*P(53, 52), r"$\tau_{\max} = 50$ MPa", ha="left", va="bottom",
            fontsize=17)
    save(fig, "l17-deck-zero-step2.png")
    plt.close(fig)


# ------------------------------------------------ L18: two broken specimens
def broken_halves():
    fig, ax = canvas(6.4, 4.4)
    w = 0.7
    # Brittle: the halves fit along one jagged, flat face. The first frame
    # leaves it unnamed, because the slide asks what the fit tells you.
    xb = 1.75
    zig_x = np.linspace(xb - w / 2, xb + w / 2, 9)
    zig_y = 2.3 + np.array([0, .07, -.05, .06, -.07, .05, -.04, .06, 0])
    top = list(zip(zig_x, zig_y + 0.09)) + [(xb + w / 2, 3.95), (xb - w / 2, 3.95)]
    bot = list(zip(zig_x, zig_y - 0.09)) + [(xb + w / 2, 0.75), (xb - w / 2, 0.75)]
    for pts in (top, bot):
        ax.add_patch(Polygon(pts, closed=True, fc=PART, ec=INK, lw=1.8))
    save(fig, "l18-deck-broken-step1.png")
    ax.text(xb, 0.45, "brittle", ha="center", va="top", fontsize=16)
    # Ductile: the bar stretched and necked, so its halves no longer fit.
    xc = 4.65
    yy = np.linspace(0, 1, 40)
    half = w / 2 - (w / 2 - 0.15) * yy ** 6        # half-width toward the neck
    up_y = 2.47 + 1.73 * (1 - yy)
    dn_y = 2.13 - 1.58 * (1 - yy)
    cup = [(xc + 0.15 * np.cos(a), 2.47 + 0.06 * np.sin(a))
           for a in np.linspace(0, np.pi, 12)]
    ax.add_patch(Polygon(list(zip(xc + half, up_y)) + cup
                         + list(zip(xc - half, up_y))[::-1]
                         + [(xc - w / 2, 4.2), (xc + w / 2, 4.2)],
                         closed=True, fc=PART, ec=INK, lw=1.8))
    cone = [(xc - 0.15 + 0.3 * f, 2.13 + 0.09 * np.sin(np.pi * f))
            for f in np.linspace(0, 1, 12)]
    ax.add_patch(Polygon(list(zip(xc - half, dn_y)) + cone
                         + list(zip(xc + half, dn_y))[::-1]
                         + [(xc + w / 2, 0.55), (xc - w / 2, 0.55)],
                         closed=True, fc=PART, ec=INK, lw=1.8))
    ax.text(xc, 0.45, "ductile", ha="center", va="top", fontsize=16)
    pointer(ax, "neck", (xc + 0.2, 2.6), (xc + 1.05, 3.05))
    save(fig, "l18-deck-broken-step2.png")
    plt.close(fig)


# ------------------------------------------------- L18: graphite flakes
FLAKES = [(0.30, 0.72, 0.40, 8), (0.62, 0.80, 0.34, -12), (0.20, 0.42, 0.36, -5),
          (0.55, 0.50, 0.42, 14), (0.82, 0.35, 0.30, -20), (0.40, 0.18, 0.34, 6),
          (0.78, 0.62, 0.22, 25), (0.12, 0.85, 0.22, -18), (0.88, 0.88, 0.20, 4),
          (0.68, 0.18, 0.24, -8)]


def flake(ax, x, y, length, angle, thick, opened):
    """A graphite flake as a thin lens; an opened one is a void around a
    dark core."""
    a = np.radians(angle)
    s = np.linspace(-1, 1, 30)
    xs, upper = 0.5 * length * s, thick * (1 - s ** 2)
    rot = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    lens = lambda f: np.column_stack([np.r_[xs, xs[::-1]],
                                      np.r_[f * upper, -f * upper[::-1]]]) @ rot.T + [x, y]
    if opened:
        ax.add_patch(Polygon(lens(1.0), closed=True, fc="white", ec=INK, lw=1.2))
        ax.add_patch(Polygon(lens(0.25), closed=True, fc=FLAKE, ec="none"))
    else:
        ax.add_patch(Polygon(lens(1.0), closed=True, fc=FLAKE, ec="none"))


def flake_panel(ax, x0, y0, size, mode):
    ax.add_patch(Rectangle((x0, y0), size, size, fc="#eef0f4", ec=INK, lw=1.8))
    thick = {"none": 0.025, "tension": 0.075, "compression": 0.012}[mode]
    for fx, fy, fl, fa in FLAKES:
        flake(ax, x0 + fx * size, y0 + fy * size, 0.9 * fl * size, fa, thick,
              mode == "tension")
    for f in (0.2, 0.5, 0.8) if mode != "none" else ():
        xa = x0 + f * size
        if mode == "tension":
            arrow(ax, (xa, y0 + size + 0.06), (xa, y0 + size + 0.5), AMBER)
            arrow(ax, (xa, y0 - 0.06), (xa, y0 - 0.5), AMBER)
        else:
            arrow(ax, (xa, y0 + size + 0.5), (xa, y0 + size + 0.06), BLUE)
            arrow(ax, (xa, y0 - 0.5), (xa, y0 - 0.06), BLUE)


def graphite():
    size = 2.3
    fig, ax = canvas(6.4, 4.4)
    flake_panel(ax, (6.4 - size) / 2, 1.05, size, "none")
    ax.text(3.2, 0.75, "graphite flakes in iron", ha="center", va="top",
            fontsize=15)
    save(fig, "l18-deck-flakes-step1.png")
    plt.close(fig)
    fig, ax = canvas(6.4, 4.4)
    for x0, mode, color in ((0.55, "tension", AMBER), (3.55, "compression", BLUE)):
        flake_panel(ax, x0, 1.05, size, mode)
        ax.text(x0 + size / 2, 4.32, mode, ha="center", va="top", fontsize=16,
                color=color)
    save(fig, "l18-deck-flakes-step2.png")
    plt.close(fig)


def iron_strengths():
    fig = plt.figure(figsize=(6.4, 1.9))
    ax = fig.add_axes([0.13, 0.08, 0.7, 0.84])
    ax.barh([1, 0], [S_UT, S_UC], color=[AMBER, BLUE], height=0.55)
    for yv, v in ((1, S_UT), (0, S_UC)):
        ax.text(v + 12, yv, f"{v:.0f} MPa", va="center", ha="left", fontsize=15)
    ax.set_yticks([1, 0], [r"$S_{ut}$", r"$S_{uc}$"], fontsize=20)
    ax.set_xlim(0, 760)
    ax.set_xticks([])
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    save(fig, "l18-deck-iron-strengths.png")
    plt.close(fig)


# --------------------------------------------- L18: BCM and modified Mohr
def mm_boundary():
    """Both brittle boundaries for class 30 gray iron, to scale, in units of
    S_ut. BCM meets the pure-shear line at S_uc/(S_ut + S_uc) of S_ut, MM at
    S_ut itself."""
    fig, ax = canvas(6.6, 5.6)
    k, ox, oy = 0.92, 4.15, 3.65               # inches per S_ut, origin
    uc = S_UC / S_UT
    P = lambda a, b: (ox + k * a, oy + k * b)
    ax.plot([P(-uc - 0.35, 0)[0], P(1.65, 0)[0]], [oy, oy], color=INK, lw=1.3)
    ax.plot([ox, ox], [P(0, -uc - 0.3)[1], P(0, 1.9)[1]], color=INK, lw=1.3)
    ax.text(*P(1.7, 0), r"$\sigma_A$", ha="left", va="center", fontsize=19)
    ax.text(*P(-0.12, 1.9), r"$\sigma_B$", ha="right", va="top", fontsize=19)
    bcm = [P(1, 1), P(0, 1), P(-uc, 0), P(-uc, -uc), P(0, -uc), P(1, 0)]
    ax.add_patch(Polygon(bcm, closed=True, fc=PALE_VIOLET, ec=VIOLET, lw=3.2))
    ax.plot(*zip(P(-1.75, 1.75), P(1.6, -1.6)), color=GRAY, lw=1.3, ls="--")
    ax.text(*P(1.45, -1.62), r"$\sigma_B = -\sigma_A$", color=GRAY, ha="left",
            va="top", fontsize=16)
    ax.text(*P(1.08, 0.1), r"$S_{ut}$", ha="left", va="bottom", fontsize=16)
    ax.text(*P(-0.08, 1.08), r"$S_{ut}$", ha="right", va="bottom", fontsize=16)
    ax.text(*P(-uc + 0.08, -0.1), r"$-S_{uc}$", ha="left", va="top", fontsize=16)
    ax.text(*P(0.1, -uc - 0.06), r"$-S_{uc}$", ha="left", va="top", fontsize=16)
    t_bcm = S_UC / (S_UT + S_UC)
    ax.add_patch(Circle(P(t_bcm, -t_bcm), 0.075, color=VIOLET, zorder=6))
    ax.text(*P(-2.3, -2.2), "BCM", color=VIOLET, ha="center", va="center",
            fontsize=18, fontweight="bold")
    save(fig, "l18-deck-mm-step1.png")
    for pts in ((P(1, 0), P(1, -1), P(0, -uc)), (P(0, 1), P(-1, 1), P(-uc, 0))):
        ax.plot(*zip(*pts), color=BLUE, lw=3.6, solid_joinstyle="miter")
    ax.add_patch(Circle(P(1, -1), 0.075, color=BLUE, zorder=6))
    ax.text(*P(1.12, -0.55), "MM", color=BLUE, ha="left", va="center",
            fontsize=18, fontweight="bold")
    save(fig, "l18-deck-mm-step2.png")
    plt.close(fig)


# -------------------------------------------------- L18: the tanker case
def charpy_transition():
    fig, ax = canvas(6.4, 4.0)
    x0, y0 = 0.6, 0.55
    plot_axes(ax, x0, y0, 6.1, 3.75, "temperature", "Charpy energy")
    T = np.linspace(0, 1, 300)
    E = 0.12 + 0.78 * (1 + np.tanh((T - 0.5) / 0.09)) / 2
    X, Y = x0 + 0.15 + 5.0 * T, y0 + 3.0 * E
    xa, xb = x0 + 0.15 + 5.0 * 0.37, x0 + 0.15 + 5.0 * 0.5
    ax.add_patch(Rectangle((xa, y0 + 0.02), xb - xa, 3.0, fc=PALE_BLUE,
                           ec="none", zorder=0))
    ax.text((xa + xb) / 2, y0 + 3.06, "cold water", ha="center", va="bottom",
            color=BLUE, fontsize=14)
    ax.plot(X, Y, color=INK, lw=3)
    ax.text(X[25], Y[25] + 0.15, "brittle", ha="center", va="bottom",
            color=AMBER, fontsize=15)
    ax.text(X[270], Y[270] - 0.2, "ductile", ha="center", va="top",
            color=GREEN, fontsize=15)
    pointer(ax, "transition", (X[160], Y[160]), (X[160] + 1.1, Y[160] - 0.6))
    save(fig, "l18-deck-charpy.png")
    plt.close(fig)


def ship_deck(ax, rounded):
    ax.add_patch(Rectangle((0.3, 0.55), 5.8, 3.1, fc=PART, ec=INK, lw=2.2))
    for y in (1.2, 3.0):
        ax.plot([0.3, 6.1], [y, y], color=GRAY, lw=1.3, ls="--")
    for x in (1.45, 4.95):
        ax.plot([x, x], [0.55, 3.65], color=GRAY, lw=1.3, ls="--")
    x, y, w, h = 2.55, 1.55, 1.3, 1.1
    if rounded:
        ax.add_patch(FancyBboxPatch((x, y), w, h,
                                    boxstyle="round,pad=0,rounding_size=0.32",
                                    fc="white", ec=INK, lw=2.2))
    else:
        ax.add_patch(Rectangle((x, y), w, h, fc="white", ec=INK, lw=2.2))
    ax.text(x + w / 2, y + h / 2, "hatch", ha="center", va="center",
            fontsize=14, color=GRAY)


def hatch_crack():
    fig, ax = canvas(6.4, 4.4)
    ship_deck(ax, rounded=False)
    crack = [(3.85, 1.55), (3.95, 1.38), (3.9, 1.2), (4.05, 1.0), (4.0, 0.8),
             (4.12, 0.55)]
    ax.plot(*zip(*crack), color=AMBER, lw=3)
    pointer(ax, "square corner", (3.86, 1.57), (5.2, 2.15))
    pointer(ax, "crack", (4.03, 0.95), (5.1, 0.28), AMBER)
    pointer(ax, "welded seam", (1.0, 3.0), (1.2, 4.08), GRAY)
    save(fig, "l18-deck-hatch-crack.png")
    plt.close(fig)


def hatch_fixes():
    fig, ax = canvas(6.4, 4.4)
    ship_deck(ax, rounded=True)
    ax.add_patch(Rectangle((4.75, 0.55), 0.4, 3.1, fc="#c9d3e3", ec=INK,
                           lw=1.8, zorder=3))
    for x in (4.83, 5.07):
        for y in np.linspace(0.7, 3.5, 12):
            ax.add_patch(Circle((x, y), 0.03, color=INK, zorder=4))
    crack = [(6.1, 1.55), (5.85, 1.62), (5.6, 1.55), (5.38, 1.66), (5.15, 1.6)]
    ax.plot(*zip(*crack), color=AMBER, lw=3)
    pointer(ax, "rounded corner", (3.72, 1.62), (2.4, 0.22))
    pointer(ax, "riveted crack arrestor", (4.95, 3.65), (4.4, 4.12))
    pointer(ax, "arrested crack", (5.6, 1.56), (5.55, 0.22), AMBER)
    save(fig, "l18-deck-hatch-fixes.png")
    plt.close(fig)


# --------------------------------------------------- L19: the plastic fork
def fork(ax, state):
    ax.add_patch(FancyBboxPatch((0.3, 1.45), 2.9, 0.38,
                                boxstyle="round,pad=0,rounding_size=0.17",
                                fc=PART, ec=INK, lw=1.8))
    ax.add_patch(Polygon([(3.2, 1.45), (3.2, 1.83), (4.0, 2.19), (4.0, 1.09)],
                         closed=True, fc=PART, ec=INK, lw=1.8))
    ys = [1.09, 1.385, 1.68, 1.975]
    for i, y in enumerate(ys):
        if i < 3 or state == "straight":
            ax.add_patch(Rectangle((4.0, y), 1.5, 0.215, fc=PART, ec=INK, lw=1.8))
    if state == "straight":
        return
    y = ys[3]
    ax.add_patch(Rectangle((4.0, y), 0.22, 0.215, fc="white", ec=INK, lw=1.8,
                           hatch="....", zorder=2))
    ang = np.radians(48)
    base = np.array([4.22, y]) if state == "bent" else np.array([4.95, y + 0.3])
    d = np.array([np.cos(ang), np.sin(ang)])
    nrm = np.array([-np.sin(ang), np.cos(ang)])
    pts = [base, base + 1.28 * d, base + 1.28 * d + 0.215 * nrm, base + 0.215 * nrm]
    ax.add_patch(Polygon(pts, closed=True, fc=PART, ec=INK, lw=1.8))


def plastic_fork():
    for i, state in enumerate(("straight", "bent", "snapped"), 1):
        fig, ax = canvas(6.4, 3.6)
        fork(ax, state)
        if state == "bent":
            pointer(ax, "whitened and bent", (4.1, 2.12), (2.6, 3.05))
        if state == "snapped":
            pointer(ax, "broken at the whitened bend", (4.1, 2.12), (2.6, 3.05))
        save(fig, f"l19-deck-plastic-fork-step{i}.png")
        plt.close(fig)


# ------------------------------------------- L19: the 5 percent question
def five_percent():
    fig, ax = canvas(6.4, 4.2)
    x0, y0, sx, sy = 0.6, 0.5, 18.0, 2.75
    plot_axes(ax, x0, y0, 6.15, 3.95, r"strain $\varepsilon$", r"stress $\sigma$")
    eps = np.linspace(0, E_F, 500)
    sig, _ = ductile_curve(eps)
    ax.plot(x0 + sx * eps, y0 + sy * sig, color=BLUE, lw=3)
    mark_x(ax, x0 + sx * E_F, y0 + sy * sig[-1], BLUE)
    ax.text(x0 + sx * 0.2, y0 + sy * 1.06, "ductile", color=BLUE, ha="center",
            va="bottom", fontsize=16)
    eb = np.linspace(0, 0.008, 50)          # a brittle iron: no yield, a
    sb = 0.5 * (eb / 0.008) - 0.08 * (eb / 0.008) ** 2   # curve that bends over
    ax.plot(x0 + sx * eb, y0 + sy * sb, color=VIOLET, lw=3)
    mark_x(ax, x0 + sx * 0.008, y0 + sy * sb[-1], VIOLET)
    pointer(ax, "brittle", (x0 + sx * 0.008 + 0.08, y0 + sy * sb[-1] - 0.05),
            (x0 + 2.2, y0 + 0.75), VIOLET, ha="left")
    save(fig, "l19-deck-five-percent-step1.png")
    xl = x0 + sx * 0.05
    ax.plot([xl, xl], [y0, 3.7], color=AMBER, lw=2, ls="--")
    ax.text(xl + 0.08, 3.72, "5 percent", color=AMBER, ha="left", va="bottom",
            fontsize=16)
    save(fig, "l19-deck-five-percent-step2.png")
    plt.close(fig)


# --------------------------------------------- L19: the three questions
def box(ax, xy, w, h, text, ec, fc, fs=15, weight="normal", color=INK):
    x, y = xy
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.12",
                                fc=fc, ec=ec, lw=2.2))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs,
            fontweight=weight, color=color, linespacing=1.3)


def number(ax, y, n):
    ax.add_patch(Circle((0.32, y), 0.18, color=INK))
    ax.text(0.32, y, n, color="white", ha="center", va="center", fontsize=13,
            fontweight="bold")


def three_questions():
    fig, ax = canvas(6.4, 4.7)
    xl, xr = 2.05, 5.0
    number(ax, 4.25, "1")
    box(ax, (3.5, 4.25), 3.3, 0.55, "elongation at fracture", GOLD, "#fff8e1")
    for x, lab, ha in ((xl, r"$\geq 5$ percent", "right"),
                       (xr, r"$< 5$ percent", "left")):
        arrow(ax, (3.5 + (x - 3.5) * 0.25, 3.97), (x, 3.47), GRAY, lw=1.8, ms=13)
        ax.text(x + (-0.1 if ha == "right" else 0.1), 3.82, lab, ha=ha,
                va="center", fontsize=14, color=GRAY)
    box(ax, (xl, 3.2), 2.3, 0.5, "ductile: yields", BLUE, PALE_BLUE,
        color=BLUE, weight="bold")
    box(ax, (xr, 3.2), 2.3, 0.5, "brittle: fractures", VIOLET, PALE_VIOLET,
        color=VIOLET, weight="bold")
    number(ax, 2.2, "2")
    for x, ec, fc, text in ((xl, BLUE, PALE_BLUE, "DE\nMSS if conservative"),
                            (xr, VIOLET, PALE_VIOLET, "MM\nBCM if conservative")):
        arrow(ax, (x, 2.95), (x, 2.57), GRAY, lw=1.8, ms=13)
        box(ax, (x, 2.2), 2.3, 0.72, text, ec, fc)
    save(fig, "l19-deck-questions-step1.png")
    number(ax, 0.75, "3")
    for x, ec, fc, text in ((xl, BLUE, PALE_BLUE, r"$K_t$ left out" + "\none steady load"),
                            (xr, VIOLET, PALE_VIOLET, r"$K_t$ applied" + "\nany load")):
        arrow(ax, (x, 1.84), (x, 1.12), GRAY, lw=1.8, ms=13)
        box(ax, (x, 0.75), 2.3, 0.72, text, ec, fc)
    save(fig, "l19-deck-questions-step2.png")
    plt.close(fig)


# ------------------------------------------- L19: the stress at a hole
def kirsch(rho, a):
    """Elastic stress across the net section of a wide plate with a round
    hole of radius a, per unit remote stress: 3 at the edge of the hole."""
    return 1 + 0.5 * (a / rho) ** 2 + 1.5 * (a / rho) ** 4


def notch(frame):
    """Half of a plate with a hole, pulled from top and bottom, and the
    stress across the net section drawn on the section line. Frame 1: the
    elastic stress. Frame 2: the ductile plate's whole net section at S_y,
    and the brittle plate cracking from the peak at the hole's edge."""
    fig, ax = canvas(6.4, 4.4)
    a, wnet, yc, hs = 0.3, 2.1, 1.4, 0.55
    for x0, title, color, kind in ((0.25, "ductile", BLUE, "d"),
                                   (3.3, "brittle", VIOLET, "b")):
        xs, xend = x0 + a, x0 + a + wnet
        ax.add_patch(Rectangle((x0, 0.45), a + wnet, 3.1, fc=PART, ec=INK,
                               lw=1.8))
        t = np.linspace(-np.pi / 2, np.pi / 2, 50)
        ax.add_patch(Polygon(np.column_stack([x0 + a * np.cos(t), yc + a * np.sin(t)]),
                             closed=True, fc="white", ec=INK, lw=1.8))
        for xa in np.linspace(x0 + 0.3, xend - 0.25, 4):
            arrow(ax, (xa, 3.59), (xa, 3.95), INK, lw=1.4, ms=11)
            arrow(ax, (xa, 0.41), (xa, 0.05), INK, lw=1.4, ms=11)
        ax.text((x0 + xend) / 2, 4.38, title, ha="center", va="top",
                fontsize=17, color=color, fontweight="bold")
        rho = np.linspace(a, a + wnet, 200)
        s = kirsch(rho, a)
        peak, mean = s[0], np.trapezoid(s, rho) / wnet
        X, Y = x0 + rho, yc + hs * s
        top = yc + hs * peak
        ax.plot([xs, xend], [yc, yc], color=INK, lw=1.0)
        ax.fill_between(X, yc, Y, color=PALE_AMBER, zorder=2)
        dashed = frame == 2 and kind == "d"
        ax.plot(X, Y, color=AMBER, lw=2.6, ls="--" if dashed else "-", zorder=3)
        ax.plot([xs, xend], [yc + hs * mean] * 2, color=GRAY, lw=1.2, ls="--",
                zorder=3)
        ax.text(xend + 0.04, yc + hs * mean, r"$\sigma_{\mathrm{nom}}$",
                ha="left", va="center", fontsize=15, color=GRAY)
        ax.text(xs + 0.1, top + 0.04, r"$K_t\,\sigma_{\mathrm{nom}}$",
                ha="left", va="bottom", fontsize=15, color=AMBER, zorder=4)
        if frame == 2 and kind == "d":
            ax.add_patch(Rectangle((xs, yc), wnet, top - yc, fc=BLUE,
                                   alpha=0.16, ec="none", zorder=3))
            ax.plot([xs, xs, xend, xend], [yc, top, top, yc], color=BLUE,
                    lw=2.4, zorder=4)
            ax.text(xs + wnet / 2, yc + 0.32, r"$\sigma_{\mathrm{nom}} = S_y$",
                    ha="center", va="center", fontsize=15, color=BLUE, zorder=4)
            ax.text(xend + 0.04, top, r"$S_y$", ha="left", va="center",
                    fontsize=16, color=BLUE)
        if frame == 2 and kind == "b":
            ax.plot([xs, xend], [top, top], color=VIOLET, lw=1.6, ls="--")
            ax.text(xend + 0.04, top, r"$S_{ut}$", ha="left", va="center",
                    fontsize=16, color=VIOLET)
            ax.plot([xs, xs + 0.12, xs + 0.2, xs + 0.34],
                    [yc, yc + 0.05, yc - 0.04, yc + 0.02], color=AMBER, lw=3,
                    zorder=5)
            pointer(ax, "crack", (xs + 0.3, yc - 0.02), (xs + 1.1, yc - 0.55),
                    AMBER)
    save(fig, f"l19-deck-notch-step{frame}.png")
    plt.close(fig)


# ----------------------------------------------------------------- copies
def copy_example_figures():
    for src, dst in COPIES.items():
        if (HERE / src).exists():
            shutil.copyfile(HERE / src, ASSETS / dst)
            print("copied", src, "->", dst)
        else:
            print("not rendered yet, skipped:", src)


if __name__ == "__main__":
    coat_hanger()
    twist(False)
    twist(True)
    include_zero()
    broken_halves()
    graphite()
    iron_strengths()
    mm_boundary()
    charpy_transition()
    hatch_crack()
    hatch_fixes()
    plastic_fork()
    five_percent()
    three_questions()
    notch(1)
    notch(2)
    copy_example_figures()
