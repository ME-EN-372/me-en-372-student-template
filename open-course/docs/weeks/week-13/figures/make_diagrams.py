"""Free body and moment diagram of the L35 Example 2 pinion shaft (matplotlib).

The style and helpers follow docs/weeks/week-02/figures/make_diagrams.py.
Every number drawn here is computed below from the inputs stated in the
example, the same inputs that checks/check_week13.py recomputes. No sentences
are drawn into the image: the caption lives on the page.

Run:  python make_diagrams.py
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon

HERE = Path(__file__).resolve().parent
INK, LOAD, REACT, FILL, NOTCH = "#1f2933", "#1d4ed8", "#b91c1c", "#dbe4f3", "#7252a6"
plt.rcParams.update({"font.size": 12, "font.family": "DejaVu Sans",
                     "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})

# Example 1 and 2 inputs
T, m, NP = 4.0e3, 1.25, 15            # N mm, mm, teeth
L, XP, XS, XG = 40.0, 11.0, 6.0, 17.0  # mm: span, pinion, shoulder, groove


def loads():
    d = m * NP
    Wt = 2 * T / d
    W = Wt / math.cos(math.radians(20))
    RA = W * (L - XP) / L
    RB = W * XP / L
    return W, RA, RB


def arrow(ax, tail, tip, color, lw=2.0, ms=14):
    ax.add_patch(FancyArrowPatch(tail, tip, arrowstyle="-|>", color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))


def pin(ax, x, y, h):
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h), (x + h * 0.7, y - h)],
                         closed=True, fc="white", ec=INK, lw=1.6))
    ax.plot([x - h, x + h], [y - h, y - h], color=INK, lw=1.6)


def roller(ax, x, y, h):
    ax.add_patch(Polygon([(x, y), (x - h * 0.7, y - h * 0.75),
                          (x + h * 0.7, y - h * 0.75)], closed=True, fc="white",
                         ec=INK, lw=1.6))
    for dx in (-0.35 * h, 0.35 * h):
        ax.add_patch(plt.Circle((x + dx, y - h * 0.88), h * 0.12, fc="white",
                                ec=INK, lw=1.3))
    ax.plot([x - h, x + h], [y - h, y - h], color=INK, lw=1.6)


def pinion_shaft():
    W, RA, RB = loads()
    MS, MP, MG = RA * XS, RA * XP, RB * (L - XG)
    fig, axs = plt.subplots(2, 1, figsize=(8, 5.2), sharex=True,
                            gridspec_kw={"height_ratios": [1.15, 1]})
    ax = axs[0]
    ax.axis("off")
    ax.plot([0, L], [0, 0], color=INK, lw=4, solid_capstyle="butt")
    pin(ax, 0, -0.6, 2.0)
    roller(ax, L, -0.6, 2.0)
    arrow(ax, (XP, 6.0), (XP, 0.4), LOAD)
    ax.text(XP + 0.6, 4.6, f"$W$ = {W:.1f} N", color=LOAD)
    for x, R, n, ha, dx in ((0, RA, "A", "left", 0.8), (L, RB, "B", "right", -0.8)):
        arrow(ax, (x, -7.5), (x, -3.0), REACT)
        ax.text(x + dx, -6.8, f"{R:.1f} N", color=REACT, ha=ha)
        ax.text(x, 0.9, n, ha="center", va="bottom", fontweight="bold")
    for x, name in ((XS, "shoulder"), (XG, "groove")):
        ax.plot([x, x], [-1.4, 1.4], color=NOTCH, lw=2.2)
        ax.text(x, -2.2, name, color=NOTCH, ha="center", va="top")
    ax.set_ylim(-8.5, 7.0)
    ax.set_xlim(-2.5, L + 2.5)

    ax = axs[1]
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.axhline(0, color="#9ca3af", lw=0.8)
    ax.fill_between([0, XP, L], [0, MP, 0], color=FILL)
    ax.plot([0, XP, L], [0, MP, 0], color=INK, lw=1.6)
    for x, M in ((XS, MS), (XG, MG)):
        ax.plot([x, x], [0, M], color=NOTCH, lw=1.4, ls="--")
        ax.plot([x], [M], "o", color=NOTCH)
    ax.set_ylabel("$M$ (N mm)", rotation=0, ha="right", va="center", labelpad=8)
    ax.set_yticks([0, MS, MG, MP])
    ax.set_yticklabels(["0", f"{MS:.0f}", f"{MG:.0f}", f"{MP:.0f}"])
    ax.set_xticks([0, XS, XP, XG, L])
    ax.set_xticklabels(["0", "6", "11", "17", "40"])
    ax.set_xlabel("$x$ (mm)")
    fig.savefig(HERE / "l35-ex2-fbd-moment.png")
    plt.close(fig)
    return W, RA, RB, MS, MP, MG


if __name__ == "__main__":
    W, RA, RB, MS, MP, MG = pinion_shaft()
    print(f"W = {W:.2f} N, R_A = {RA:.2f} N, R_B = {RB:.2f} N")
    print(f"M: shoulder {MS:.0f}, pinion {MP:.0f}, groove {MG:.0f} N mm")
