"""Lab 1 figure: the bracket in top view, with regions A to D and probe points 1 to 3.

Point 1 is marked on the hole as a whole, not at one place on its edge: where
around the edge to read it is the decision the handout leaves to the student.

Draws lab01-bracket-regions-probes.png beside this script and copies it into the
Lab 1 tutorial's figures folder. Labels and dimensions only; the caption is text
on the page. Run: python make_lab01_figures.py
"""
import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

HERE = Path(__file__).resolve().parent
OUT = HERE / "lab01-bracket-regions-probes.png"
TUTORIAL = HERE.parents[2] / "gitbuilding" / "lab-01-fea-onboarding" / "figures" / OUT.name

L, B, D, XH = 120.0, 40.0, 12.0, 30.0  # mm: length, width, hole diameter, hole position
INK, GREY, FILL = "#1a1a1a", "#7a7a7a", "#f0f0f0"


def dim(ax, x0, y0, x1, y1, text, off=(0, 0), rot=0):
    ax.annotate("", (x0, y0), (x1, y1), arrowprops=dict(arrowstyle="<->", color=GREY, lw=1))
    ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], text, ha="center", va="center",
            color=INK, fontsize=11, rotation=rot,
            bbox=dict(fc="white", ec="none", pad=1))


def probe(ax, x, y, label):
    ax.add_patch(Circle((x, y), 2.6, fc=INK, ec="white", lw=1.5, zorder=5))
    ax.text(x, y, label, ha="center", va="center", color="white", fontsize=11,
            fontweight="bold", zorder=6)


def region(ax, x, y, label, tip):
    ax.add_patch(Circle((x, y), 4.0, fc="white", ec=INK, lw=1.5, zorder=4))
    ax.text(x, y, label, ha="center", va="center", color=INK, fontsize=14, fontweight="bold",
            zorder=5)
    ax.annotate("", tip, (x, y - 4.0), arrowprops=dict(arrowstyle="->", color=INK, lw=1.2))


def main():
    fig, ax = plt.subplots(figsize=(10, 5.4))
    ax.add_patch(Rectangle((-6, -B / 2 - 6), 6, B + 12, fc="none", ec=INK, hatch="///", lw=1.2))
    ax.add_patch(Rectangle((0, -B / 2), L, B, fc=FILL, ec=INK, lw=2))
    ax.add_patch(Circle((XH, 0), D / 2, fc="white", ec=INK, lw=3.5))
    for x in (0, L):  # the two end faces, seen edge-on in top view
        ax.plot([x, x], [-B / 2, B / 2], color=INK, lw=6, solid_capstyle="butt", zorder=3)
    for y in (-12, 0, 12):  # the load, into the page, spread over the end face
        ax.add_patch(Circle((L + 9, y), 2.4, fc="white", ec=INK, lw=1.2))
        ax.plot([L + 9 - 1.7, L + 9 + 1.7], [y - 1.7, y + 1.7], color=INK, lw=1.2)
        ax.plot([L + 9 - 1.7, L + 9 + 1.7], [y + 1.7, y - 1.7], color=INK, lw=1.2)
    ax.text(L + 9, 18, "$F$ = 100 N", ha="center", va="bottom", fontsize=11, color=INK)

    region(ax, 3, 33, "A", (0.9, 9))        # the fixed end face
    region(ax, 18, 33, "B", (XH - 4.7, 4.7))  # the edge of the hole
    region(ax, 75, 33, "C", (75, 9))          # the top face
    region(ax, L - 3, 33, "D", (L - 0.9, 9))  # the loaded end face
    probe(ax, XH, 0, "1")  # the hole edge; the place on it is the decision
    probe(ax, 75, 0, "2")
    probe(ax, L, 0, "3")

    dim(ax, 0, -29, L, -29, "120")
    dim(ax, 0, -36, 75, -36, "75")
    dim(ax, 0, -22.5, XH, -22.5, "30", off=(0, 0))
    dim(ax, L + 25, -B / 2, L + 25, B / 2, "40", off=(0, 0), rot=90)
    ax.annotate("", (XH + 4.24, -4.24), (XH + 13, -13), arrowprops=dict(arrowstyle="->", color=GREY, lw=1))
    ax.text(XH + 13.5, -13.5, "Ø12", ha="left", va="top", fontsize=11, color=INK)
    ax.plot([75, 75], [-B / 2, -36], ls=":", color=GREY, lw=1)
    ax.plot([XH, XH], [-D / 2, -22.5], ls=":", color=GREY, lw=1)

    # Axes of the start file: x along the plate, y across it, z out of the page.
    ox, oy = L + 8, -36
    ax.annotate("", (ox + 10, oy), (ox, oy), arrowprops=dict(arrowstyle="->", color=INK, lw=1.2))
    ax.annotate("", (ox, oy + 10), (ox, oy), arrowprops=dict(arrowstyle="->", color=INK, lw=1.2))
    ax.add_patch(Circle((ox, oy), 1.4, fc="white", ec=INK, lw=1.2, zorder=4))
    ax.add_patch(Circle((ox, oy), 0.4, fc=INK, ec=INK, zorder=5))
    ax.text(ox + 11, oy, "$x$", ha="left", va="center", fontsize=12, color=INK)
    ax.text(ox, oy + 11, "$y$", ha="center", va="bottom", fontsize=12, color=INK)
    ax.text(ox - 2.2, oy - 2.2, "$z$", ha="right", va="top", fontsize=12, color=INK)

    ax.set_xlim(-10, L + 30)
    ax.set_ylim(-41, 40)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT, dpi=200, bbox_inches="tight", facecolor="white")
    TUTORIAL.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(OUT, TUTORIAL)
    print("wrote", OUT, "and", TUTORIAL)


if __name__ == "__main__":
    main()
