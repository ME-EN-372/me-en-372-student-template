"""Figures for the L24 and L25 presentations: the mixer spindle's stress
raisers (L24); the crane axle's year of service and its
damage sum, built up one duty at a time, and the damage of one mountain-bike
ride on the same S-N line (matplotlib only).

The numbers are the L25 Example 1 numbers, recomputed here from the stated
inputs, the same inputs that checks/check_week09.py uses. No sentences are
drawn into the images. Each figure is written here and copied into
docs/assets/figures/, where the presentation reads it.

Run:  python make_deck_figures.py
"""
import shutil
from math import log10
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[2] / "assets" / "figures"
INK, FULL, HALF, EMPTY = "#14203f", "#b84f32", "#7252a6", "#166487"
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans",
                     "savefig.dpi": 160, "savefig.facecolor": "white"})

# L25 Example 1 inputs
SUT, SE, F = 600.0, 200.0, 0.868
DUTIES = [("full load", 350.0, 5000, FULL), ("half load", 260.0, 50000, HALF),
          ("empty hook", 180.0, 100000, EMPTY)]
A = (F * SUT) ** 2 / SE
B = -log10(F * SUT / SE) / 3


def damage(sigma, n):
    return 0.0 if sigma <= SE else n / (sigma / A) ** (1 / B)


def save(fig, stem):
    path = HERE / f"{stem}.png"
    fig.savefig(path)
    plt.close(fig)
    shutil.copyfile(path, ASSETS / f"{stem}.png")


def duty_block():
    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    t0 = 0.0
    for name, s, n, color in DUTIES:
        cycles = {5000: 5, 50000: 9, 100000: 13}[n]
        t = np.linspace(0, cycles, 60 * cycles)
        ax.plot(t0 + t, s * np.sin(2 * np.pi * t), color=color, lw=2)
        ax.text(t0 + cycles / 2, 470, name, color=color, ha="center", va="bottom")
        ax.text(t0 + cycles / 2, 425, f"$n = {n:,}$".replace(",", "{,}"),
                color=color, ha="center", va="bottom", fontsize=11)
        t0 += cycles + 0.6
    ax.axhline(0, color="#b9bfcc", lw=1)
    ax.set_ylim(-420, 540)
    ax.set_yticks([-400, -200, 0, 200, 400])
    ax.set_xticks([])
    ax.set_xlabel("one year of service (cycle counts not to scale)")
    ax.set_ylabel(r"bending stress at the fillet, $\sigma$ (MPa)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    save(fig, "l25-crane-duty-block")


def damage_steps():
    d = [damage(s, n) for _, s, n, _ in DUTIES]
    for step in range(5):
        fig, ax = plt.subplots(figsize=(7.2, 3.6))
        left = 0.0
        for k, ((name, s, n, color), dk) in enumerate(zip(DUTIES, d)):
            if step < k + 1 or dk == 0:
                continue
            ax.barh(0.5, dk, left=left, height=0.32, color=color)
            ax.text(left + dk / 2, 0.5, f"{dk:.3f}", color="white", ha="center",
                    va="center", fontweight="bold")
            ax.text(left + dk / 2, 0.72, name, color=color, ha="center", va="bottom")
            left += dk
        if step >= 3:
            ax.text(left + 0.02, 0.5, "empty hook: 0", color=EMPTY, ha="left",
                    va="center")
        if step == 4:
            ax.annotate("", xy=(0, 0.22), xytext=(left, 0.22),
                        arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4))
            ax.text(left / 2, 0.16, f"{left:.3f}", color=INK, ha="center", va="top")
        ax.axvline(1.0, ymin=0.05, ymax=0.95, color=INK, lw=1.6, ls="--")
        ax.text(1.0, 1.02, "failure predicted at 1", color=INK, ha="center",
                va="bottom", transform=ax.get_xaxis_transform())
        ax.set_xlim(0, 1.12)
        ax.set_ylim(0, 1)
        ax.set_yticks([])
        ax.set_xticks([0, 1])
        ax.set_xlabel(r"damage sum in one year, $\sum n_i/N_i$")
        ax.spines[["top", "right", "left"]].set_visible(False)
        fig.tight_layout()
        save(fig, f"l25-crane-damage-step{step}")


