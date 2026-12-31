"""Draw the Week 14 lecture diagrams with matplotlib.

l36-end-conditions.png: the buckled shapes of four columns of equal length,
    from the closed-form mode shapes, with the theoretical end-condition
    constant of each.
l37-column-curve.png: Euler's curve and Johnson's parabola for
    S_y = 370 MPa, E = 207 GPa, C = 1, with the tie rod of L37 Example 1.
l37-deck-euler-or-johnson.png and l38-deck-design-loop.png: the two flow
    diagrams of the L37 and L38 presentations, saved to docs/assets/figures/.
    They replace the as-taught l37-deck-decision.png and l38-deck-loop.png,
    whose Shigley equation numbers could not be checked; each branch names
    its section instead (4-12 for Euler, 4-13 for Johnson).

Labels only; captions live in the pages. Run:  python make_diagrams.py
"""
from math import pi, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets" / "figures"
INK = "#111827"
DIM = "#6b7280"
LOAD = "#1d4ed8"
REACT = "#b91c1c"
FILL = "#e5e7eb"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans",
                     "mathtext.default": "regular"})


def hatch(ax, x0, x1, y, up):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.4)
    s = (x1 - x0) / 5
    d = 1 if up else -1
    for i in range(6):
        x = x0 + s * i
        ax.plot([x, x + 0.6 * s], [y, y + d * 0.6 * s], color=INK, lw=0.8)


def pin_support(ax, x, y, up):
    """A pin: a small circle and a triangle pointing at it."""
    d = 1 if up else -1
    ax.add_patch(Polygon([[x, y], [x - 0.09, y + d * 0.16], [x + 0.09, y + d * 0.16]],
                         closed=True, fc="white", ec=INK, lw=1.2, zorder=4))
    ax.add_patch(Circle((x, y), 0.03, fc="white", ec=INK, lw=1.2, zorder=5))
    hatch(ax, x - 0.14, x + 0.14, y + d * 0.16, up)


