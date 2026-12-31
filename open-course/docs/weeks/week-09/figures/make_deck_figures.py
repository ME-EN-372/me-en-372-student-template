"""Figures for the L23, L24 and L25 presentations: the gear tooth and the
mixer pinion shaft (L23); the worked reducer shaft and the mixer spindle's
stress raisers (L24); the crane axle's year of service and its damage sum,
built up one duty at a time, the damage of one mountain-bike ride on the same
S-N line, and the two load orders (L25) (matplotlib only).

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
    for i, (name, s, n, color) in enumerate(DUTIES, 1):
        cycles = {5000: 5, 50000: 9, 100000: 13}[n]
        t = np.linspace(0, cycles, 60 * cycles)
        ax.plot(t0 + t, s * np.sin(2 * np.pi * t), color=color, lw=2)
        ax.text(t0 + cycles / 2, 470, name, color=color, ha="center", va="bottom")
        ax.text(t0 + cycles / 2, 425, f"$n_{i} = {n:,}$".replace(",", "{,}"),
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


def reducer_shaft():
    """L24: the intermediate shaft of the worked example, in outline, laid out
    as in the CAD model of L24 Example 1 (make_cad_figures.py, reducer_shaft):
    bearings at x = 0 and 300 mm, the gear keyed on the 30 mm seat near the
    left bearing, the keyseat ending at x = 100, the shoulder fillet at
    x = 110 up to 36 mm, and the pinion on the 36 mm section near the right
    bearing. The pinion's force is the larger one, so the moment rises from
    the keyseat end toward the pinion and the shoulder carries more of it."""
    from matplotlib.patches import Polygon, Rectangle
    EDGE, SHAFT, GEAR, AXIS = "#0e2841", "#dae3eb", "#f1e3dd", "#8a8a8a"
    fig, ax = plt.subplots(figsize=(8.2, 4.5))
    lw = 2.4
    th = np.linspace(0, np.pi / 2, 20)
    fillet = [(107 + 3 * np.sin(t), 18 - 3 * np.cos(t)) for t in th]
    top = [(-20, 15), (107, 15)] + fillet + [(110, 18), (215, 18), (215, 15), (320, 15)]
    outline = top + [(x, -y) for x, y in top[::-1]]
    for x0, x1, r in ((30, 85, 30), (40, 80, 80)):          # gear hub, then gear
        for sgn in (1, -1):
            ax.add_patch(Rectangle((x0, 0 if sgn > 0 else -r), x1 - x0, r,
                                   fc=GEAR, ec="none", zorder=1))
    ax.add_patch(Polygon(outline, closed=True, fc=SHAFT, ec=EDGE, lw=lw,
                         joinstyle="miter", zorder=2))
    gear = [(30, 30), (40, 30), (40, 80), (80, 80), (80, 30), (85, 30)]
    for sgn in (1, -1):
        ax.plot([x for x, _ in gear], [sgn * y for _, y in gear], color=EDGE, lw=lw, zorder=3)
        ax.plot([30, 30], [sgn * 15, sgn * 30], color=EDGE, lw=lw, zorder=3)
        ax.plot([85, 85], [sgn * 15, sgn * 30], color=EDGE, lw=lw, zorder=3)
        ax.add_patch(Rectangle((160, 18 if sgn > 0 else -30), 45, 12, fc=GEAR,
                               ec=EDGE, lw=lw, zorder=3))
        for xb in (0, 300):                                  # the two bearings
            ax.add_patch(Rectangle((xb - 13, 15 if sgn > 0 else -29), 26, 14,
                                   fc="white", ec=EDGE, lw=lw, zorder=3))
    ax.add_patch(Rectangle((28, 11), 72, 4, fc="white", ec=FULL, lw=2.2, zorder=4))
    ax.plot([-32, 332], [0, 0], color=AXIS, lw=1.3, ls=(0, (8, 3, 1.5, 3)), zorder=5)
    for x, r, label, dx in ((96, 15, "$d = 30$ mm", -3), (140, 18, "$D = 36$ mm", 3)):
        ax.annotate("", xy=(x, r), xytext=(x, -r), zorder=6,
                    arrowprops=dict(arrowstyle="<->", color=EDGE, lw=1.6, shrinkA=0, shrinkB=0))
        ax.text(x + dx, -2, label, ha="right" if dx < 0 else "left", va="top",
                color=EDGE, fontsize=14, zorder=6)

    def lead(xy, xytext, text, color=EDGE, ha="center", va="bottom"):
        ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va, color=color,
                    fontsize=18, zorder=7,
                    arrowprops=dict(arrowstyle="-", color=color, lw=1.8, shrinkA=4, shrinkB=0))

    lead((60, 80), (20, 100), "gear")
    lead((190, 30), (225, 62), "pinion")
    lead((99, 14), (128, 92), "end of the end-milled keyseat,\n$M = 120$ N$\\cdot$m",
         color=FULL, ha="left")
    lead((108.6, -16.5), (122, -72), "shoulder fillet, $r = 3$ mm,\n$M = 150$ N$\\cdot$m",
         color=EMPTY, ha="left", va="top")
    lead((0, -29), (0, -44), "bearing", va="top")
    lead((300, -29), (300, -44), "bearing", va="top")
    ax.set_xlim(-30, 340)
    ax.set_ylim(-116, 134)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    save(fig, "l24-deck-reducer-shaft")


def load_order():
    """L25: the same cycles in two orders, high amplitude first and low first.
    Step 1 shows only the two histories; step 2 adds what tests usually find
    for the damage sum at failure, so the answer waits for a click."""
    t = np.linspace(0, 6, 600)
    hi, lo = 1.0, 0.55
    for step in (1, 2):
        fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.9))
        for ax, (title, first, second_, label, color) in zip(axes, (
                ("high, then low", hi, lo, r"often $\sum n_i/N_i < 1$", FULL),
                ("low, then high", lo, hi, r"often $\sum n_i/N_i > 1$", HALF))):
            ax.plot(t, first * np.sin(2 * np.pi * t), color=EMPTY, lw=2)
            ax.plot(6 + t, second_ * np.sin(2 * np.pi * t), color=EMPTY, lw=2)
            ax.set_title(title, color=INK, fontsize=17, pad=10)
            if step == 2:
                ax.text(6, -1.42, label, color=color, ha="center", va="top", fontsize=17)
            ax.set_xlim(-0.2, 12.2)
            ax.set_ylim(-1.95, 1.25)
            ax.axis("off")
        fig.subplots_adjust(left=0.03, right=0.97, top=0.86, bottom=0.03, wspace=0.18)
        save(fig, f"l25-deck-order-step{step}")


def mixer_setup():
    """L23: the concrete mixer's pinion shaft in outline, laid out as its CAD
    model (make_cad_figures.py, mixer_pinion): the pinion overhung at the
    left end (x from -40 to 10 mm) and pushed down by the gear force F, the
    25 mm seat stepping up to 32 mm at x = 60 through the shoulder fillet,
    bearings at x = 85 and 235, and the drive pulley at the right end, which
    brings in the torque T."""
    from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle
    EDGE, SHAFT, PART, AXIS = "#0e2841", "#dae3eb", "#f1e3dd", "#8a8a8a"
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    lw = 2.4
    th = np.linspace(0, np.pi / 2, 20)
    up = [(57.5 + 2.5 * np.sin(t), 16 - 3.5 * np.cos(t)) for t in th]
    top = ([(-50, 12.5), (57.5, 12.5)] + up + [(60, 16), (250, 16), (250, 12.5), (320, 12.5)])
    outline = top + [(x, -y) for x, y in top[::-1]]
    for x0, x1, r in ((-40, 10, 38), (268, 300, 70)):       # pinion, pulley
        ax.add_patch(Rectangle((x0, -r), x1 - x0, 2 * r, fc=PART, ec=EDGE, lw=lw, zorder=1))
    ax.add_patch(Polygon(outline, closed=True, fc=SHAFT, ec=EDGE, lw=lw,
                         joinstyle="miter", zorder=2))
    for xb in (85, 235):                                      # the two bearings
        for sgn in (1, -1):
            ax.add_patch(Rectangle((xb - 13, 16 if sgn > 0 else -30), 26, 14,
                                   fc="white", ec=EDGE, lw=lw, zorder=3))
    ax.plot([-62, 335], [0, 0], color=AXIS, lw=1.3, ls=(0, (8, 3, 1.5, 3)), zorder=4)
    ax.annotate("", xy=(35, 12.5), xytext=(35, -12.5), zorder=5,
                arrowprops=dict(arrowstyle="<->", color=EDGE, lw=1.6, shrinkA=0, shrinkB=0))
    ax.text(38, -2, "$d = 25$ mm", ha="left", va="top", color=EDGE, fontsize=14, zorder=5)
    ax.annotate("", xy=(-15, 39), xytext=(-15, 92), zorder=6,
                arrowprops=dict(arrowstyle="-|>", color=FULL, lw=3, mutation_scale=22,
                                shrinkA=0, shrinkB=0))
    ax.text(-8, 80, "$F$", color=FULL, fontsize=22, ha="left", va="center")
    ax.add_patch(FancyArrowPatch((314, 34), (314, -34), connectionstyle="arc3,rad=-0.9",
                                 arrowstyle="-|>", mutation_scale=22, color=FULL, lw=3, zorder=6))
    ax.text(338, 34, "$T$", color=FULL, fontsize=22, ha="left", va="center")

    def lead(xy, xytext, text, ha="center", va="bottom"):
        ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va, color=EDGE,
                    fontsize=18, zorder=7,
                    arrowprops=dict(arrowstyle="-", color=EDGE, lw=1.8, shrinkA=4, shrinkB=0))

    lead((-28, -38), (-45, -72), "pinion", va="top")
    lead((58.8, -15.2), (75, -72), "shoulder fillet", va="top", ha="left")
    lead((85, 30), (160, 72), "bearings")
    lead((235, 30), (160, 72), "bearings")
    lead((290, -70), (300, -92), "drive pulley", va="top")
    ax.set_xlim(-75, 365)
    ax.set_ylim(-122, 108)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    save(fig, "l23-deck-mixer-setup")


def gear_tooth():
    """L23: one gear tooth loaded near its tip, above the stress history at
    its root fillet. Step 0 is the tooth and empty axes, with nothing that
    names the crack site; step 1 names the root fillet on the tension side
    (the answer to the slide's question); step 2 draws the repeated stress,
    zero between meshes; step 3 adds the midrange and alternating parts with
    a note; step 4 keeps the parts without the note."""
    from matplotlib.patches import Polygon
    EDGE, FILL, NOTE_FC, NOTE_EC = "#0e2841", "#dae3eb", "#fff4cc", "#c98f00"
    ang = np.linspace(-np.pi / 2, 0, 16)
    left = [(0.85 + 0.15 * np.cos(a), 0.6 + 0.15 * np.sin(a)) for a in ang]
    ang = np.linspace(np.pi, 1.5 * np.pi, 16)
    right = [(2.2 + 0.15 * np.cos(a), 0.6 + 0.15 * np.sin(a)) for a in ang]
    tooth = ([(0, 0), (0, 0.45)] + left + [(1.25, 1.75), (1.8, 1.75)] + right +
             [(3.05, 0.45), (3.05, 0)])
    t = np.linspace(0, 3, 1200)
    w = 0.3
    sig = np.where((t % 1) < w, np.sin(np.pi * (t % 1) / w) ** 2, 0.0)
    for step in range(5):
        fig = plt.figure(figsize=(7.25, 6.6))
        ax = fig.add_axes([0.08, 0.575, 0.84, 0.415])
        ax.add_patch(Polygon(tooth, closed=True, fc=FILL, ec=EDGE, lw=2.6, joinstyle="miter"))
        ax.annotate("", xy=(1.86, 1.62), xytext=(2.85, 2.0),
                    arrowprops=dict(arrowstyle="-|>", color=FULL, lw=3, mutation_scale=22,
                                    shrinkA=0, shrinkB=0))
        ax.text(2.92, 2.03, "$F$", color=FULL, fontsize=22, ha="left", va="center")
        if step >= 1:
            ax.annotate("root fillet,\ntension side", xy=(2.11, 0.5), xytext=(2.6, 0.95),
                        ha="left", va="bottom", color=EDGE, fontsize=17,
                        arrowprops=dict(arrowstyle="-", color=EDGE, lw=1.8, shrinkA=2, shrinkB=0))
        ax.set_xlim(-0.6, 4.6)
        ax.set_ylim(-0.1, 2.25)
        ax.set_aspect("equal")
        ax.axis("off")
        bx = fig.add_axes([0.22, 0.165, 0.68, 0.29])
        if step >= 2:
            bx.plot(t, sig, color=EMPTY, lw=3.2)
        if step >= 3:
            bx.axhline(0.5, color=HALF, lw=2.4, ls=(0, (5, 3)))
            bx.annotate("", xy=(2.55, 1.0), xytext=(2.55, 0.5),
                        arrowprops=dict(arrowstyle="<->", color=HALF, lw=2.2, shrinkA=0, shrinkB=0))
            bx.text(2.6, 0.75, r"$\sigma_a$", color=HALF, fontsize=19, ha="left", va="center")
            bx.text(3.02, 0.5, r"$\sigma_m$", color=HALF, fontsize=19, ha="left", va="center")
        if step == 3:
            bx.annotate(r"$\sigma_{\min} = 0$, so $\sigma_m = \sigma_a = \sigma_{\max}/2$",
                        xy=(1.45, 0.52), xytext=(1.2, 1.2), ha="center", va="center",
                        color=INK, fontsize=16,
                        bbox=dict(boxstyle="round,pad=0.35", fc=NOTE_FC, ec=NOTE_EC, lw=1.6),
                        arrowprops=dict(arrowstyle="-|>", color=NOTE_EC, lw=2, mutation_scale=16))
        if step == 1:
            bx.annotate("stress at the root fillet\nof one tooth", xy=(0.03, 0.6), xytext=(0.45, 0.6),
                        ha="left", va="center", color=INK, fontsize=16,
                        bbox=dict(boxstyle="round,pad=0.35", fc=NOTE_FC, ec=NOTE_EC, lw=1.6),
                        arrowprops=dict(arrowstyle="-|>", color=NOTE_EC, lw=2, mutation_scale=16))
        bx.axhline(1.0, color="#b9bfcc", lw=1, ls=":")
        bx.set_xlim(0, 3)
        bx.set_ylim(0, 1.3)
        bx.set_xticks([0, 1])
        bx.set_xticklabels(["0", "one\nturn"], fontsize=15, color=INK)
        bx.set_yticks([0, 1])
        bx.set_yticklabels(["0", r"$\sigma_{\max}$"], fontsize=15, color=INK)
        bx.set_xlabel("time, $t$", fontsize=19, color=INK)
        bx.text(-0.06, 1.36, "root\nstress, $\\sigma$" if step >= 1 else "bending\nstress, $\\sigma$",
                transform=bx.transData, ha="right", va="bottom", fontsize=17, color=INK)
        bx.spines[["top", "right"]].set_visible(False)
        save(fig, f"l23-deck-tooth-step{step}")

if __name__ == "__main__":
    spindle()
    reducer_shaft()
    load_order()
    mixer_setup()
    gear_tooth()
    duty_block()
    damage_steps()
    bike_steps()
    print("wrote the L23, L24 and L25 presentation figures")
