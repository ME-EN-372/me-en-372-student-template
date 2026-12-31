"""Build frames drawn for the Week 11 pre-class presentations (matplotlib only).

Two diagrams in the Lecture 31 presentation, each a set of frames that the
deck stacks and reveals one click at a time, so every frame of a set has the
same size and layout:

* l31-deck-jack-budget-step1..3: where the torque to raise a screw jack's
  load goes. Useful lift T_0 = Fl/(2 pi), thread friction (T_R - T_0) and
  collar friction T_c, for a 25 mm square thread, p = l = 5 mm,
  d_m = 22.5 mm, F = 5 kN, f = f_c = 0.08 and d_c = 35 mm.
* l31-deck-preload-order-step1..4: the order in which a preload is chosen,
  for an M10 x 1.5 property class 10.9 bolt: proof load, preload, and the
  wrench setting last. A_t = 58.0 mm^2 (Shigley Table 8-1) and
  S_p = 830 MPa (Table 8-11) are stated on the slide as given; K = 0.20.

Every number drawn here is computed below from those inputs, the same inputs
that ../checks/deck_checks_week11.py recomputes. No sentences are drawn into
the images: the slides carry the words. The frames go to
docs/assets/figures/, and this script never writes over a figure it did not
make.

Run:  python make_deck_figures_w11.py
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[2] / "assets" / "figures"
DPI = 160
# The deck's own colors, as in its other Lecture 31 figures.
INK, GRAY = "#0e2841", "#8a8a8a"
BLUE, VIOLET, AMBER = "#156082", "#7252a6", "#b0533a"
PALE_BLUE, PALE_AMBER = "#e6eef5", "#fff4ee"
plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "cm",
                     "savefig.facecolor": "white"})

# ----------------------------------------------------- screw jack inputs
F, d, p = 5000.0, 25.0, 5.0          # N, mm, mm
l = p                                # single start
dm = d - p / 2                       # mm, square thread
f = fc = 0.08
dc = 35.0                            # mm, collar mean diameter
T0 = F * l / (2 * math.pi) / 1000                                   # N m
TR = F * dm / 2 * (l + math.pi * f * dm) / (math.pi * dm - f * l) / 1000
Tc = F * fc * dc / 2 / 1000
JACK = [("useful lift\n$T_0 = Fl/(2\\pi)$", T0, BLUE),
        ("thread\nfriction", TR - T0, VIOLET),
        ("collar\nfriction", Tc, AMBER)]

# ------------------------------------------------- preload order inputs
At, Sp, K, dbolt = 58.0, 830.0, 0.20, 0.010    # mm^2, MPa, -, m
Fp = At * Sp / 1000                  # kN
Fi = 0.75 * Fp                       # kN
T = K * Fi * 1000 * dbolt            # N m
ORDER = [("choose the bolt", "M10$\\times$1.5, class 10.9", False),
         ("proof load", f"$F_p = A_t S_p = {Fp:.1f}$ kN", False),
         ("preload", f"$F_i = 0.75\\,F_p = {Fi:.1f}$ kN", False),
         ("wrench setting, last", f"$T = K F_i d = {T:.0f}$ N$\\cdot$m", True)]


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print("wrote", path.relative_to(HERE.parents[2]))


def jack_frame(n):
    """Frame n shows the first n segments of the budget."""
    fig = plt.figure(figsize=(8.6, 3.5))
    ax = fig.add_axes([0.05, 0.0, 0.90, 1.0])
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 1)
    ax.axis("off")
    y0, h = 0.441, 0.204
    x = 0.0
    for label, width, color in JACK[:n]:
        # A white edge leaves the surface gap between touching segments.
        ax.add_patch(Rectangle((x, y0), width, h, facecolor=color,
                               edgecolor="white", linewidth=2.5))
        ax.text(x + width / 2, y0 + h / 2, f"{width:.2f}", ha="center",
                va="center", color="white", fontsize=17, fontweight="bold")
        ax.text(x + width / 2, 0.73, label, ha="center", va="bottom",
                color=INK, fontsize=14, linespacing=1.1)
        x += width
    marks = []
    if n >= 2:
        marks.append((TR, f"$T_R = {TR:.2f}$ N$\\cdot$m"))
    if n >= 3:
        marks.append((TR + Tc, f"$T_R + T_c = {TR + Tc:.1f}$ N$\\cdot$m"))
    for xm, text in marks:
        ax.plot([xm, xm], [y0 - 0.04, y0 + h + 0.04], color=INK, lw=2.2)
        ax.text(xm, y0 - 0.06, text, ha="center", va="top", color=INK,
                fontsize=15)
    ax.plot([0, 18], [0.27, 0.27], color=INK, lw=1.2)
    for xt in (0, 18):
        ax.plot([xt, xt], [0.27, 0.25], color=INK, lw=1.2)
        ax.text(xt, 0.23, str(xt), ha="center", va="top", color=INK,
                fontsize=14)
    ax.text(9, 0.11, "torque to raise the load (N$\\cdot$m)", ha="center",
            va="center", color=INK, fontsize=17)
    save(fig, f"l31-deck-jack-budget-step{n}.png")


def order_frame(n):
    """Frame n shows the first n boxes of the design order."""
    fig = plt.figure(figsize=(6.2, 5.6))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 992)
    ax.set_ylim(896, 0)              # pixel coordinates, y down
    ax.axis("off")
    tops = [70, 280, 491, 702]
    for i, (label, value, last) in enumerate(ORDER[:n]):
        top = tops[i]
        edge, fill = (AMBER, PALE_AMBER) if last else (BLUE, PALE_BLUE)
        ax.add_patch(Rectangle((58, top), 876, 150, facecolor=fill,
                               edgecolor=edge, linewidth=2.6))
        ax.text(96, top + 38, label, ha="left", va="center", color=GRAY,
                fontsize=14)
        ax.text(96, top + 96, value, ha="left", va="center", color=INK,
                fontsize=19)
        if i > 0:
            ax.plot([496, 496], [tops[i - 1] + 150, top - 12], color=GRAY,
                    lw=2.2)
    save(fig, f"l31-deck-preload-order-step{n}.png")


if __name__ == "__main__":
    for n in (1, 2, 3):
        jack_frame(n)
    for n in (1, 2, 3, 4):
        order_frame(n)