def end_conditions():
    """Mode shapes y(x) on 0 <= x <= 1 (x up the column), unit amplitude."""
    x = np.linspace(0, 1, 200)
    bl = 4.493409457909064            # root of tan(bl) = bl, fixed-pinned
    fp = np.sin(bl * x) - bl * np.cos(bl * x) - bl * x + bl
    cases = [
        ("fixed-free", "C = 1/4", 1 - np.cos(pi * x / 2), ("fixed", "free")),
        ("pinned-pinned", "C = 1", np.sin(pi * x), ("pin", "pin")),
        ("fixed-pinned", "C = 2", fp / np.max(np.abs(fp)), ("fixed", "pin")),
        ("fixed-fixed", "C = 4", (1 - np.cos(2 * pi * x)) / 2, ("fixed", "fixed")),
    ]
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    amp = 0.22
    for i, (name, cval, y, (bot, top)) in enumerate(cases):
        x0 = 1.3 * i
        ax.plot([x0, x0], [0, 1], color=DIM, lw=0.8, ls=(0, (4, 3)))
        ax.plot(x0 + amp * y, x, color=INK, lw=2.4)
        # bottom support
        if bot == "fixed":
            ax.add_patch(Rectangle((x0 - 0.18, -0.08), 0.36, 0.08, fc=FILL,
                                   ec=INK, lw=1.2))
        else:
            pin_support(ax, x0, 0, up=False)
        # top support and load
        xt = x0 + amp * y[-1]
        if top == "fixed":
            ax.add_patch(Rectangle((xt - 0.18, 1.0), 0.36, 0.08, fc=FILL,
                                   ec=INK, lw=1.2))
            ty = 1.08
        elif top == "pin":
            pin_support(ax, xt, 1.0, up=True)
            ty = 1.16
        else:
            ty = 1.0
        ax.annotate("", (xt, ty), (xt, ty + 0.25),
                    arrowprops=dict(arrowstyle="-|>", color=LOAD, lw=2.0,
                                    mutation_scale=14))
        ax.text(xt + 0.05, ty + 0.2, "P", color=LOAD, ha="left", va="center")
        ax.text(x0 + 0.1, -0.2, name, ha="center", va="top", color=INK)
        ax.text(x0 + 0.1, -0.33, cval, ha="center", va="top", color=REACT,
                fontweight="bold")
    ax.set_xlim(-0.45, 1.3 * 3 + 0.6)
    ax.set_ylim(-0.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(HERE / "l36-end-conditions.png", dpi=200, bbox_inches="tight",
                facecolor="white")
    plt.close(fig)


def column_curve():
    E, Sy, C = 207000.0, 370.0, 1.0
    s1 = sqrt(2 * pi ** 2 * C * E / Sy)
    fig, ax = plt.subplots(figsize=(6.8, 4.0))
    sj = np.linspace(0, s1, 200)
    ax.plot(sj, Sy - (Sy * sj / (2 * pi)) ** 2 / (C * E), color=LOAD, lw=2.0)
    se = np.linspace(s1, 220, 200)
    ax.plot(se, C * pi ** 2 * E / se ** 2, color=INK, lw=2.0)
    sd = np.linspace(sqrt(C * pi ** 2 * E / 520), s1, 200)
    ax.plot(sd, C * pi ** 2 * E / sd ** 2, color=INK, lw=1.2, ls=(0, (5, 3)))
    ax.axhline(Sy, color=DIM, lw=0.8, ls=(0, (2, 2)))
    ax.axhline(Sy / 2, xmax=s1 / 220, color=DIM, lw=0.8, ls=(0, (2, 2)))
    ax.axvline(s1, color=DIM, lw=0.8)
    ax.text(4, Sy + 6, f"$S_y$ = {Sy:.0f} MPa", color=DIM, va="bottom")
    ax.text(4, Sy / 2 + 6, f"$S_y/2$ = {Sy / 2:.0f} MPa", color=DIM, va="bottom")
    ax.text(s1 + 3, 10, f"$(l/k)_1$ = {s1:.1f}", color=DIM, va="bottom")
    ax.text(30, 300, "Johnson", color=LOAD)
    ax.text(170, 95, "Euler", color=INK)
    s = 350 / 4.0
    sj_ = Sy - (Sy * s / (2 * pi)) ** 2 / (C * E)
    se_ = C * pi ** 2 * E / s ** 2
    ax.plot(s, sj_, "o", ms=8, color=REACT, zorder=5)
    ax.plot(s, se_, "o", ms=8, mfc="white", mec=REACT, mew=1.6, zorder=5)
    ax.annotate(f"tie rod: l/k = {s:.1f}, {sj_:.0f} MPa", (s, sj_),
                (s - 75, sj_ - 120), color=INK,
                arrowprops=dict(arrowstyle="-", color=DIM, lw=0.8))
    ax.annotate(f"Euler: {se_:.0f} MPa", (s, se_), (s + 25, se_ + 60),
                color=INK, arrowprops=dict(arrowstyle="-", color=DIM, lw=0.8))
    ax.set_xlim(0, 220)
    ax.set_ylim(0, 520)
    ax.set_xlabel("slenderness ratio  l/k")
    ax.set_ylabel("$P_{cr}/A$  (MPa)", rotation=0, ha="left", va="bottom")
    ax.yaxis.set_label_coords(-0.02, 1.02)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    fig.savefig(HERE / "l37-column-curve.png", dpi=200, bbox_inches="tight",
                facecolor="white")
    plt.close(fig)


# Flow diagrams in the presentations' colors (ink, blue, amber, green).
NAVY, BLUE, AMBER, GREEN, ARROW = "#0e2841", "#166487", "#b0533a", "#24784c", "#8a8a8a"
FACE = {NAVY: "#f4f6fa", BLUE: "#edf7fb", AMBER: "#fff4ee", GREEN: "#eff9f3"}


def flow(name, size, boxes, arrows, fontsize):
    """boxes: (x0, y0, x1, y1, color, label) in pixels from the top left;
    arrows: ((x0, y0), (x1, y1)) in pixels."""
    w, h = size
    with plt.rc_context({"mathtext.default": "it", "mathtext.fontset": "cm"}):
        fig = plt.figure(figsize=(w / 200, h / 200), dpi=200)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, w)
        ax.set_ylim(h, 0)
        ax.axis("off")
        for x0, y0, x1, y1, color, label in boxes:
            ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                                        boxstyle="round,pad=0,rounding_size=14",
                                        fc=FACE[color], ec=color, lw=2.2))
            ax.text((x0 + x1) / 2, (y0 + y1) / 2, label, ha="center", va="center",
                    color=NAVY, fontsize=fontsize, linespacing=1.35)
        for a, b in arrows:
            ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=ARROW, lw=2.0,
                                                   mutation_scale=18, shrinkA=0, shrinkB=0))
        fig.savefig(ASSETS / name, dpi=200, facecolor="white")
        plt.close(fig)


def euler_or_johnson():
    flow("l37-deck-euler-or-johnson.png", (1184, 736), [
        (222, 39, 962, 162, NAVY, "find $k = \\sqrt{I/A}$ about the weak axis,\nthen $l/k$"),
        (222, 253, 962, 376, NAVY, "compare with $(l/k)_1 = \\sqrt{2\\pi^2CE/S_y}$"),
        (33, 490, 535, 672, BLUE, "$l/k > (l/k)_1$\nEuler, Section 4-12"),
        (649, 490, 1150, 672, AMBER, "$l/k < (l/k)_1$\nJohnson, Section 4-13"),
    ], [((592, 162), (592, 250)), ((470, 376), (335, 488)), ((712, 376), (848, 488))], 13)


def design_loop():
    flow("l38-deck-design-loop.png", (960, 1024), [
        (44, 22, 916, 141, NAVY, "1. $P_{cr} = n_dP$"),
        (44, 191, 916, 339, BLUE, "2. assume Euler:\n$d$ from Section 4-12"),
        (44, 399, 916, 518, NAVY, "3. check $l/k$ against $(l/k)_1$"),
        (30, 587, 459, 736, BLUE, "above:\nkeep $d$"),
        (501, 587, 929, 736, AMBER, "below: Johnson,\nSection 4-13"),
        (44, 829, 916, 987, GREEN, "4. round up to stock;\nrecompute $n$"),
    ], [((480, 141), (480, 189)), ((480, 339), (480, 397)), ((385, 518), (290, 585)),
        ((575, 518), (670, 585)), ((247, 736), (383, 827)), ((713, 736), (577, 827))], 15)


if __name__ == "__main__":
    end_conditions()
    column_curve()
    euler_or_johnson()
    design_loop()
    print("wrote l36-end-conditions.png and l37-column-curve.png here, and "
          "l37-deck-euler-or-johnson.png and l38-deck-design-loop.png in docs/assets/figures")