def bike_steps():
    """The mountain-bike ride on the axle's S-N line: 10,000 small bumps at
    an assumed 150 MPa and 20 drops at 350 MPa. Step 1 is the empty chart,
    step 2 adds the damage per ride, so the answer waits for a click."""
    rows = [("small bumps\n10,000 at 150 MPa", 150.0, 10000),
            ("drops\n20 at 350 MPa", 350.0, 20)]
    d = [damage(s, n) * 1e3 for _, s, n in rows]
    assert d[0] == 0.0 and abs(d[1] - 1.14) < 0.005
    for step in (1, 2):
        fig, ax = plt.subplots(figsize=(7.2, 3.8))
        for k, ((label, s, n), dk) in enumerate(zip(rows, d)):
            y = 1 - k
            if step == 2:
                ax.barh(y, dk, height=0.5, color=FULL)
                ax.text(dk + 0.02, y, f"{dk:.2f}" if dk else "0", color=INK,
                        ha="left", va="center", fontsize=17)
        ax.set_yticks([1, 0])
        ax.set_yticklabels([r[0] for r in rows], fontsize=15, color=INK)
        ax.tick_params(axis="y", length=0)
        ax.set_ylim(-0.6, 1.6)
        ax.set_xlim(0, 1.4)
        ax.set_xticks([0, 1])
        ax.tick_params(axis="x", labelsize=15, colors=INK)
        ax.set_xlabel(r"damage per ride, $\times 10^{-3}$", fontsize=17, color=INK)
        ax.spines[["top", "right", "left"]].set_visible(False)
        fig.tight_layout()
        save(fig, f"l25-deck-bike-step{step}")


def spindle():
    """L24: a kitchen mixer's spindle with six stress raisers, in outline: a
    threaded end, a retaining-ring groove, a bearing seat, a shoulder fillet,
    a keyseat and the edge of a press-fit hub. Drawn as one closed outline."""
    from matplotlib.patches import Polygon, Rectangle
    EDGE, SHAFT, HUB, AXIS = "#0e2841", "#dae3eb", "#f1e3dd", "#8a8a8a"
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    lw = 2.4
    rt, rj, rb, r = 0.55, 0.78, 1.08, 0.2       # thread, journal, body, fillet
    xg0, xg1, dg = 2.5, 2.68, 0.2               # ring groove
    xs, xk0, xk1, dk, xe = 4.2, 5.45, 7.15, 0.24, 9.0   # shoulder, keyseat, end
    th = np.linspace(-np.pi / 2, 0, 24)
    fillet = [(xs - r + r * np.cos(t), rj + r + r * np.sin(t)) for t in th]

    def half(top):
        pts = [(0.4, rt), (1.8, rt), (1.8, rj), (xg0, rj), (xg0, rj - dg),
               (xg1, rj - dg), (xg1, rj), (xs - r, rj)] + fillet + [(xs, rb)]
        if top:
            pts += [(xk0, rb), (xk0, rb - dk), (xk1, rb - dk), (xk1, rb)]
        pts += [(xe, rb)]
        return pts if top else [(x, -y) for x, y in pts]

    outline = half(True) + half(False)[::-1]
    ax.add_patch(Polygon(outline, closed=True, fc=SHAFT, ec=EDGE, lw=lw,
                         joinstyle="miter"))
    n = 12
    zx = np.linspace(0.45, 1.8, 2 * n + 1)
    for sgn in (1, -1):
        zy = np.where(np.arange(2 * n + 1) % 2 == 0, rt, rt + 0.11) * sgn
        ax.plot(zx, zy, color=EDGE, lw=1.6)
    for sgn in (1, -1):                          # the bearing on its seat
        y0 = rj if sgn > 0 else -rj - 0.42
        ax.add_patch(Rectangle((3.15, y0), 0.85, 0.42, fc="white", ec=EDGE, lw=lw))
    for sgn in (1, -1):                          # the press-fit hub
        y0 = rb if sgn > 0 else -rb - 0.52
        ax.add_patch(Rectangle((7.8, y0), 1.2, 0.52, fc=HUB, ec=EDGE, lw=lw))
    ax.plot([0.1, 9.35], [0, 0], color=AXIS, lw=1.3, ls=(0, (8, 3, 1.5, 3)))

    def lead(xy, xytext, text, ha="center", va="bottom"):
        ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va, color=EDGE,
                    fontsize=17, arrowprops=dict(arrowstyle="-", color=EDGE, lw=1.8,
                                                 shrinkA=4, shrinkB=0))

    lead((2.59, rj - 0.05), (1.6, 1.85), "retaining-ring\ngroove")
    lead((3.57, rj + 0.44), (4.1, 1.85), "bearing seat")
    lead((6.3, rb - 0.02), (6.3, 1.85), "keyseat")
    lead((1.0, -rt - 0.1), (1.1, -1.85), "threaded end", va="top")
    lead((xs - 0.07, -rj - 0.12), (4.4, -1.85), "shoulder fillet", va="top")
    lead((7.8, -rb - 0.04), (7.95, -2.05), "press-fit hub edge", va="top")
    ax.set_xlim(0, 9.6)
    ax.set_ylim(-2.6, 2.75)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    save(fig, "l24-deck-spindle")

if __name__ == "__main__":
    spindle()
    duty_block()
    damage_steps()
    bike_steps()
    print("wrote the L24 and L25 presentation figures")
